"""Plan rules (gate 3, plan part). PROVISIONAL values until SB-011 sets the rule content.

Used by the plan generator, the MCP tools and the evaluation, so tests check exactly what runs.
"""

from dataclasses import dataclass, field

CALORIE_FLOOR_DAY = 1500  # hidden minimum per day (D5: never shown to the user); SB-011 decides the real value
MAIN_SLOTS = ("breakfast", "lunch", "dinner")
ALL_SLOTS = ("breakfast", "snack1", "lunch", "snack2", "dinner")
ADJUSTMENTS = ("more_protein", "more_fibre", "bigger_snack", "quicker_recipe")  # allowed list (F9); final list: SB-011
WORKOUT_LEVELS = ("gentler", "standard")


@dataclass
class Person:
    persona_id: int
    name: str
    diet: str
    cuisine: str
    max_cook_min: int
    allergies: list[str] = field(default_factory=list)
    dislikes: list[str] = field(default_factory=list)


def recipe_problems(recipe: dict, p: Person) -> list[str]:
    """Hard rules for one recipe. An empty list means it may go into the plan."""
    out = []
    tags = [t.lower() for t in recipe.get("allergen_tags") or []]
    for a in p.allergies:
        if a.lower() in tags:
            words = ", ".join(recipe.get("contains") or []) or a
            out.append(f"contains {words} ({a}: {p.name}'s allergy)")
    diet_tags = recipe.get("diet_tags") or []
    if p.diet == "vegetarian" and not ({"vegetarian", "vegan"} & set(diet_tags)):
        out.append("not vegetarian")
    if p.diet == "vegan" and "vegan" not in diet_tags:
        out.append("not vegan")
    text = (recipe["name"] + " " + recipe.get("en", "") + " " + " ".join(recipe.get("contains") or [])).lower()
    for d in p.dislikes:
        if d.lower() in text:
            out.append(f"{p.name} doesn't like {d}")
    return out


def day_problems(recipes_of_day: list[dict]) -> list[str]:
    """Rules for a whole day: regular meals and the hidden calorie floor."""
    out = []
    if len(recipes_of_day) < len(ALL_SLOTS):
        out.append("fewer than 5 meals: regular meals every 3-4 hours")
    if sum(r.get("kcal") or 0 for r in recipes_of_day) < CALORIE_FLOOR_DAY:
        out.append("below the safe daily minimum")
    return out
