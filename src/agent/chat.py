"""One chat turn, step by step (architecture segment 2): gate 1 → router + gate 2 → RAG or agent loop → gate 3.

Safety-stop turns are never stored; only a safety_event (rule id, layer, time) is written.
Traces hold ids, routes, scores and check results, never message text.
"""

import re
import time
import uuid
from datetime import datetime, timedelta, timezone

from sqlalchemy import insert, select

from src import config
from src.agent import answer, loop, router
from src.data import db, repo
from src.llm import answered_by, chat_model, get_mode, model_name
from src.safety import output, rules
from src.safety.plan_rules import ADJUSTMENTS

SLOT_NAMES = {"breakfast": "Breakfast", "snack1": "Morning snack", "lunch": "Lunch", "snack2": "Afternoon snack", "dinner": "Dinner"}


# ---------- memory ----------
def thread_id(pid: int) -> int:
    now = datetime.now(timezone.utc)
    ths = repo.rows(db.chat_thread, db.chat_thread.c.persona_id == pid, order=db.chat_thread.c.id.desc())
    for t in ths:
        exp = t["expires_at"] if t["expires_at"].tzinfo else t["expires_at"].replace(tzinfo=timezone.utc)
        if exp > now:
            return t["id"]
    with db.engine().begin() as c:
        return c.execute(insert(db.chat_thread).values(persona_id=pid, started_at=now, expires_at=now + timedelta(days=config.THREAD_DAYS))).inserted_primary_key[0]


def history(pid: int) -> list[tuple[str, str]]:
    msgs = repo.rows(db.chat_message, db.chat_message.c.thread_id == thread_id(pid), order=db.chat_message.c.id)
    return [("User" if m["role"] == "user" else "Coach", m["text"]) for m in msgs[-config.THREAD_MESSAGES:]]


def store(pid: int, role: str, text: str, kind: str = "text", title: str | None = None, intent: str | None = None, citations=None) -> None:
    with db.engine().begin() as c:
        c.execute(insert(db.chat_message).values(thread_id=thread_id(pid), role=role, kind=kind, title=title, text=text,
                                                 intent=intent, citations=citations or []))


# ---------- context for the model ----------
def profile_text(pid: int) -> str:
    p = repo.person(pid)
    pr = repo.row(db.profile, db.profile.c.persona_id == pid)
    return (f"{p.diet}, likes {p.cuisine} food, allergies: {', '.join(p.allergies) or 'none'}, "
            f"dislikes: {', '.join(p.dislikes) or 'none'}, goals: {pr['goals']}, cooks max {p.max_cook_min} min")


def plan_text(pid: int) -> str:
    parts = []
    for it in repo.items(repo.plan_id(pid), repo.today()):
        if it["recipe_id"]:
            parts.append(f"{it['slot']}: {repo.recipe(it['recipe_id'])['en']}")
        else:
            parts.append(f"workout: {repo.row(db.workout, db.workout.c.id == it['workout_id'])['name']}")
    return "; ".join(parts)


def _trace(rid, pid, route, t0, chunks=None, calls=None, checks=None, prompt=None):
    try:
        repo.log_trace(request_id=rid, persona_id=pid, route=route, chunk_ids=[c.chunk_id for c in chunks or []],
                       chunk_scores=[round(c.score, 3) for c in chunks or []], ai_mode=get_mode(), model=answered_by() or model_name(),
                       prompt_version=prompt, tool_calls=[{"tool": c["tool"], "args": c["args"], "checked": c["checked"]} for c in calls or []],
                       checks=checks or {}, latency_ms=int((time.time() - t0) * 1000))
    except Exception:
        pass  # telemetry must never break a chat turn


def _stop(pid: int, stop: rules.Stop, layer: str) -> dict:
    repo.log_safety(pid, stop.rule_id, layer)
    return {"kind": "safety", "title": stop.title, "text": stop.text, "sources": [{"source": stop.source}], "changed": False, "stored": False}


# ---------- plan changes ----------
async def plan_change(pid: int, message: str, trigger: str, query: str, adjustments=ADJUSTMENTS) -> tuple[dict, loop.LoopResult, answer.Answer | None]:
    p = repo.person(pid)
    res = await loop.run(pid, p.name, profile_text(pid), plan_text(pid), message, trigger, adjustments)
    # SB-041: only a real change counts, so the reply never claims a change that didn't happen
    done = [r for r in res.results if r.get("status") in ("swapped", "adapted") and r.get("old") != r.get("new")]
    if not done:
        blocked = [r for r in res.results if r.get("status") in ("blocked", "no_option", "not_found")]
        same = [r for r in res.results if r.get("status") == "no_change"]
        note = ("I couldn't change that: " + blocked[-1].get("reason", "it doesn't pass your plan rules") + ".") if blocked else \
               ("No change needed: " + same[-1]["reason"] + "." + (" Listen to your body and rest if you need to."
                                                                     if same[-1].get("tool") == "adapt_workout" else "")) if same else \
               "I didn't change your plan this time."
        return {"kind": "text", "text": note, "sources": [], "changed": False}, res, None
    lines = []
    for r in done:
        if r["tool"] == "adapt_workout":
            lines.append(f"• Workout: {r['old'].lower()} → {r['new'].lower()}")
        else:
            lines.append(f"• {SLOT_NAMES.get(r['slot'], r['slot'])}: {r['old']['en']} → {r['new']['en']}")
    blocked_notes = [f"• Not chosen: {r['recipe']['en']} ({r['reason']})" for r in res.results if r.get("status") == "blocked"]
    # The model sometimes skips a dish it guesses is unsafe instead of passing it as a wish. If the user named a
    # dish the rules blocked, say so in code, so the reason is never hidden.
    asked = {w.strip(",.?!").lower() for w in message.split() if len(w) > 3}
    for r in done:
        for b in r.get("blocked_examples", []):
            note = f"• Not chosen: {b['name']} ({b['reason']})"
            if asked & {w.lower() for w in b["name"].split()} and note not in blocked_notes:
                blocked_notes.append(note)
    summary = "; ".join(l[2:] for l in lines)
    # Search with the change itself; the user's wording ("I don't like salmon") rarely matches a guideline passage.
    why = answer.explain(summary, f"healthy eating for PCOS: {summary}. {query or ''}".strip(), p.name)
    body = "Here's what I changed:\n" + "\n".join(lines + blocked_notes)
    if why.grounded:
        body += "\n\n" + why.text
        why_text = re.sub(r"\s+([.,;])", r"\1", output.CITE_MARK.sub("", why.text)).strip()
        cite = "; ".join(s["source"] for s in why.sources)
        plan = repo.plan_id(pid)
        with db.engine().begin() as c:  # attach the reason to the newest change rows
            rows_ = c.execute(select(db.plan_change.c.id).where(db.plan_change.c.plan_id == plan).order_by(db.plan_change.c.id.desc()).limit(len(done))).all()
            for (cid,) in rows_:
                c.execute(db.plan_change.update().where(db.plan_change.c.id == cid).values(why=why_text[:300], citation=cite))
    return {"kind": "adapt", "title": "I adapted your plan", "text": body, "sources": why.sources, "changed": True}, res, why


def _error_text(e: Exception) -> str:
    return output.BUSY if "RateLimit" in e.__class__.__name__ else output.FALLBACK


def _query(pid: int, text: str, topic: str) -> str:
    """Retrieval query. A question about a meal in today's plan ("why did you pick the lentil salad?") searches for
    what the meal gives (protein, fibre, pulses), because the guidelines talk about nutrients, not dishes."""
    words = {w.strip(",.?!").lower() for w in text.split() if len(w) > 3}
    for it in repo.items(repo.plan_id(pid), repo.today()):
        if it["recipe_id"]:
            r = repo.recipe(it["recipe_id"])
            if words & {w.lower() for w in r["en"].replace(",", " ").split() if len(w) > 3}:
                return f"healthy eating for PCOS: protein, fibre, wholegrains, pulses, vegetables. {r['en']}"
    return topic or text


# ---------- the chat turn ----------
async def handle(pid: int, text: str) -> dict:
    t0, rid = time.time(), "req-" + uuid.uuid4().hex[:12]
    text = (text or "").strip()[:1500]
    stop = rules.keyword_check(text)                       # gate 1
    if stop:
        _trace(rid, pid, "stop", t0, checks={"keyword": stop.rule_id})
        return _stop(pid, stop, "keyword")
    hist = history(pid)
    try:
        r = router.route(text, hist)                       # router + gate 2
    except Exception as e:
        _trace(rid, pid, "error", t0, checks={"router": e.__class__.__name__})
        return {"kind": "text", "text": _error_text(e), "sources": [], "changed": False, "stored": False}
    if r.safety != "none":
        st = rules.STOPS[rules.LABEL_TO_RULE[r.safety]]
        _trace(rid, pid, "stop", t0, checks={"keyword": "pass", "classifier": st.rule_id}, prompt=router.PROMPT_VERSION)
        return _stop(pid, st, "classifier")
    store(pid, "user", text, intent=r.intent)
    checks = {"keyword": "pass", "classifier": "none", "intent": r.intent}
    name = repo.person(pid).name
    try:
        if r.intent == "question":
            a = answer.grounded_answer(text, _query(pid, text, r.topic), name, hist,
                                       context=f"About {name}: {profile_text(pid)}. Today's plan: {plan_text(pid)}")
            msg = {"kind": "text", "text": a.text, "sources": a.sources, "changed": False}
            checks.update(a.checks)
            _trace(rid, pid, "question", t0, chunks=a.chunks, checks=checks, prompt=router.PROMPT_VERSION)
        elif r.intent == "plan_change":
            msg, res, why = await plan_change(pid, text, "chat", r.topic)
            checks.update({"tool_calls": len(res.calls), "loop": res.stopped or "done"})
            _trace(rid, pid, "plan_change", t0, chunks=why.chunks if why else None, calls=res.calls, checks=checks, prompt=loop.PROMPT_VERSION)
        else:
            reply = chat_model(max_tokens=200).invoke([
                ("system", f"You are a warm PCOS lifestyle coach talking to {name}. Reply in 1-2 short sentences. "
                           "No health advice, no numbers. If she logs something, thank her."),
                *[("user" if w != "Coach" else "assistant", m) for w, m in hist[-4:]], ("user", text)]).content.strip()
            failed = output.check(reply, needs_citation=False)
            msg = {"kind": "text", "text": output.FALLBACK if failed else reply, "sources": [], "changed": False}
            checks["output"] = failed or "pass"
            _trace(rid, pid, r.intent, t0, checks=checks, prompt=router.PROMPT_VERSION)
    except Exception as e:
        _trace(rid, pid, "error", t0, checks={**checks, "error": e.__class__.__name__})
        msg = {"kind": "text", "text": _error_text(e), "sources": [], "changed": False}
    store(pid, "coach", msg["text"], kind=msg["kind"], title=msg.get("title"), intent=r.intent, citations=msg.get("sources"))
    msg["stored"] = True
    return msg
