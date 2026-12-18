"""Dish scan levels (architecture segment 7): find a dish in the nutrient data and say how balanced it is.

Levels come from the dish's composition per 100 kcal, so no portion size is needed and no grams are shown.
PROVISIONAL thresholds until SB-020. Used by the read-only MCP tools get_nutrients and compute_levels.
"""
import re

from src.data import repo


FILLER = {"and", "with", "the", "mit", "und", "der", "die", "das", "von", "for", "auf"}


def _tokens(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-zäöüß]+", text.lower()) if len(w) >= 3 and w not in FILLER]


def find(food: str) -> dict | None:
    """The recipe sharing the most words with the food name, or None. The last word usually names the dish
    ("red lentil dal" is a dal), so it counts double."""
    words = _tokens(food)
    weight = {w: 1 for w in words}
    if words:
        weight[words[-1]] = 2
    best, hits = None, 0
    for r in repo.recipes():
        n = sum(weight[w] for w in set(weight) & set(_tokens(r["name"] + " " + r["en"])))
        if n > hits:
            best, hits = r, n
    return best


def _level(value: float, some: float, plenty: float) -> str:
    return "plenty" if value >= plenty else "some" if value >= some else "a little"


def compute(r: dict) -> tuple[list[dict], str]:
    """Levels and a one-line verdict for one recipe."""
    k = max(r["kcal"], 1) / 100
    levels = [{"name": "Vegetables", "level": _level(r["veg_share"], 0.2, 0.4)},
              {"name": "Fibre", "level": _level(r["fibre_g"] / k, 1.5, 3.0)},
              {"name": "Protein", "level": _level(r["protein_g"] / k, 4.0, 7.0)},
              {"name": "Carbs", "level": _level(r["carbs_g"] * 4 / k, 30, 50)},
              {"name": "Fat", "level": _level(r["fat_g"] * 9 / k, 30, 40)}]
    lv = {x["name"]: x["level"] for x in levels}
    heavy = lv["Fibre"] == "a little" and (lv["Carbs"] == "plenty" or lv["Fat"] == "plenty")
    verdict = "Heavy for one meal" if heavy else "Well balanced" if lv["Fibre"] != "a little" and lv["Protein"] != "a little" else "OK, could be more balanced"
    return levels, verdict
