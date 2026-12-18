"""Data check for the Food.com dataset.

Answers the question: is this data good enough to train our meal recommender?
Reads the raw CSVs, checks quality, writes a short report to docs/data/data-check-foodcom.md
and saves cleaned recipe and rating tables to data/processed/ for the next steps.

Run:  uv run python src/data/check_foodcom.py
"""

import ast
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "foodcom"
OUT = ROOT / "data" / "processed"
REPORT = ROOT / "docs" / "data" / "data-check-foodcom.md"

# Food.com gives nutrition per serving as: calories, then % of daily value (%DV).
NUTRITION_COLS = ["calories", "fat_pdv", "sugar_pdv", "sodium_pdv", "protein_pdv", "satfat_pdv", "carbs_pdv"]
# Assumption: US daily values used on Food.com around 2019 (sodium 2,400 mg, protein 50 g).
SODIUM_DV_MG = 2400
PROTEIN_DV_G = 50

CUISINES = ["indian", "german", "turkish", "italian", "mexican", "chinese", "greek", "middle-eastern", "african"]
DIET_TAGS = ["vegetarian", "vegan", "low-sodium", "low-calorie", "low-carb", "diabetic", "healthy", "high-protein"]
NUT_WORDS = ["almond", "walnut", "pecan", "cashew", "hazelnut", "pistachio", "macadamia", "peanut", "nut "]

lines = []  # report lines


def say(text=""):
    print(text)
    lines.append(text)


def pct(part, whole):
    return f"{part / whole * 100:.1f}%" if whole else "n/a"


# ---------------------------------------------------------------- recipes
say("# Food.com data check")
say()
say("## 1. Recipes (RAW_recipes.csv)")
rec = pd.read_csv(RAW / "RAW_recipes.csv")
n = len(rec)
say(f"- Rows: {n:,} recipes, {rec['id'].nunique():,} unique ids")
say(f"- Duplicate ids: {rec['id'].duplicated().sum():,}")
missing = rec.isna().sum()
say("- Missing values: " + (", ".join(f"{c} {v:,}" for c, v in missing.items() if v) or "none"))

# parse list columns stored as text
rec["tags"] = rec["tags"].apply(ast.literal_eval)
rec["ingredients"] = rec["ingredients"].apply(ast.literal_eval)
nut = pd.DataFrame(rec["nutrition"].apply(ast.literal_eval).tolist(), columns=NUTRITION_COLS)
rec = pd.concat([rec.drop(columns=["nutrition"]), nut], axis=1)

# convert to units we need for safety rules
rec["sodium_mg"] = rec["sodium_pdv"] * SODIUM_DV_MG / 100
rec["salt_g"] = rec["sodium_mg"] * 2.5 / 1000
rec["protein_g"] = rec["protein_pdv"] * PROTEIN_DV_G / 100

say()
say("### Nutrition per serving")
say(f"- Calories: median {rec['calories'].median():.0f}, 90% of recipes below {rec['calories'].quantile(0.9):.0f}")
say(f"- Calories = 0: {(rec['calories'] == 0).sum():,} recipes ({pct((rec['calories'] == 0).sum(), n)})")
say(f"- Calories > 3,000 per serving (likely errors): {(rec['calories'] > 3000).sum():,} ({pct((rec['calories'] > 3000).sum(), n)})")
say(f"- Salt: median {rec['salt_g'].median():.1f} g per serving (assumes sodium DV = {SODIUM_DV_MG} mg)")
say(f"- Salt > 5 g per serving (a whole day's limit): {(rec['salt_g'] > 5).sum():,} ({pct((rec['salt_g'] > 5).sum(), n)})")

say()
say("### Cooking time")
say(f"- Median {rec['minutes'].median():.0f} min; 0 minutes: {(rec['minutes'] == 0).sum():,}; over 1 day: {(rec['minutes'] > 1440).sum():,}")

say()
say("### Cuisines (by tag)")
for c in CUISINES:
    k = rec["tags"].apply(lambda t: c in t).sum()
    say(f"- {c}: {k:,} recipes ({pct(k, n)})")

say()
say("### Diet tags")
for d in DIET_TAGS:
    k = rec["tags"].apply(lambda t: d in t).sum()
    say(f"- {d}: {k:,} ({pct(k, n)})")

has_nuts = rec["ingredients"].apply(lambda ing: any(w in " ".join(ing) + " " for w in NUT_WORDS))
say(f"- Contain nuts (ingredient words): {has_nuts.sum():,} ({pct(has_nuts.sum(), n)})")
rec["has_nuts"] = has_nuts

# ---------------------------------------------------------------- ratings
say()
say("## 2. Ratings (RAW_interactions.csv)")
inter = pd.read_csv(RAW / "RAW_interactions.csv")
m = len(inter)
say(f"- Rows: {m:,} interactions from {inter['user_id'].nunique():,} users on {inter['recipe_id'].nunique():,} recipes")
say(f"- Date range: {inter['date'].min()} to {inter['date'].max()}")
say(f"- Duplicate (user, recipe) pairs: {inter.duplicated(['user_id', 'recipe_id']).sum():,}")
say(f"- Ratings pointing to unknown recipes: {(~inter['recipe_id'].isin(rec['id'])).sum():,}")
say("- Rating distribution:")
for r, k in inter["rating"].value_counts().sort_index().items():
    say(f"  - {r} stars: {k:,} ({pct(k, m)})")
say("  - Note: 0 means a review without a star rating, not a bad rating.")

per_user = inter.groupby("user_id").size()
per_recipe = inter.groupby("recipe_id").size()
say(f"- Ratings per user: median {per_user.median():.0f}; users with only 1 rating: {pct((per_user == 1).sum(), len(per_user))}")
say(f"- Users with 5+ ratings (usable for personal recommendations): {(per_user >= 5).sum():,}")
say(f"- Ratings per recipe: median {per_recipe.median():.0f}; recipes with only 1 rating: {pct((per_recipe == 1).sum(), len(per_recipe))}")
sparsity = 1 - m / (inter["user_id"].nunique() * inter["recipe_id"].nunique())
say(f"- Sparsity: {sparsity * 100:.4f}% of all user-recipe pairs are empty")

# ---------------------------------------------------------------- verdict
real = inter[inter["rating"] > 0]
say()
say("## 3. What this means for us")
say(f"- Usable star ratings (rating > 0): {len(real):,}")
say(f"- Average star rating: {real['rating'].mean():.2f}. Ratings are very positive, so 'liked' must be defined carefully (for example 5 stars = liked).")
say("- Few ratings per user: a recommender must also use recipe content (tags, ingredients), not only user history.")
say("- Nutrition is per serving and in %DV: we convert it and must remove impossible values before the safety rules use it.")
say("- German and Indian recipes are a small share: fairness across cuisines must be tested.")

# ---------------------------------------------------------------- save
OUT.mkdir(parents=True, exist_ok=True)
keep = ["id", "name", "minutes", "n_steps", "n_ingredients", "tags", "ingredients", "has_nuts", "description"] + NUTRITION_COLS + ["sodium_mg", "salt_g", "protein_g"]
rec[keep].to_parquet(OUT / "recipes.parquet", index=False)
real[["user_id", "recipe_id", "date", "rating"]].to_parquet(OUT / "ratings.parquet", index=False)
say()
say(f"Saved: data/processed/recipes.parquet ({len(rec):,} rows), data/processed/ratings.parquet ({len(real):,} rows)")

REPORT.write_text("\n".join(lines) + "\n")
print(f"\nReport written to {REPORT.relative_to(ROOT)}")
