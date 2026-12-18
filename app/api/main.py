"""FastAPI backend for pre-MVP v3 (architecture segment 1). Run: scripts/dev.sh

Serves the phone web app (app/web) and the JSON API it calls. All logic lives in src/; the plan tools live on the
MCP server (app/mcp/server.py), which must run next to this app.
Only fictional personas (Lena = 1, Anna = 2). No accounts: the persona id comes from the facilitator switch.
"""

import asyncio
import base64
import json
import logging
import re
import time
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
from src.agent import answer, chat, loop
from src.data import db, repo, seed
from src.llm import model_name, vision_model
from src.rag.retrieve import index_ready
from src.recommender.simple import SLOT_KIND, ranked
from src.safety import output, rules
from src.safety.plan_rules import ALL_SLOTS
from src.voice import stt, tts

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


def _photos() -> dict:
    """Open-licensed example photos (app/web/img/meals/credits.json); read on each call, so new photos show without a restart."""
    p = WEB / "img" / "meals" / "credits.json"
    return json.loads(p.read_text()) if p.exists() else {}


def _meal(it: dict) -> dict:
    r = repo.recipe(it["recipe_id"])
    ph = _photos().get(str(r["id"]))
    return {"slot": SLOT_LABEL[it["slot"]], "time": it["time"], "name": r["name"], "en": r["en"], "kcal": r["kcal"],
            "p": round(r["protein_g"]), "c": round(r["carbs_g"]), "f": round(r["fat_g"]), "fibre": round(r["fibre_g"]),
            "salt": r["salt_g"], "sugar": round(r["sugar_g"]), "match": f"{round((it['match_score'] or 0) * 100)}%",
            "health": it["why"] or "", "taste": r["taste"], "source": it["citation"] or "", "tag": it["tag"] or "",
            "photo": f"/static/img/meals/{ph['file']}" if ph else "",
            "photo_credit": f"Example photo: {ph['author'][:40]}, {ph['license']}" if ph else ""}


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


MAX_PERIOD_DAYS = 15


def _periods(pid: int) -> list[dict]:
    rows = repo.rows(db.cycle_log, db.cycle_log.c.persona_id == pid, db.cycle_log.c.period_start.is_(True), order=db.cycle_log.c.day)
    return [{"id": r["id"], "start": r["day"], "end": r["end_day"], "flow": r["flow"] or "medium"} for r in rows]


def _cycle(pid: int) -> dict:
    t = repo.today()
    periods = _periods(pid)
    starts = [p["start"] for p in periods]
    lengths = [(b - a).days for a, b in zip(starts, starts[1:])]
    sym = repo.rows(db.symptom_log, db.symptom_log.c.persona_id == pid)
    today_syms = sorted(r["symptom"] for r in sym if r["day"] == t)
    ongoing = periods[-1] if periods and periods[-1]["end"] is None and (t - periods[-1]["start"]).days < MAX_PERIOD_DAYS else None
    period_days = set()
    for p in periods:
        end = p["end"] or (min(t, p["start"] + timedelta(days=MAX_PERIOD_DAYS - 1)) if p is ongoing else p["start"])
        period_days |= {(p["start"] + timedelta(days=i)).isoformat() for i in range((end - p["start"]).days + 1)}
    since = (t - starts[-1]).days if starts else None
    first = t.replace(day=1)
    return {"day": since + 1 if starts else None, "last_start": starts[-1].isoformat() if starts else None,
            "period_today": bool(starts) and starts[-1] == t, "ongoing_id": ongoing["id"] if ongoing else None,
            "today_symptoms": today_syms, "today_iso": t.isoformat(),
            "month": first.strftime("%B %Y"), "first_weekday": first.weekday(), "days_in_month": ((first + timedelta(days=32)).replace(day=1) - first).days,
            "today": t.day,
            "period_days": [int(d[8:]) for d in period_days if d[:7] == t.isoformat()[:7]],
            "period_dates": sorted(period_days),
            "symptom_dates": sorted({r["day"].isoformat() for r in sym}),
            "symptoms_by_day": {d: sorted(r["symptom"] for r in sym if r["day"].isoformat() == d) for d in {r["day"].isoformat() for r in sym}},
            "symptom_days": sorted({r["day"].day for r in sym if r["day"].month == t.month and r["day"].year == t.year}),
            "no_period_90": since is not None and since > 90,
            "periods": [{"id": p["id"], "start": p["start"].isoformat(), "end": p["end"].isoformat() if p["end"] else None, "flow": p["flow"],
                         "days": ((p["end"] or t) - p["start"]).days + 1} for p in reversed(periods)][:12],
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
    routing: str | None = None  # local mode: "local" or a Groq model name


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
    day: date | None = None  # a past day: symptoms only, no plan change
    period_today: bool = False
    flow: str | None = None
    symptoms: list[str] = []


class PeriodIn(BaseModel):
    persona: int
    id: int | None = None
    start: date
    end: date | None = None
    flow: Literal["light", "medium", "heavy"] = "medium"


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
        llm.set_mode(body.mode, body.answers, body.photos, body.routing)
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
    if body.day and body.day != t:  # symptoms for a past day: stored, no plan change, no chat message
        if body.day > t or (t - body.day).days > 366:
            raise HTTPException(422, "Pick a day in the past year.")
        with db.engine().begin() as c:
            c.execute(delete(db.symptom_log).where(db.symptom_log.c.persona_id == pid, db.symptom_log.c.day == body.day))
            for s in body.symptoms[:10]:
                c.execute(insert(db.symptom_log).values(persona_id=pid, day=body.day, symptom=s.lower()[:30]))
        return {"message": None, "state": _state(pid)}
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


def _period_problem(pid: int, b: PeriodIn) -> str | None:
    t = repo.today()
    if b.start > t or (b.end and b.end > t):
        return "Dates can't be in the future."
    if b.end and b.end < b.start:
        return "The last day must be on or after the first day."
    if ((b.end or t) - b.start).days + 1 > MAX_PERIOD_DAYS:
        return (f"A period of more than {MAX_PERIOD_DAYS} days is unusual. Please check the dates"
                + ("" if b.end else ", or add the last day") + ". Very long bleeding is a reason to see your doctor.")
    for p in _periods(pid):
        if p["id"] == b.id:
            continue
        end = p["end"] or t
        if b.start <= end and (b.end or t) >= p["start"]:
            return f"This overlaps with your period from {p['start'].strftime('%-d %b')}. Edit that one instead."
    return None


@app.post("/api/cycle/period")
async def save_period(body: PeriodIn):
    """Add a past period, change its dates, or end the ongoing one. Only a period that started in the last 7 days
    may adapt today's plan (Tim, 18 Dec 2026); older entries only update statistics and warnings."""
    pid = _pid(body.persona)
    if body.id is not None and not repo.row(db.cycle_log, db.cycle_log.c.id == body.id, db.cycle_log.c.persona_id == pid):
        raise HTTPException(404, "unknown period")
    problem = _period_problem(pid, body)
    if problem:
        raise HTTPException(422, problem)
    old = repo.row(db.cycle_log, db.cycle_log.c.id == body.id) if body.id is not None else None
    vals = {"day": body.start, "end_day": body.end, "flow": body.flow, "period_start": True}
    with db.engine().begin() as c:
        if old:
            c.execute(update(db.cycle_log).where(db.cycle_log.c.id == body.id).values(**vals))
        else:
            c.execute(insert(db.cycle_log).values(persona_id=pid, **vals))
    t = repo.today()
    newest = _periods(pid)[-1]
    recent = newest["start"] == body.start and (t - body.start).days <= 7 and (not old or old["day"] != body.start)
    if not recent:
        return {"message": None, "state": _state(pid)}
    started = "today" if body.start == t else body.start.strftime("on %-d %B")
    return await _system_turn(pid, f"Cycle log\nPeriod started {started} ({body.flow} flow)",
                              f"Cycle log: period started {started} ({body.flow} flow). Adapt today's plan if it helps "
                              "(cramps or fatigue → gentler workout; cravings → more protein at breakfast).", "cycle_log",
                              "PCOS cycle period gentle exercise")


@app.delete("/api/cycle/period/{period_id}")
async def delete_period(period_id: int, persona: int):
    pid = _pid(persona)
    with db.engine().begin() as c:
        n = c.execute(delete(db.cycle_log).where(db.cycle_log.c.id == period_id, db.cycle_log.c.persona_id == pid)).rowcount
    if not n:
        raise HTTPException(404, "unknown period")
    return {"message": None, "state": _state(pid)}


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


@app.post("/api/scan/confirm")
async def scan_confirm(body: ScanConfirmIn):
    """SB-043: after Lena confirms, the LLM finds the dish with read-only MCP tools in the agent loop (max 5 checked
    calls). Levels come from the compute_levels tool result, computed in code (PROVISIONAL thresholds, SB-020).
    Nothing is stored."""
    pid = _pid(body.persona)
    t0 = time.time()
    try:
        res = await loop.run_scan(body.dish, body.ingredients)
    except Exception as e:
        log.warning("scan loop failed: %s", repr(e)[:300])
        res = loop.LoopResult(stopped="error")
    found = loop.scan_levels(res)
    steps = {"tool_calls": [{"tool": c["tool"], "args": c["args"], "checked": c["checked"]} for c in res.calls],
             "seconds": round(time.time() - t0, 1), "stopped": res.stopped or "done"}
    if not found:
        return {"matched": False, "dish": body.dish, "levels": [], "verdict": "", "steps": steps,
                "summary": "I don't know this dish well enough yet to say how balanced it is.", "tip": "", "source": ""}
    p = repo.person(pid)
    a = answer.grounded_answer(f"{p.name} is eating {found['dish']}. Give ONE short, friendly tip to make this meal more balanced "
                               "next time (e.g. add vegetables, a salad first, a short walk after). No numbers, no portion sizes.",
                               "healthy eating PCOS vegetables fibre wholegrains", p.name, [])
    return {"matched": True, "dish": found["dish"], "levels": found["levels"], "verdict": found["verdict"], "steps": steps,
            "summary": f"Closest dish in our recipe list: {found['dish']}.",
            "tip": a.text if a.grounded else "", "sources": a.sources if a.grounded else []}


# ---------- the web app ----------
# ---------- voice coach (prototype) ----------
@app.on_event("startup")
async def _migrate():
    db.create_all()  # adds new tables/columns to an existing demo database; keeps the data


@app.on_event("startup")
async def _warm_voice():
    asyncio.get_running_loop().run_in_executor(None, tts.warm_up)


class SpeakIn(BaseModel):
    text: str = Field(max_length=600)


@app.post("/api/voice/turn")
async def voice_turn(persona: int = 1, audio: UploadFile = File(...)):
    """Speech → text → the normal chat pipeline (safety gates, router, RAG, output check) → sentences to speak.
    The audio is used once and never stored; the transcript and answer are stored like a typed chat turn."""
    pid = _pid(persona)
    data = await audio.read()
    if len(data) > 8_000_000:
        raise HTTPException(413, "audio too long")
    t0 = time.time()
    try:
        text, stt_model = await asyncio.to_thread(stt.transcribe, data, audio.filename or "speech.webm")
    except Exception as e:
        log.warning("speech recognition failed: %s", repr(e)[:300])
        raise HTTPException(503, "Speech recognition is not available right now.")
    finally:
        del data
    t1 = time.time()
    if len(text) < 2:
        return {"heard": "", "sentences": [], "message": None, "timing": {"stt": round(t1 - t0, 2)}, "stt_model": stt_model}
    llm.start_tracking()
    msg = await chat.handle(pid, text)
    t2 = time.time()
    return {"heard": text, "sentences": tts.sentences(msg.get("text", "")), "message": _tag(msg), "state": _state(pid),
            "timing": {"stt": round(t1 - t0, 2), "coach": round(t2 - t1, 2)}, "stt_model": stt_model}


@app.post("/api/voice/speak")
def voice_speak(body: SpeakIn):  # plain def: FastAPI runs it in a thread, so speaking doesn't block chat
    if not tts.ready():
        raise HTTPException(503, "Voice model missing: run scripts/get_voice_models.sh")
    return Response(tts.speak(body.text), media_type="audio/wav")


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)


@app.get("/")
def index():
    return FileResponse(WEB / "index.html")


app.mount("/static", StaticFiles(directory=WEB), name="static")
