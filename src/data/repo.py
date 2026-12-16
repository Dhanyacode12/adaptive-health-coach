"""Small data-access helpers shared by the API, the MCP server and the agents."""

from datetime import date, timedelta
from functools import lru_cache

from sqlalchemy import and_, delete, insert, select, update

from src.data import db
from src.safety.plan_rules import Person


def today() -> date:
    return date.today()


def week_start(d: date | None = None) -> date:
    d = d or today()
    return d - timedelta(days=d.weekday())


def row(table, *where):
    with db.engine().connect() as c:
        r = c.execute(select(table).where(*where)).mappings().first()
        return dict(r) if r else None


def rows(table, *where, order=None):
    q = select(table).where(*where)
    if order is not None:
        q = q.order_by(order)
    with db.engine().connect() as c:
        return [dict(r) for r in c.execute(q).mappings()]


@lru_cache(maxsize=1)
def recipes() -> tuple[dict, ...]:
    return tuple(rows(db.recipe, order=db.recipe.c.id))


def recipe(rid: int) -> dict | None:
    return next((r for r in recipes() if r["id"] == rid), None)


def person(pid: int) -> Person:
    p = row(db.persona, db.persona.c.id == pid)
    if not p:
        raise KeyError(f"unknown persona {pid}")
    pr = row(db.profile, db.profile.c.persona_id == pid)
    return Person(
        persona_id=pid, name=p["name"], diet=pr["diet"], cuisine=pr["cuisine"], max_cook_min=pr["max_cook_min"] or 30,
        allergies=[a["allergen"] for a in rows(db.allergy, db.allergy.c.persona_id == pid)],
        dislikes=[x["item"] for x in rows(db.preference, db.preference.c.persona_id == pid, db.preference.c.kind == "dislike")],
    )


def plan_id(pid: int) -> int | None:
    p = rows(db.weekly_plan, db.weekly_plan.c.persona_id == pid, order=db.weekly_plan.c.week_start.desc())
    return p[0]["id"] if p else None


def items(plan: int, day: date | None = None) -> list[dict]:
    where = [db.plan_item.c.plan_id == plan]
    if day:
        where.append(db.plan_item.c.day == day)
    return rows(db.plan_item, *where, order=db.plan_item.c.id)


def item(plan: int, day: date, slot: str) -> dict | None:
    return row(db.plan_item, db.plan_item.c.plan_id == plan, db.plan_item.c.day == day, db.plan_item.c.slot == slot)


def update_item(item_id: int, **values) -> None:
    with db.engine().begin() as c:
        c.execute(update(db.plan_item).where(db.plan_item.c.id == item_id).values(**values))


def add_change(plan: int, item_id: int | None, what: str, why: str, trigger: str, citation: str | None = None) -> None:
    with db.engine().begin() as c:
        c.execute(insert(db.plan_change).values(plan_id=plan, plan_item_id=item_id, what=what, why=why, trigger=trigger, citation=citation))


def add_preference(pid: int, kind: str, item_name: str, source: str) -> None:
    existing = rows(db.preference, db.preference.c.persona_id == pid, db.preference.c.kind == kind, db.preference.c.item == item_name)
    if not existing:
        with db.engine().begin() as c:
            c.execute(insert(db.preference).values(persona_id=pid, kind=kind, item=item_name, source=source))


def changes(pid: int) -> list[dict]:
    plan = plan_id(pid)
    if not plan:
        return []
    return rows(db.plan_change, db.plan_change.c.plan_id == plan, order=db.plan_change.c.id.desc())


def log_safety(pid: int, rule_id: str, layer: str) -> None:
    with db.engine().begin() as c:
        c.execute(insert(db.safety_event).values(persona_id=pid, rule_id=rule_id, layer=layer))


def log_trace(**values) -> None:
    with db.engine().begin() as c:
        c.execute(insert(db.trace).values(**values))


def clear_persona_data(pid: int) -> None:
    """'Delete all my data' = reset persona: remove everything she created; the seed rebuilds the demo state."""
    with db.engine().begin() as c:
        for t in (db.chat_thread, db.weekly_plan, db.cycle_log, db.symptom_log, db.activity_log, db.checkin,
                  db.preference, db.safety_event, db.trace):
            c.execute(delete(t).where(t.c.persona_id == pid))


def between(col, a, b):
    return and_(col >= a, col <= b)
