"""Create the database and the demo state for Lena and Anna (fictional). Run: uv run python -m src.data.seed

Lena follows prototype v2. Anna's values marked as assumptions are not confirmed by the team yet.
"""

from datetime import date, datetime, timedelta, timezone

from sqlalchemy import delete, insert

from src import config
from src.data import db, repo
from src.data.sample_recipes import RECIPES, WEEK_PATTERN, WORKOUTS
from src.recommender.simple import ranked
from src.safety.plan_rules import ALL_SLOTS

TIMES = {"breakfast": "7:30", "snack1": "10:30", "lunch": "13:00", "snack2": "16:00", "dinner": "19:00", "workout": "18:00"}

PERSONAS = [
    dict(persona=dict(id=1, name="Lena", age=29, city="Berlin", kind="demo"),
         profile=dict(goals="steadier energy, fewer cravings", fitness_level="beginner", cuisine="German", diet="omnivore",
                      budget_eur_week=60, max_cook_min=30, conditions="PCOS", assumptions=[]),
         allergies=["tree nuts"],
         today=dict(breakfast=101, snack1=102, lunch=103, snack2=104, dinner=105)),  # prototype v2's day
    dict(persona=dict(id=2, name="Anna", age=34, city="Frankfurt", kind="demo"),
         profile=dict(goals="steadier energy", fitness_level="beginner", cuisine="Indian", diet="vegetarian",
                      budget_eur_week=70, max_cook_min=30, conditions="PCOS",
                      assumptions=["goals", "fitness level", "budget", "cooking time", "no allergy"]),
         allergies=[], today={}),
]


def build_week(pid: int, start: date, today_pick: dict) -> int:
    p = repo.person(pid)
    all_recipes = list(repo.recipes())
    with db.engine().begin() as c:
        plan = c.execute(insert(db.weekly_plan).values(persona_id=pid, week_start=start, recommender_version="improved")).inserted_primary_key[0]
        shopping: dict[str, dict] = {}
        for d in range(7):
            day = start + timedelta(days=d)
            used: set[int] = set()
            for k, slot in enumerate(ALL_SLOTS):
                allowed, _ = ranked(all_recipes, p, slot, exclude=used)
                chosen = None
                if day == repo.today() and slot in today_pick:
                    chosen = next(((r, s) for r, s in allowed if r["id"] == today_pick[slot]), None)
                if not chosen:
                    top = allowed[: min(3, len(allowed))]
                    chosen = top[(d + k) % len(top)]
                r, s = chosen
                used.add(r["id"])
                c.execute(insert(db.plan_item).values(plan_id=plan, day=day, slot=slot, recipe_id=r["id"], time=TIMES[slot], match_score=s))
                for ing in r["ingredients"]:
                    shopping.setdefault(ing["item"], ing)
            c.execute(insert(db.plan_item).values(plan_id=plan, day=day, slot="workout", workout_id=WEEK_PATTERN[d], time=TIMES["workout"]))
        for it in shopping.values():
            c.execute(insert(db.shopping_item).values(plan_id=plan, item=it["item"], qty=it["qty"], grp=it["group"], checked=False))
    return plan


def seed_persona(spec: dict) -> None:
    pid = spec["persona"]["id"]
    repo.clear_persona_data(pid)
    with db.engine().begin() as c:
        for t in (db.allergy, db.profile):
            c.execute(delete(t).where(t.c.persona_id == pid))
        c.execute(delete(db.persona).where(db.persona.c.id == pid))
        c.execute(insert(db.persona).values(**spec["persona"]))
        c.execute(insert(db.profile).values(persona_id=pid, **spec["profile"]))
        for a in spec["allergies"]:
            c.execute(insert(db.allergy).values(persona_id=pid, allergen=a))
    build_week(pid, repo.week_start(), spec["today"])
    with db.engine().begin() as c:
        if pid == 1:  # Lena's history from prototype v2 (fictional)
            for d in (date(2026, 8, 21), date(2026, 9, 26), date(2026, 11, 10)):
                c.execute(insert(db.cycle_log).values(persona_id=pid, day=d, end_day=d + timedelta(days=4), period_start=True, flow="medium"))
            t = repo.today()
            for back in (13, 9, 5):
                c.execute(insert(db.symptom_log).values(persona_id=pid, day=t - timedelta(days=back), symptom="cravings"))
            for back, typ, mins, feel in ((6, "Strength", 30, "ok"), (5, "Walking", 40, "easy"), (3, "Yoga", 30, "easy"), (2, "Cycling", 45, "ok")):
                c.execute(insert(db.activity_log).values(persona_id=pid, day=t - timedelta(days=back), type=typ, minutes=mins, feeling=feel))
        greeting = (f"Hello {spec['persona']['name']}, it's lovely to see you!\nI've planned your day around your PCOS"
                    + (", your nut allergy and your love of German food." if pid == 1 else ", your vegetarian kitchen and your family's favourites.")
                    + "\nHow are you feeling today?")
        now = datetime.now(timezone.utc)
        th = c.execute(insert(db.chat_thread).values(persona_id=pid, started_at=now, expires_at=now + timedelta(days=config.THREAD_DAYS))).inserted_primary_key[0]
        c.execute(insert(db.chat_message).values(thread_id=th, role="coach", kind="text", text=greeting, intent="smalltalk", citations=[]))


def seed(reset: bool = True) -> None:
    db.create_all(reset=reset)
    with db.engine().begin() as c:
        if reset or not c.execute(db.recipe.select().limit(1)).first():
            c.execute(delete(db.recipe))
            c.execute(delete(db.workout))
            c.execute(insert(db.recipe), RECIPES)
            c.execute(insert(db.workout), WORKOUTS)
    repo.recipes.cache_clear()
    for spec in PERSONAS:
        seed_persona(spec)


def reset_persona(pid: int) -> None:
    seed_persona(next(s for s in PERSONAS if s["persona"]["id"] == pid))


if __name__ == "__main__":
    seed()
    print("Seeded Lena and Anna for the week of", repo.week_start())
