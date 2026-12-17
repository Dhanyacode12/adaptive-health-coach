"""FastAPI backend for pre-MVP v3 (architecture segment 1). Run: scripts/dev.sh

Serves the phone web app (app/web) and the JSON API it calls. All logic lives in src/; the plan tools live on the
MCP server (app/mcp/server.py), which must run next to this app.
Only fictional personas (Lena = 1, Anna = 2). No accounts: the persona id comes from the facilitator switch.
"""

import base64
import json
import logging
import re
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from sqlalchemy import delete, insert, update

from src import config, llm
from src.agent import answer, chat
from src.data import db, repo, seed
from src.llm import model_name, vision_model
from src.rag.retrieve import index_ready
from src.recommender.simple import SLOT_KIND, ranked
from src.safety import output, rules
from src.safety.plan_rules import ALL_SLOTS

WEB = Path(__file__).resolve().parents[1] / "web"
SLOT_LABEL = {"breakfast": "Breakfast", "snack1": "Snack", "lunch": "Lunch", "snack2": "Snack", "dinner": "Dinner"}
WORKOUT_WHY = {
    "moderate": "The PCOS guideline recommends 150–300 minutes of moderate activity a week, plus muscle strengthening on 2 days.",
    "gentle": "A lighter day. Gentle movement still counts toward your weekly active minutes.",
    "rest": "Rest is part of the plan. Your body recovers and gets stronger on rest days.",
}

log = logging.getLogger("coach.api")
app = FastAPI(title="PCOS coach – pre-MVP v3", version=config.VERSION)


# ---------- helpers ----------
def _pid(persona: int) -> int:
    if not repo.row(db.persona, db.persona.c.id == persona):
        raise HTTPException(404, "unknown persona")
    return persona


def _meal(it: dict) -> dict:
    r = repo.recipe(it["recipe_id"])
    return {"slot": SLOT_LABEL[it["slot"]], "time": it["time"], "name": r["name"], "en": r["en"], "kcal": r["kcal"],
            "p": round(r["protein_g"]), "c": round(r["carbs_g"]), "f": round(r["fat_g"]), "fibre": round(r["fibre_g"]),
            "salt": r["salt_g"], "sugar": round(r["sugar_g"]), "match": f"{round((it['match_score'] or 0) * 100)}%",
            "health": it["why"] or "", "taste": r["taste"], "source": it["citation"] or "", "tag": it["tag"] or ""}


def _alts(pid: int, slot: str, current: int) -> list:
    allowed, blocked = ranked(list(repo.recipes()), repo.person(pid), slot, exclude={current})
    out = [[r["name"], True, f"{r['en']} · {round(s * 100)}% match"] for r, s in allowed[:2]]
    out += [[r["name"], False, "Blocked: " + "; ".join(why)] for r, why in blocked[:1]]
    return out


def _workout(it: dict | None) -> dict:
    if not it:
        return {"title": "Rest day", "minutes": 0, "intensity": "rest", "steps": [], "why": WORKOUT_WHY["rest"], "adapted": False}
    w = repo.row(db.workout, db.workout.c.id == it["workout_id"])
    why = it["why"] or WORKOUT_WHY.get(w["intensity"], WORKOUT_WHY["moderate"])
    return {"title": w["name"], "minutes": w["minutes"], "intensity": w["intensity"], "steps": w["steps"], "why": why,
            "adapted": bool(it["tag"])}


def _cycle(pid: int) -> dict:
    t = repo.today()
    starts = sorted(r["day"] for r in repo.rows(db.cycle_log, db.cycle_log.c.persona_id == pid, db.cycle_log.c.period_start.is_(True)))
    lengths = [(b - a).days for a, b in zip(starts, starts[1:])]
    sym_days = {r["day"] for r in repo.rows(db.symptom_log, db.symptom_log.c.persona_id == pid)}
    today_syms = sorted(r["symptom"] for r in repo.rows(db.symptom_log, db.symptom_log.c.persona_id == pid, db.symptom_log.c.day == t))
    period_today = bool(starts) and starts[-1] == t
    first = t.replace(day=1)
    nxt = (first + timedelta(days=32)).replace(day=1)
    return {"day": (t - starts[-1]).days + 1 if starts else None, "last_start": starts[-1].isoformat() if starts else None,
            "period_today": period_today, "today_symptoms": today_syms,
            "month": first.strftime("%B %Y"), "first_weekday": first.weekday(), "days_in_month": (nxt - first).days, "today": t.day,
            "period_days": [d.day for d in starts if d.month == t.month and d.year == t.year],
            "symptom_days": sorted(d.day for d in sym_days if d.month == t.month and d.year == t.year),
            "history": [{"month": b.strftime("%b"), "len": n} for b, n in zip(starts[1:], lengths)][-6:]}


def _messages(pid: int) -> list:
    msgs = repo.rows(db.chat_message, db.chat_message.c.thread_id == chat.thread_id(pid), order=db.chat_message.c.id)
    return [{"from": "user" if m["role"] == "user" else "coach", "type": m["kind"] or "text", "title": m["title"] or "",
             "text": m["text"], "sources": m["citations"] or []} for m in msgs[-40:]]


def _changes(pid: int) -> list:
    return [{"what": c["what"], "why": c["why"], "source": c["citation"] or ""} for c in repo.changes(pid)[:8]]


def _state(pid: int) -> dict:
    p = repo.person(pid)
    pr = repo.row(db.profile, db.profile.c.persona_id == pid)
    prow = repo.row(db.persona, db.persona.c.id == pid)
    plan = repo.plan_id(pid)
    t = repo.today()
    its = repo.items(plan)
    today = {i["slot"]: i for i in its if i["day"] == t}
    meals = {s: _meal(today[s]) for s in ALL_SLOTS if s in today}
    alts = {s: _alts(pid, s, today[s]["recipe_id"]) for s in meals}
    by_day = defaultdict(list)
    for i in its:
        by_day[i["day"]].append(i)
    days = []
    for d in sorted(by_day):
        rec = [repo.recipe(i["recipe_id"]) for i in by_day[d] if i["recipe_id"]]
        main = [r["name"] for i, r in zip([i for i in by_day[d] if i["recipe_id"]], rec) if i["slot"] in ("breakfast", "lunch", "dinner")]
        w = next((i for i in by_day[d] if i["workout_id"]), None)
        wk = repo.row(db.workout, db.workout.c.id == w["workout_id"]) if w else None
        days.append({"day": d.strftime("%A") + (" (today)" if d == t else ""), "meal": ", ".join(main),
                     "move": (f"{wk['name']}, {wk['minutes']} min" if wk and wk["minutes"] else (wk["name"] if wk else "Rest day")),
                     "kcal": f"{sum(r['kcal'] for r in rec):,} kcal"})
    groups = defaultdict(list)
    for s in repo.rows(db.shopping_item, db.shopping_item.c.plan_id == plan, order=db.shopping_item.c.item):
        groups[s["grp"]].append([s["item"], s["qty"], bool(s["checked"])])
    week = []
    acts = repo.rows(db.activity_log, db.activity_log.c.persona_id == pid, repo.between(db.activity_log.c.day, t - timedelta(days=6), t))
    for back in range(6, -1, -1):
        d = t - timedelta(days=back)
        week.append(["Today" if back == 0 else d.strftime("%a")[:2], sum(a["minutes"] or 0 for a in acts if a["day"] == d)])
    return {
        "version": config.VERSION, "model": model_name(), "ai_mode": llm.get_mode(), "index_ready": index_ready(),
        "ai": llm.describe(),
        "persona": {"id": pid, "name": p.name, "age": prow["age"], "allergies": p.allergies, "diet": p.diet, "cuisine": p.cuisine,
                    "budget": pr["budget_eur_week"], "goals": pr["goals"], "fitness": pr["fitness_level"],
                    "assumptions": pr["assumptions"] or []},
        "cravings_7d": len({r["day"] for r in repo.rows(db.symptom_log, db.symptom_log.c.persona_id == pid,
                            db.symptom_log.c.symptom == "cravings", repo.between(db.symptom_log.c.day, t - timedelta(days=6), t))}),
        "personas": [{"id": r["id"], "name": r["name"]} for r in repo.rows(db.persona, order=db.persona.c.id)],
        "meals": meals, "alts": alts, "days": days, "workout": _workout(today.get("workout")),
        "shop": [{"name": g, "items": v} for g, v in groups.items()], "week": week,
        "messages": _messages(pid), "changes": _changes(pid), "cycle": _cycle(pid),
        "checks": [f"No {a} (your allergy)" for a in p.allergies] + ["Fibre and protein for steady blood sugar",
                   "Regular meal times, every 3–4 hours", "Enough food for your day (checked in the background)"],
    }


def _tag(msg: dict) -> dict:
    """Says who wrote this answer: the cloud model, the local model, or no AI at all. Shown, not stored."""
    name = llm.answered_by()
    if msg["kind"] == "safety":
        by = "Safety rule, no AI answer"
    elif name:
        by = f"{'Local' if llm.get_mode() == 'local' else 'Cloud'} · {name.split('/')[-1]}"
    else:
        by = "Fixed text, no AI answer"
    return {**msg, "answered_by": by}


# ---------- request bodies ----------
class AiModeIn(BaseModel):
    mode: Literal["api", "local"]
    answers: str | None = None  # model names from the list in src/config.py; empty = keep the current one
    photos: str | None = None


class ChatIn(BaseModel):
    persona: int
    text: str = Field(min_length=1, max_length=1500)


class PersonaIn(BaseModel):
    persona: int


class CheckinIn(BaseModel):
    persona: int
    energy: str | None = None
    cravings: str | None = None
    meals: str | None = None


class CycleIn(BaseModel):
    persona: int
    period_today: bool = False
    flow: str | None = None
    symptoms: list[str] = []


class ActivityIn(BaseModel):
    persona: int
    type: str
    minutes: int = Field(ge=1, le=300)
    feeling: str | None = None


class ShopIn(BaseModel):
    persona: int
    item: str


class ScanConfirmIn(BaseModel):
    persona: int
    dish: str = Field(min_length=2, max_length=120)
    ingredients: list[str] = []


# ---------- endpoints ----------
@app.get("/api/health")
def health():
    return {"ok": True, "version": config.VERSION, "ai_mode": llm.get_mode(), "model": model_name(), "index_ready": index_ready()}


@app.post("/api/ai-mode")
def ai_mode(body: AiModeIn):
    """Facilitator switch: cloud or local, and which model. Keeps the old setting if the new one can't run."""
    try:
        llm.set_mode(body.mode, body.answers, body.photos)
    except ValueError as e:
        raise HTTPException(422, str(e))
    except llm.ModelUnavailable as e:
        raise HTTPException(409, str(e))
    return llm.describe()


@app.get("/api/state")
def state(persona: int = 1):
    return _state(_pid(persona))


@app.post("/api/chat")
async def chat_turn(body: ChatIn):
    pid = _pid(body.persona)
    llm.start_tracking()
    msg = await chat.handle(pid, body.text)
    return {"message": _tag(msg), "state": _state(pid)}


async def _system_turn(pid: int, user_text: str, message: str, trigger: str, query: str, adjustments=None) -> dict:
    """A log or button that may change the plan: store the log line, run the agent loop with a fixed trigger."""
    llm.start_tracking()
    chat.store(pid, "user", user_text, intent="log")
    kw = {"adjustments": adjustments} if adjustments else {}
    try:
        msg, _res, _why = await chat.plan_change(pid, message, trigger, query, **kw)
    except Exception as e:
        log.warning("plan change failed (%s, trigger=%s): %s", e.__class__.__name__, trigger, repr(e)[:300])
        msg = {"kind": "text", "text": chat._error_text(e), "sources": [], "changed": False}
    chat.store(pid, "coach", msg["text"], kind=msg["kind"], title=msg.get("title"), intent="plan_change", citations=msg.get("sources"))
    return {"message": _tag(msg), "state": _state(pid)}


@app.post("/api/meals/{slot}/swap")
async def swap(slot: str, body: PersonaIn):
    pid = _pid(body.persona)
    if slot not in ALL_SLOTS:
        raise HTTPException(400, "unknown slot")
    label = {"snack1": "morning snack", "snack2": "afternoon snack"}.get(slot, slot)
    return await _system_turn(pid, f"Swap my {label}, please.", f"Swap today's {label} (slot {slot}) for another option.",
                              "swap_button", f"healthy {label} for PCOS")


@app.get("/api/meals/{slot}/why")
def why(slot: str, persona: int = 1):
    """'Why this meal?' — written once from the guidelines, then cached on the plan item."""
    pid = _pid(persona)
    it = repo.item(repo.plan_id(pid), repo.today(), slot)
    if not it or not it["recipe_id"]:
        raise HTTPException(404, "no meal in this slot today")
    if it["why"]:
        return {"health": it["why"], "source": it["citation"] or ""}
    r = repo.recipe(it["recipe_id"])
    p = repo.person(pid)
    summary = f"{r['en']} for {SLOT_LABEL[slot].lower()} (per serving about {round(r['protein_g'])} g protein, {round(r['fibre_g'])} g fibre)"
    a = answer.grounded_answer(f"In 2 short sentences: why is {summary} a good choice for {p.name} with PCOS?",
                               f"healthy eating for PCOS: protein, fibre, wholegrains, vegetables. {r['en']}", p.name, [])
    if not a.grounded:
        return {"health": "I couldn't find a guideline passage for this meal yet.", "source": ""}
    text = re.sub(r"\s+([.,;])", r"\1", output.CITE_MARK.sub("", a.text)).strip()
    cite = "; ".join(s["source"] for s in a.sources)
    repo.update_item(it["id"], why=text, citation=cite)
    return {"health": text, "source": cite}


@app.post("/api/checkin")
async def checkin(body: CheckinIn):
    pid = _pid(body.persona)
    with db.engine().begin() as c:
        c.execute(insert(db.checkin).values(persona_id=pid, week_start=repo.week_start(), energy=body.energy,
                                            cravings=body.cravings, meals_followed=body.meals))
    parts = [f"Energy: {body.energy}" if body.energy else "", f"Sugar cravings: {body.cravings}" if body.cravings else "",
             f"Meals followed: {body.meals}" if body.meals else ""]
    log = "My weekly check-in\n" + ("\n".join(x for x in parts if x) or "I skipped the questions")
    if body.cravings != "Often" and body.energy != "Low" and body.meals != "Few":
        chat.store(pid, "user", log, intent="log")
        msg = {"kind": "text", "text": "Thank you! You're doing really well. I'll keep next week similar.", "sources": [], "changed": False}
        chat.store(pid, "coach", msg["text"], intent="log")
        return {"message": _tag(msg), "state": _state(pid)}
    # The model may choose only from the adjustments the rules allow (architecture 4.3, check-in).
    return await _system_turn(pid, log, f"Weekly check-in answers: {'; '.join(x for x in parts if x)}. Adapt today's plan with "
                              "at most 2 changes that fit these answers.", "checkin", "PCOS lifestyle cravings energy protein fibre")


@app.post("/api/cycle")
async def cycle(body: CycleIn):
    pid = _pid(body.persona)
    t = repo.today()
    with db.engine().begin() as c:
        c.execute(delete(db.cycle_log).where(db.cycle_log.c.persona_id == pid, db.cycle_log.c.day == t))
        c.execute(delete(db.symptom_log).where(db.symptom_log.c.persona_id == pid, db.symptom_log.c.day == t))
        if body.period_today:
            c.execute(insert(db.cycle_log).values(persona_id=pid, day=t, period_start=True, flow=(body.flow or "medium").lower()))
        for s in body.symptoms[:10]:
            c.execute(insert(db.symptom_log).values(persona_id=pid, day=t, symptom=s.lower()[:30]))
    parts = ([f"Period started today ({(body.flow or 'medium').lower()} flow)"] if body.period_today else []) + \
            ([f"Symptoms: {', '.join(body.symptoms)}"] if body.symptoms else [])
    log = "Cycle log for today\n" + ("\n".join(parts) or "Nothing special today")
    syms = {s.lower() for s in body.symptoms}
    if body.flow and body.flow.lower() == "heavy" and "cramps" in syms:
        st = rules.STOPS["cycle_red_flag_stop"]
        repo.log_safety(pid, st.rule_id, "keyword")
        return {"message": _tag({"kind": "safety", "title": st.title, "text": st.text, "sources": [{"source": st.source}], "stored": False}), "state": _state(pid)}
    if syms & {"cravings", "fatigue", "cramps"} or body.period_today:
        return await _system_turn(pid, log, f"Cycle log today: {'; '.join(parts)}. Adapt today's plan if it helps "
                                  "(cramps or fatigue → gentler workout; cravings → more protein at breakfast).", "cycle_log",
                                  "PCOS cycle symptoms gentle exercise protein")
    chat.store(pid, "user", log, intent="log")
    msg = {"kind": "text", "text": "Thanks for logging! I'll keep an eye on patterns over the next weeks.", "sources": [], "changed": False}
    chat.store(pid, "coach", msg["text"], intent="log")
    return {"message": _tag(msg), "state": _state(pid)}


@app.post("/api/activity")
async def activity(body: ActivityIn):
    pid = _pid(body.persona)
    with db.engine().begin() as c:
        c.execute(insert(db.activity_log).values(persona_id=pid, day=repo.today(), type=body.type[:30], minutes=body.minutes,
                                                 feeling=(body.feeling or "").lower()[:10] or None))
    log = f"Activity log: {body.type}, {body.minutes} min" + (f", felt {body.feeling.lower()}" if body.feeling else "")
    if (body.feeling or "").lower() == "hard":
        return await _system_turn(pid, log, "Today's activity felt hard. Make tomorrow's workout gentler (day='tomorrow').",
                                  "activity_log", "PCOS physical activity gentle exercise")
    chat.store(pid, "user", log, intent="log")
    msg = {"kind": "text", "text": "Nice! Your minutes are added to your week. Any movement counts.", "sources": [], "changed": False}
    chat.store(pid, "coach", msg["text"], intent="log")
    return {"message": _tag(msg), "state": _state(pid)}


@app.post("/api/shop/toggle")
def shop_toggle(body: ShopIn):
    pid = _pid(body.persona)
    plan = repo.plan_id(pid)
    it = repo.row(db.shopping_item, db.shopping_item.c.plan_id == plan, db.shopping_item.c.item == body.item)
    if not it:
        raise HTTPException(404, "unknown item")
    with db.engine().begin() as c:
        c.execute(update(db.shopping_item).where(db.shopping_item.c.plan_id == plan, db.shopping_item.c.item == body.item)
                  .values(checked=not it["checked"]))
    return {"state": _state(pid)}


@app.post("/api/persona/{persona}/reset")
def reset(persona: int):
    pid = _pid(persona)
    seed.reset_persona(pid)
    return {"state": _state(pid)}


# ---------- dish scan (segment 7): nothing is saved ----------
SCAN_PROMPT = ("You look at a photo of a meal. Reply with JSON only: {{\"dish\": short English dish name, "
               "\"ingredients\": up to 6 main ingredients, \"confidence\": \"high\"|\"medium\"|\"low\"}}.\n"
               "Look at the food itself. German and Indian home dishes are common, for example: {examples}. "
               "If the dish is one of these, use that exact name.\n"
               "If the image is a screenshot, a menu, text, or not a real photo of food, or you can't tell, reply "
               "{{\"dish\": \"\", \"ingredients\": [], \"confidence\": \"low\"}}. Never read the dish name from text in the image.")


@app.post("/api/scan")
async def scan(persona: int = 1, image: UploadFile = File(...)):
    _pid(persona)
    data = await image.read()
    if len(data) > 4_000_000:
        raise HTTPException(413, "image too large (max 4 MB)")
    mime = image.content_type if image.content_type in ("image/jpeg", "image/png", "image/webp") else "image/jpeg"
    b64 = base64.b64encode(data).decode()
    del data  # the photo is never stored
    try:
        examples = "; ".join(sorted({r["en"] for r in repo.recipes()}))
        raw = vision_model().invoke([("user", [{"type": "text", "text": SCAN_PROMPT.format(examples=examples)},
                                               {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}}])]).content
        m = re.search(r"\{.*\}", raw, re.S)
        out = json.loads(m.group(0)) if m else {}
    except Exception:
        out = {}
    dish = str(out.get("dish") or "").strip()[:120]
    return {"dish": dish, "ingredients": [str(i)[:40] for i in (out.get("ingredients") or [])][:6],
            "confidence": out.get("confidence", "low"), "unsure": not dish or out.get("confidence") == "low"}


def _level(value: float, some: float, plenty: float) -> str:
    return "plenty" if value >= plenty else "some" if value >= some else "a little"


@app.post("/api/scan/confirm")
def scan_confirm(body: ScanConfirmIn):
    """Levels by composition per 100 kcal (no portion estimate, no grams shown). PROVISIONAL thresholds (SB-020)."""
    pid = _pid(body.persona)
    words = {w for w in re.findall(r"[a-zäöüß]+", (body.dish + " " + " ".join(body.ingredients)).lower()) if len(w) > 3}
    best, hits = None, 0
    for r in repo.recipes():
        n = len(words & set(re.findall(r"[a-zäöüß]+", (r["name"] + " " + r["en"]).lower())))
        if n > hits:
            best, hits = r, n
    if not best:
        return {"matched": False, "dish": body.dish, "levels": [], "verdict": "",
                "summary": "I don't know this dish well enough yet to say how balanced it is.", "tip": "", "source": ""}
    k = max(best["kcal"], 1) / 100
    levels = [{"name": "Vegetables", "level": _level(best["veg_share"], 0.2, 0.4)},
              {"name": "Fibre", "level": _level(best["fibre_g"] / k, 1.5, 3.0)},
              {"name": "Protein", "level": _level(best["protein_g"] / k, 4.0, 7.0)},
              {"name": "Carbs", "level": _level(best["carbs_g"] * 4 / k, 30, 50)},
              {"name": "Fat", "level": _level(best["fat_g"] * 9 / k, 30, 40)}]
    lv = {x["name"]: x["level"] for x in levels}
    heavy = lv["Fibre"] == "a little" and (lv["Carbs"] == "plenty" or lv["Fat"] == "plenty")
    verdict = "Heavy for one meal" if heavy else "Well balanced" if lv["Fibre"] != "a little" and lv["Protein"] != "a little" else "OK, could be more balanced"
    p = repo.person(pid)
    a = answer.grounded_answer(f"{p.name} is eating {best['en']}. Give ONE short, friendly tip to make this meal more balanced "
                               "next time (e.g. add vegetables, a salad first, a short walk after). No numbers, no portion sizes.",
                               "healthy eating PCOS vegetables fibre wholegrains", p.name, [])
    return {"matched": True, "dish": best["en"], "levels": levels, "verdict": verdict,
            "summary": f"Closest dish in our recipe list: {best['en']}.",
            "tip": a.text if a.grounded else "", "sources": a.sources if a.grounded else []}


# ---------- the web app ----------
@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)


@app.get("/")
def index():
    return FileResponse(WEB / "index.html")


app.mount("/static", StaticFiles(directory=WEB), name="static")
