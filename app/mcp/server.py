"""MCP server with the plan tools (architecture segment 3) and the read-only dish scan tools (segment 7).
Run: uv run python -m app.mcp.server

Only the backend may call it (bearer token, bound to 127.0.0.1). persona_id and trigger are filled in by the
backend, never by the model. Every result passes the plan rules (src/safety/plan_rules.py) inside the tool.
"""

from datetime import date, timedelta
from typing import Literal

import uvicorn
from mcp.server.fastmcp import FastMCP
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from src import config
from src.data import db, repo
from src.data.sample_recipes import GENTLER, STANDARD
from src.recommender.simple import SLOT_KIND, ranked, score
from src.safety.plan_rules import ADJUSTMENTS, day_problems, recipe_problems
from src.scan import levels as scan_levels

mcp = FastMCP("pcos-plan-tools", stateless_http=True, json_response=True)

Slot = Literal["breakfast", "snack1", "lunch", "snack2", "dinner"]
Trigger = Literal["chat", "checkin", "cycle_log", "activity_log", "swap_button"]
SLOT_LABEL = {"breakfast": "breakfast", "snack1": "morning snack", "lunch": "lunch", "snack2": "afternoon snack", "dinner": "dinner"}
WEEKDAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
WHY = {"chat": "You asked for it in the chat.", "checkin": "From your weekly check-in.", "cycle_log": "From your cycle log.",
       "activity_log": "From your activity log.", "swap_button": "You tapped Swap."}


def _day(day: str) -> date:
    d = (day or "today").strip().lower()
    t = repo.today()
    if d == "today":
        return t
    if d == "tomorrow":
        return t + timedelta(days=1)
    if d in WEEKDAYS:
        return repo.week_start() + timedelta(days=WEEKDAYS.index(d))
    return date.fromisoformat(d)


def _label(d: date) -> str:
    t = repo.today()
    return "Today" if d == t else "Tomorrow" if d == t + timedelta(days=1) else d.strftime("%A")


def _day_ok(plan: int, d: date, slot: str, new_recipe: dict) -> list[str]:
    rec = []
    for it in repo.items(plan, d):
        if it["recipe_id"]:
            rec.append(new_recipe if it["slot"] == slot else repo.recipe(it["recipe_id"]))
    return day_problems(rec)


def _brief(r: dict) -> dict:
    return {"id": r["id"], "name": r["name"], "en": r["en"]}


@mcp.tool()
def swap_meal(persona_id: int, trigger: Trigger, slot: Slot, day: str = "today", wish: str | None = None,
              dislike: str | None = None) -> dict:
    """Swap one planned meal for another that passes all plan rules.

    slot: which meal. day: 'today', 'tomorrow', a weekday or YYYY-MM-DD. wish: a dish the user asked for by name
    (optional). dislike: a food the user said she doesn't like, saved as a preference (optional).
    """
    p = repo.person(persona_id)
    d, plan = _day(day), repo.plan_id(persona_id)
    current = repo.item(plan, d, slot)
    if not current:
        return {"status": "error", "reason": f"no {slot} planned on {d}"}
    old = repo.recipe(current["recipe_id"])
    if dislike:
        repo.add_preference(persona_id, "dislike", dislike.strip().lower(), "chat_action" if trigger == "chat" else "swap")
        p = repo.person(persona_id)
    candidates = [r for r in repo.recipes() if SLOT_KIND[slot] in r["slots"]]
    if wish:
        words = [w for w in wish.lower().split() if len(w) > 3]
        match = next((r for r in candidates if all(w in (r["name"] + " " + r["en"]).lower() for w in words)), None) \
            or next((r for r in candidates if any(w in (r["name"] + " " + r["en"]).lower() for w in words)), None)
        if not match:
            return {"status": "not_found", "reason": f"no recipe matching '{wish}' for {SLOT_LABEL[slot]}"}
        if match["id"] == old["id"]:  # SB-041: the wish is what is already planned
            return {"status": "no_change", "reason": f"{old['en']} is already {p.name}'s {SLOT_LABEL[slot]}"}
        probs = recipe_problems(match, p) or _day_ok(plan, d, slot, match)
        if probs:
            return {"status": "blocked", "recipe": _brief(match), "reason": "; ".join(probs)}
        new, s = match, score(match, p, slot)
    else:
        allowed, blocked = ranked(list(repo.recipes()), p, slot, exclude={old["id"]})
        allowed = [(r, s) for r, s in allowed if not _day_ok(plan, d, slot, r)]
        if not allowed:
            return {"status": "no_option", "reason": "no other recipe passes the rules"}
        new, s = allowed[0]
    repo.update_item(current["id"], recipe_id=new["id"], match_score=s, why=None, citation=None, tag="Swapped")
    what = f"{_label(d)}: {SLOT_LABEL[slot]} swapped to {new['en']}"
    repo.add_change(plan, current["id"], what, WHY[trigger] + (f" You don't like {dislike}." if dislike else ""), trigger)
    _, blocked = ranked(list(repo.recipes()), repo.person(persona_id), slot)
    return {"status": "swapped", "day": str(d), "slot": slot, "old": _brief(old), "new": _brief(new), "match": s,
            "blocked_examples": [{"name": b["en"], "reason": "; ".join(r)} for b, r in blocked[:2]]}


@mcp.tool()
def adapt_meal(persona_id: int, trigger: Trigger, slot: Slot, adjustment: str, day: str = "today") -> dict:
    """Adapt one planned meal with an allowed adjustment: more_protein, more_fibre, bigger_snack or quicker_recipe."""
    if adjustment not in ADJUSTMENTS:
        return {"status": "error", "reason": f"adjustment must be one of {list(ADJUSTMENTS)}"}
    p = repo.person(persona_id)
    d, plan = _day(day), repo.plan_id(persona_id)
    current = repo.item(plan, d, slot)
    if not current:
        return {"status": "error", "reason": f"no {slot} planned on {d}"}
    c = repo.recipe(current["recipe_id"])
    test = {
        "more_protein": lambda r: r["protein_g"] >= c["protein_g"] + 5,
        "more_fibre": lambda r: r["fibre_g"] >= c["fibre_g"] + 3,
        "bigger_snack": lambda r: SLOT_KIND[slot] == "snack" and r["kcal"] >= c["kcal"] + 40,
        "quicker_recipe": lambda r: r["time_min"] <= max(15, c["time_min"] - 10),
    }[adjustment]
    allowed, _ = ranked(list(repo.recipes()), p, slot, exclude={c["id"]})
    first_word = c["en"].split()[0].lower()
    options = [(r, s + (0.2 if first_word in r["en"].lower() else 0)) for r, s in allowed if test(r) and not _day_ok(plan, d, slot, r)]
    if not options:
        return {"status": "no_option", "reason": f"no {SLOT_LABEL[slot]} with {adjustment.replace('_', ' ')} passes the rules"}
    new = max(options, key=lambda x: x[1])[0]
    s = score(new, p, slot)
    repo.update_item(current["id"], recipe_id=new["id"], match_score=s, why=None, citation=None, tag="Adapted")
    what = f"{_label(d)}: {adjustment.replace('_', ' ')} at {SLOT_LABEL[slot]} ({new['en']})"
    repo.add_change(plan, current["id"], what, WHY[trigger], trigger)
    return {"status": "adapted", "day": str(d), "slot": slot, "adjustment": adjustment, "old": _brief(c), "new": _brief(new),
            "protein_g": [c["protein_g"], new["protein_g"]], "fibre_g": [c["fibre_g"], new["fibre_g"]]}


@mcp.tool()
def adapt_workout(persona_id: int, trigger: Trigger, level: Literal["gentler", "standard"], day: str = "today") -> dict:
    """Make a planned workout gentler (e.g. tired, cramps, felt hard) or set it back to standard."""
    d, plan = _day(day), repo.plan_id(persona_id)
    current = repo.item(plan, d, "workout")
    if not current:
        return {"status": "error", "reason": f"no workout planned on {d}"}
    mapping = GENTLER if level == "gentler" else STANDARD
    new_id = mapping.get(current["workout_id"], current["workout_id"])
    if new_id == current["workout_id"]:
        w = repo.row(db.workout, db.workout.c.id == current["workout_id"])
        return {"status": "no_change", "reason": f"{_label(d).lower()}'s workout ({w['name'].lower()}) is already {'as gentle as it gets' if level == 'gentler' else 'the standard one'}"}
    old = repo.row(db.workout, db.workout.c.id == current["workout_id"])
    new = repo.row(db.workout, db.workout.c.id == new_id)
    repo.update_item(current["id"], workout_id=new_id, tag="Adapted", why=None, citation=None)
    repo.add_change(plan, current["id"], f"{_label(d)}: {new['name'].lower()} instead of {old['name'].lower()}", WHY[trigger], trigger)
    return {"status": "adapted", "day": str(d), "old": old["name"], "new": new["name"], "minutes": new["minutes"]}


# ---------- dish scan tools: read-only, nothing is written (SB-043) ----------
@mcp.tool()
def get_nutrients(food: str) -> dict:
    """Look up a dish or food in our nutrient data. Read-only. Returns the matching dish with its recipe_id, or
    not_found: then try a shorter or more common English name."""
    r = scan_levels.find(food)
    if not r:
        return {"status": "not_found", "reason": f"no dish matching '{food}' in the nutrient data"}
    return {"status": "found", "recipe_id": r["id"], "dish": r["en"]}


@mcp.tool()
def compute_levels(recipe_id: int) -> dict:
    """Say how balanced a dish is (plenty / some / a little) from its composition. Read-only; code computes the levels."""
    r = repo.recipe(recipe_id)
    if not r:
        return {"status": "error", "reason": f"unknown recipe_id {recipe_id}"}
    lv, verdict = scan_levels.compute(r)
    return {"status": "computed", "recipe_id": r["id"], "dish": r["en"], "levels": lv, "verdict": verdict}


class TokenCheck(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        if request.headers.get("authorization") != f"Bearer {config.MCP_TOKEN}":
            return JSONResponse({"error": "unauthorized"}, status_code=401)
        return await call_next(request)


def app():
    a = mcp.streamable_http_app()
    a.add_middleware(TokenCheck)
    return a


if __name__ == "__main__":
    uvicorn.run(app(), host=config.MCP_HOST, port=config.MCP_PORT, log_level="warning")
