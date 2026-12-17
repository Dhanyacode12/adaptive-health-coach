"""Allergen detector: the 14 EU allergens from a recipe's ingredient list (rule R-FOOD-02/03).

Food.com has no allergen field, and its tags are user-chosen, so allergens are derived
from the ingredient names. Checked against hand-checked labels in the allergen audit
(src/data/allergen_audit.py, safety-rules.md §4.4).
"""

import re

ALLERGENS = ("gluten", "crustaceans", "eggs", "fish", "peanuts", "soy", "milk", "tree_nuts",
             "celery", "mustard", "sesame", "sulphites", "lupin", "molluscs")

# Version 2 (after audit round 1): hidden allergens in compound products added.
# Pine nuts count as tree nuts (FDA list; proposed for the EU) to be safe. Coconut does not (EU and FDA).
WORDS: dict[str, list[str]] = {
    "gluten": ["flour", "wheat", "barley", "rye", "oats", "oat", "spelt", "bread", "breadcrumb", "breadcrumbs",
               "bread crumbs", "crumbs", "toast", "panko", "pasta", "noodles", "macaroni", "spaghetti", "linguine",
               "fusilli", "penne", "angel hair", "pasta shells", "couscous", "bulgur", "semolina", "cake mix",
               "angel food cake", "pie shell", "pie crust", "rolls", "bun", "buns", "tortilla", "wafer", "cracker",
               "crackers", "graham cracker", "oreo", "cookies", "biscuit", "teriyaki", "soy sauce", "wheat germ",
               "cream of mushroom soup", "bouillon", "crispix", "rice krispies"],
    "crustaceans": ["shrimp", "prawn", "crab", "lobster", "crayfish", "langoustine"],
    "eggs": ["egg", "eggs", "egg yolk", "egg yolks", "mayonnaise", "miracle whip", "thousand island", "meringue",
             "angel food cake", "aioli"],
    "fish": ["fish", "salmon", "tuna", "trout", "cod", "anchovy", "anchovies", "sardine", "swai", "tilapia",
             "worcestershire", "fish sauce", "caesar dressing"],
    "peanuts": ["peanut", "peanuts", "peanut butter", "groundnut"],
    "soy": ["soy", "soya", "tofu", "edamame", "miso", "tempeh", "teriyaki", "chocolate chips", "chocolate chip",
            "oreo"],
    "milk": ["milk", "butter", "cheese", "cream", "yogurt", "yoghurt", "creme fraiche", "sour cream", "ghee",
             "smen", "paneer", "whey", "half-and-half", "alfredo", "ice cream", "condensed milk", "caramels",
             "parmesan", "mozzarella", "cheddar", "pudding mix", "whipped topping"],
    "tree_nuts": ["almond", "almonds", "walnut", "pecan", "hazelnut", "cashew", "pistachio", "macadamia",
                  "brazil nut", "pine nut", "pine nuts", "nuts", "nut", "praline", "marzipan", "pesto", "almond extract", "nutella"],
    "celery": ["celery", "celeriac", "celery seed", "celery seeds", "celery salt"],
    "mustard": ["mustard", "dijon", "miracle whip"],
    "sesame": ["sesame", "tahini", "sesame oil"],
    "sulphites": ["wine", "sherry", "marsala", "balsamic", "dried fruit", "raisins", "dried apricots", "port"],
    "lupin": ["lupin", "lupine"],
    "molluscs": ["mussel", "clam", "oyster", "squid", "octopus", "scallop", "calamari"],
}

# Words that look like an allergen but aren't one (checked before the patterns run).
NOT_ALLERGEN = ["peanut butter", "coconut milk", "coconut cream", "cocoa butter", "butternut", "nutmeg",
                "coconut", "cream of tartar", "buttermilk"]
# Exceptions: "peanut butter" is not milk, but it is peanut; "buttermilk" is milk. Handled in detect().

# Compound products whose content varies by brand: treated as "unclear" → blocked for anyone
# with an allergy (R-FOOD-03).
UNCLEAR = ["broth", "stock", "bouillon", "seasoning", "sauce", "mix", "spray", "chips", "margarine", "shortening",
           "frosting", "relish", "pie filling", "soup", "dressing", "cereal", "krispies", "crispix", "popcorn",
           "cocktail", "liqueur", "kahlua", "baileys", "coconut"]

_PATTERNS = {a: re.compile(r"\b(" + "|".join(map(re.escape, sorted(ws, key=len, reverse=True))) + r")s?\b")
             for a, ws in WORDS.items()}
_NOT = re.compile(r"\b(" + "|".join(map(re.escape, NOT_ALLERGEN)) + r")\b")
_UNCLEAR = re.compile(r"\b(" + "|".join(map(re.escape, UNCLEAR)) + r")s?\b")


def detect(ingredients: list[str]) -> set[str]:
    """Return the allergens found in a list of ingredient names."""
    text = " ; ".join(i.lower() for i in ingredients)
    found = set()
    if re.search(r"\bpeanut butter\b", text):
        found.add("peanuts")
    if re.search(r"\bbuttermilk\b", text):
        found.add("milk")
    text = _NOT.sub(" ", text)
    return found | {a for a, p in _PATTERNS.items() if p.search(text)}


def unclear(ingredients: list[str]) -> list[str]:
    """Ingredients whose allergens can't be known from the name (brand-dependent products)."""
    return [i for i in ingredients if _UNCLEAR.search(i.lower())]
