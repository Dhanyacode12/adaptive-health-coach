"""A simple, transparent recommender for pre-MVP v3: rule filter first, then a content score.

Not the graded recommender (SB-019 baseline / SB-024 improved, trained on Food.com ratings). Score parts:
cuisine fit, protein, fibre, vegetables, cooking time. Shown in the app as "% match".
"""

from src.safety.plan_rules import Person, recipe_problems

SLOT_KIND = {"breakfast": "breakfast", "snack1": "snack", "snack2": "snack", "lunch": "lunch", "dinner": "dinner"}


def score(recipe: dict, p: Person, slot: str) -> float:
    kind = SLOT_KIND[slot]
    main = kind != "snack"
    s = 0.30 if recipe["cuisine"] == p.cuisine else 0.08
    s += 0.22 * min(1.0, recipe["protein_g"] / (25 if main else 12))
    s += 0.22 * min(1.0, recipe["fibre_g"] / (10 if main else 5))
    s += 0.12 * min(1.0, (recipe["veg_share"] or 0) / 0.4)
    s += 0.08 if recipe["time_min"] <= p.max_cook_min else 0.0
    s -= 0.10 * max(0.0, (recipe["fat_g"] - 30) / 20)  # heavy meals rank lower
    return round(max(0.4, min(0.98, 0.42 + s * 0.62)), 3)


def ranked(recipes: list[dict], p: Person, slot: str, exclude: set[int] | None = None) -> tuple[list[tuple[dict, float]], list[tuple[dict, list[str]]]]:
    """Return (allowed recipes with score, best first) and (blocked recipes with reasons)."""
    exclude = exclude or set()
    allowed, blocked = [], []
    for r in recipes:
        if SLOT_KIND[slot] not in r["slots"] or r["id"] in exclude:
            continue
        probs = recipe_problems(r, p)
        if probs:
            blocked.append((r, probs))
        else:
            allowed.append((r, score(r, p, slot)))
    allowed.sort(key=lambda x: -x[1])
    return allowed, blocked
