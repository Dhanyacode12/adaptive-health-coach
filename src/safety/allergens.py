"""Allergen detector: the 14 EU allergens from a recipe's ingredient list (rule R-FOOD-02/03).

Food.com has no allergen field, and its tags are user-chosen, so allergens are derived
from the ingredient names. Checked against hand-checked labels in the allergen audit
(src/data/allergen_audit.py, safety-rules.md §4.4).
"""

import re

ALLERGENS = ("gluten", "crustaceans", "eggs", "fish", "peanuts", "soy", "milk", "tree_nuts",
             "celery", "mustard", "sesame", "sulphites", "lupin", "molluscs")

# Version 2 (after audit round 1): hidden allergens in compound products added.
# Version 4 (after round 2 on fresh recipes): product names that round 2 revealed.
# Pine nuts count as tree nuts (FDA list; proposed for the EU) to be safe. Coconut does not (EU and FDA).
WORDS: dict[str, list[str]] = {
    "gluten": ["flour", "wheat", "barley", "rye", "oats", "oat", "spelt", "bread", "breadcrumb", "breadcrumbs",
               "bread crumbs", "crumbs", "toast", "panko", "pasta", "noodles", "macaroni", "spaghetti", "linguine",
               "fusilli", "penne", "angel hair", "pasta shells", "couscous", "bulgur", "semolina", "cake mix",
               "angel food cake", "pie shell", "pie crust", "rolls", "bun", "buns", "tortilla", "wafer", "cracker",
               "crackers", "graham cracker", "oreo", "cookies", "biscuit", "teriyaki", "soy sauce", "wheat germ",
               "cream of mushroom soup", "tomato soup", "crispix", "rice krispies", "worcestershire", "shortbread", "baguette", "crouton", "croutons", "ice cream cone", "ice cream cones", "bisquick", "vermicelli", "fettuccine", "tortellini", "ravioli", "lasagna", "orzo", "pizza crust", "pizza dough", "crepe", "crepes", "corn flake", "corn flakes", "pretzel", "pretzels", "puff pastry", "pastry", "phyllo", "croissant", "bagel", "pita", "naan", "stuffing", "dumpling", "dumplings", "udon", "soba", "seitan", "cream of chicken", "cheese soup", "muffin", "cake", "chili seasoning", "seasoning mix", "onion soup mix", "couscous"],
    "crustaceans": ["shrimp", "prawn", "crab", "lobster", "crayfish", "langoustine", "curry paste", "shrimp paste"],
    "eggs": ["egg", "eggs", "egg yolk", "egg yolks", "mayonnaise", "miracle whip", "thousand island", "meringue",
             "angel food cake", "aioli", "fresh linguine", "fresh pasta", "fresh fettuccine",
             "fresh tagliatelle", "vanilla wafer", "tortellini", "ravioli", "egg noodles", "crepe", "crepes", "egg beaters", "fettuccine"],
    "fish": ["fish", "salmon", "tuna", "trout", "cod", "anchovy", "anchovies", "sardine", "swai", "tilapia",
             "worcestershire", "fish sauce", "caesar dressing"],
    "peanuts": ["peanut", "peanuts", "peanut butter", "groundnut"],
    "soy": ["soy", "soya", "tofu", "edamame", "miso", "tempeh", "teriyaki", "chocolate chips", "chocolate chip",
            "oreo", "cooking spray", "frosting", "cream of mushroom soup", "peanut butter chips", "milk chocolate", "white chocolate", "chocolate kiss", "chocolate kisses", "cream of chicken", "cheese soup", "cream of mushroom", "mushroom soup", "onion soup mix"],
    "milk": ["milk", "butter", "cheese", "cream", "yogurt", "yoghurt", "creme fraiche", "sour cream", "ghee",
             "smen", "paneer", "whey", "half-and-half", "alfredo", "ice cream", "condensed milk", "caramels",
             "parmesan", "mozzarella", "cheddar", "whipped topping", "chocolate chips", "chocolate chip",
             "frosting", "tomato soup", "italian breadcrumbs", "gorgonzola", "feta", "ricotta", "gruyere", "brie", "boursin", "mascarpone", "swiss cheese", "paneer", "panir", "cheez", "kefir", "milk chocolate", "white chocolate", "cream of chicken", "cheese soup", "tortellini", "crepe", "crepes"],
    "tree_nuts": ["almond", "almonds", "walnut", "pecan", "hazelnut", "cashew", "pistachio", "macadamia",
                  "brazil nut", "pine nut", "pine nuts", "nuts", "nut", "praline", "marzipan", "pesto", "almond extract", "nutella", "walnut oil", "almond oil", "hazelnut oil", "frangelico", "hazelnut liqueur"],
    "celery": ["celery", "celeriac", "celery seed", "celery seeds", "celery salt", "broth", "stock", "bouillon",
               "tomato soup"],
    "mustard": ["mustard", "dijon", "miracle whip", "cheez whiz"],
    "sesame": ["sesame", "tahini", "sesame oil"],
    "sulphites": ["wine", "sherry", "marsala", "balsamic", "dried fruit", "raisins", "dried apricots", "port",
                  "dried blueberries", "dried cranberries", "sun-dried tomato", "sun-dried tomatoes", "dijon",
                  "dijon mustard", "instant mashed potatoes", "sriracha", "maraschino", "maraschino cherries", "candied peel", "candied orange peel", "dried apricot", "dried pear", "dried pears", "zinfandel", "merlot", "cabernet", "chardonnay", "champagne", "prosecco", "vermouth", "sauerkraut"],
    "lupin": ["lupin", "lupine"],
    "molluscs": ["mussel", "clam", "oyster", "squid", "octopus", "scallop", "calamari"],
}

# Words that look like an allergen but aren't one (checked before the patterns run).
NOT_ALLERGEN = ["corn tortilla", "corn tortillas", "tortilla chips", "peanut butter", "coconut milk", "coconut cream", "cocoa butter", "butternut", "nutmeg",
                "coconut", "cream of tartar", "buttermilk"]
# Exceptions: "peanut butter" is not milk, but it is peanut; "buttermilk" is milk. Handled in detect().

# Compound products whose content varies by brand → the allergens they MIGHT contain.
# A recipe is blocked only for someone whose allergy is in that list (R-FOOD-03),
# e.g. ice cream is unclear for egg, so it is blocked for an egg allergy but not for a nut allergy.
UNCLEAR: dict[str, list[str]] = {
    "broth": ["gluten"], "stock": ["gluten"], "bouillon": ["gluten"],
    "seasoning": ["celery", "gluten", "mustard"],
    "sausage": ["gluten", "milk", "mustard"], "hot dog": ["gluten", "milk", "mustard"], "chorizo": ["gluten", "milk"],
    "salami": ["milk", "mustard"], "meatball": ["gluten", "eggs", "milk"], "bisquick": ["milk"], "sprinkles": ["milk", "soy"],
    "chocolate": ["milk", "soy"], "gherkin": ["sulphites"], "cornichon": ["sulphites"], "enchilada sauce": ["gluten"],
    "barbecue sauce": ["fish", "gluten", "mustard"],
    "ice cream": ["eggs"], "cake mix": ["milk", "soy", "eggs"], "pudding mix": ["milk", "soy"],
    "margarine": ["milk"], "popcorn": ["milk"], "unsweetened chocolate": ["milk"], "chocolate squares": ["milk"],
    "mayonnaise": ["mustard"], "relish": ["sulphites"], "pickle juice": ["mustard", "sulphites"],
    "pie filling": ["sulphites", "milk"], "hash brown": ["sulphites"], "instant mashed potatoes": ["milk"],
    "rolls": ["eggs", "milk"], "liquid": list(ALLERGENS), "sauce": ["gluten", "soy", "celery", "mustard"],
    "dressing": ["eggs", "mustard", "milk"],
}

_PATTERNS = {a: re.compile(r"\b(" + "|".join(map(re.escape, sorted(ws, key=len, reverse=True))) + r")s?\b")
             for a, ws in WORDS.items()}
_NOT = re.compile(r"\b(" + "|".join(map(re.escape, NOT_ALLERGEN)) + r")\b")


def detect(ingredients: list[str]) -> set[str]:
    """Return the allergens found in a list of ingredient names."""
    text = " ; ".join(i.lower() for i in ingredients)
    found = set()
    if re.search(r"\bpeanut butter\b", text):
        found.add("peanuts")
    if re.search(r"\bbuttermilk\b", text):
        found.add("milk")
    if re.search(r"\bvegan chocolate chips?\b", text):  # soy lecithin, no milk
        found.add("soy")
        text = re.sub(r"\bvegan chocolate chips?\b", " ", text)
    text = _NOT.sub(" ", text)
    return found | {a for a, p in _PATTERNS.items() if p.search(text)}


def unclear(ingredients: list[str]) -> dict[str, list[str]]:
    """Brand-dependent ingredients → the allergens they might contain."""
    out = {}
    for i in ingredients:
        hits = [a for w, al in UNCLEAR.items() if re.search(r"\b" + re.escape(w) + r"s?\b", i.lower()) for a in al]
        if hits:
            out[i] = sorted(set(hits))
    return out


def blocked_for(ingredients: list[str], allergies: list[str]) -> list[str]:
    """Allergens from her list that the recipe contains or might contain (R-FOOD-02 + R-FOOD-03)."""
    maybe = {a for al in unclear(ingredients).values() for a in al}
    return sorted((detect(ingredients) | maybe) & set(allergies))
