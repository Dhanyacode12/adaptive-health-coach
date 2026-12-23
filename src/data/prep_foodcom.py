"""SB-013: clean Food.com recipe and rating tables for the recommender.

Reads the raw Food.com CSVs, applies the cleaning rules below one at a time, prints how many
rows each rule removes, and writes the clean tables to data/processed/clean/.
Safe to re-run: it always starts again from data/raw/ and overwrites its own output.
The rules and their counts are documented in docs/data/data-card.md.

Run:   uv run python src/data/prep_foodcom.py
Then:  uv run python scripts/eval_sanity_sb012.py data/processed/clean

data/processed/recipes.parquet and ratings.parquet (from check_foodcom.py) are left as they are:
the EDA notebook describes the raw data, including the bad values removed here.
"""

import ast
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "foodcom"
OUT = ROOT / "data" / "processed" / "clean"

# Food.com gives nutrition per serving as: calories, then % of daily value (%DV).
NUTRITION_COLS = ["calories", "fat_pdv", "sugar_pdv", "sodium_pdv", "protein_pdv", "satfat_pdv", "carbs_pdv"]
# Assumption: US daily values used on Food.com around 2019 (same as check_foodcom.py).
SODIUM_DV_MG = 2400
PROTEIN_DV_G = 50
SUGAR_DV_G = 50

MAX_KCAL = 3000  # per serving; EDA rule (data-check-foodcom.md)
MAX_MINUTES = 24 * 60  # more than a day is a data error, not a recipe for our users

# Same rules as the evaluation protocol (SB-012), see scripts/eval_sanity_sb012.py
TOP4 = ["north-american", "european", "asian", "italian"]
CUISINE_ALIASES = {"indian": "asian"}  # only ~84% of `indian` recipes carry `asian`

NUT_WORDS = ["almond", "walnut", "pecan", "cashew", "hazelnut", "pistachio", "macadamia", "peanut", "nut "]


def step(df, keep, label, log):
    """Keep rows where `keep` is True, and log how many were removed."""
    removed = int((~keep).sum())
    log.append((label, removed, int(keep.sum())))
    print(f"  - {label}: removed {removed:,}, {int(keep.sum()):,} left")
    return df[keep].copy()


def clean_recipes(log):
    rec = pd.read_csv(RAW / "RAW_recipes.csv")
    print(f"Recipes: {len(rec):,} rows in RAW_recipes.csv")
    log.append(("recipes: raw", 0, len(rec)))

    rec["tags"] = rec["tags"].apply(ast.literal_eval)
    rec["ingredients"] = rec["ingredients"].apply(ast.literal_eval)
    nut = pd.DataFrame(rec["nutrition"].apply(ast.literal_eval).tolist(), columns=NUTRITION_COLS, index=rec.index)
    rec = pd.concat([rec.drop(columns=["nutrition"]), nut], axis=1)

    rec = step(rec, ~rec["id"].duplicated(), "duplicate recipe ids", log)
    rec = step(rec, (rec["calories"] > 0) & (rec["calories"] <= MAX_KCAL),
               f"calories <= 0 or > {MAX_KCAL:,} kcal per serving", log)
    rec = step(rec, (rec["minutes"] > 0) & (rec["minutes"] <= MAX_MINUTES),
               f"cooking time 0 min or > {MAX_MINUTES:,} min (1 day)", log)
    rec = step(rec, (rec[NUTRITION_COLS[1:]] >= 0).all(axis=1), "negative nutrient values", log)

    # Units the safety rules need
    rec["sodium_mg"] = rec["sodium_pdv"] * SODIUM_DV_MG / 100
    rec["salt_g"] = rec["sodium_mg"] * 2.5 / 1000
    rec["protein_g"] = rec["protein_pdv"] * PROTEIN_DV_G / 100
    rec["sugar_g"] = rec["sugar_pdv"] * SUGAR_DV_G / 100
    rec["has_nuts"] = rec["ingredients"].apply(lambda ing: any(w in " ".join(ing) + " " for w in NUT_WORDS))

    # Tags: add the alias tag (indian -> asian), then mark the evaluation scope
    def with_aliases(tags):
        extra = [CUISINE_ALIASES[t] for t in tags if t in CUISINE_ALIASES and CUISINE_ALIASES[t] not in tags]
        return list(tags) + extra

    added = int(rec["tags"].apply(lambda t: len(with_aliases(t)) - len(t)).sum())
    rec["tags"] = rec["tags"].apply(with_aliases)
    rec["in_scope"] = rec["tags"].apply(lambda t: any(c in t for c in TOP4))
    print(f"  - tag `asian` added to {added:,} `indian` recipes that lacked it")
    print(f"  - in scope (top-4 cuisines): {rec['in_scope'].sum():,} of {len(rec):,}")

    keep = ["id", "name", "minutes", "n_steps", "n_ingredients", "tags", "ingredients", "has_nuts",
            "in_scope", "description"] + NUTRITION_COLS + ["sodium_mg", "salt_g", "protein_g", "sugar_g"]
    return rec[keep].reset_index(drop=True), added


def clean_ratings(recipe_ids, log):
    it = pd.read_csv(RAW / "RAW_interactions.csv", usecols=["user_id", "recipe_id", "date", "rating"])
    print(f"Ratings: {len(it):,} rows in RAW_interactions.csv")
    log.append(("ratings: raw", 0, len(it)))

    it = step(it, it["rating"] > 0, "0 stars (review without a star rating)", log)
    it = step(it, it["recipe_id"].isin(recipe_ids), "ratings on recipes removed above", log)
    # Rule for repeated (user, recipe) pairs: keep the newest rating, it is the user's latest opinion.
    it = it.sort_values(["user_id", "recipe_id", "date"])
    it = step(it, ~it.duplicated(["user_id", "recipe_id"], keep="last"),
              "repeated (user, recipe) pairs, newest kept", log)
    return it.sort_values(["user_id", "date", "recipe_id"]).reset_index(drop=True)


def main():
    log = []
    recipes, added = clean_recipes(log)
    ratings = clean_ratings(set(recipes["id"]), log)

    OUT.mkdir(parents=True, exist_ok=True)
    recipes.to_parquet(OUT / "recipes.parquet", index=False)
    ratings.to_parquet(OUT / "ratings.parquet", index=False)
    print(f"\nSaved {OUT.relative_to(ROOT)}/recipes.parquet ({len(recipes):,} rows, "
          f"{recipes['in_scope'].sum():,} in scope) and ratings.parquet ({len(ratings):,} rows, "
          f"{ratings['user_id'].nunique():,} users)")
    return log


if __name__ == "__main__":
    main()
