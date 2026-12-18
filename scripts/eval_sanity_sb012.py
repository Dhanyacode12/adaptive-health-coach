"""SB-012: sanity numbers for docs/evaluation/evaluation-protocol.md (section 10).

Read-only: applies scope, "liked" rule, per-user temporal split, test-user filter and the
provisional PCOS preview rules to data/processed/*.parquet and prints the counts.
Trains nothing, writes nothing.

    uv run python scripts/eval_sanity_sb012.py [data/processed]
"""
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "data" / "processed"
TOP4 = ["north-american", "european", "asian", "italian"]
# Scope rule: every `indian` recipe counts as `asian` (only ~84% carry the tag). `german` is already 100% `european`.
CUISINE_ALIASES = {"indian": "asian"}
EXTRA_SLICES = ["german", "indian"]  # reporting only (G2: German and Indian tested explicitly)
MEAT_WORDS = ["chicken", "beef", "lamb", "pork", "fish", "shrimp", "prawn", "mutton", "bacon", "ham", "turkey"]

recipes = pd.read_parquet(DATA / "recipes.parquet")
ratings = pd.read_parquet(DATA / "ratings.parquet")
ratings["date"] = pd.to_datetime(ratings["date"], format="%Y-%m-%d")
ratings = ratings[ratings["rating"] > 0]

# Recipes: EDA clean + scope + provisional PCOS preview rules
clean = recipes[(recipes["calories"] > 0) & (recipes["calories"] <= 3000)].copy()
tags = clean["tags"].apply(lambda t: set(t) | {CUISINE_ALIASES[x] for x in t if x in CUISINE_ALIASES})
clean["in_scope"] = tags.apply(lambda t: any(c in t for c in TOP4))
clean["sugar_g"] = clean["sugar_pdv"] * 50 / 100
clean["preview"] = (clean["protein_g"] >= 15) & (clean["sugar_g"] <= 10) & (clean["salt_g"] <= 2)
pat = re.compile(r"\b(" + "|".join(MEAT_WORDS) + r")s?\b")
clean["meat_free"] = ~clean["ingredients"].apply(lambda items: any(pat.search(i) for i in items))
for c in TOP4 + EXTRA_SLICES:
    clean[c] = tags.apply(lambda t, c=c: c in t)

scope = clean[clean["in_scope"]]
pool_ids = set(scope.loc[scope["preview"], "id"])

out = {}
out["recipes (all)"] = len(recipes)
out["recipes after EDA clean"] = len(clean)
out["recipes in scope"] = len(scope)
for c in EXTRA_SLICES:
    out[f"  {c}: in scope / in pool"] = f"{scope[c].sum():,} / {(scope[c] & scope['preview']).sum():,}"
out["candidate pool (scope + preview rules)"] = len(pool_ids)

# Ratings in scope
r = ratings[ratings["recipe_id"].isin(set(scope["id"]))].copy()
r["liked"] = r["rating"] == 5
out["star ratings (rating > 0)"] = len(ratings)
out["star ratings in scope"] = len(r)
out["  of which liked (5 stars)"] = int(r["liked"].sum())
out["users with in-scope ratings"] = r["user_id"].nunique()

# Per-user temporal split
r = r.sort_values(["user_id", "date", "recipe_id"])
n = r.groupby("user_id")["recipe_id"].transform("size")
pos = r.groupby("user_id").cumcount()  # 0 = oldest
n_test = np.ceil(0.2 * n).astype(int)
n_rest = n - n_test
n_val = np.ceil(0.2 * n_rest).astype(int)
eligible = n >= 5
r["part"] = "train"
r.loc[eligible & (pos >= n - n_test), "part"] = "test"
r.loc[eligible & (pos >= n_rest - n_val) & (pos < n_rest), "part"] = "validation"
out["users with >= 5 in-scope ratings"] = r.loc[eligible, "user_id"].nunique()
out["ratings: train / validation / test"] = " / ".join(f"{(r['part'] == p).sum():,}" for p in ["train", "validation", "test"])

test = r[r["part"] == "test"]
liked_test = test[test["liked"]]
users_liked_any = liked_test["user_id"].nunique()
liked_test_pool = liked_test[liked_test["recipe_id"].isin(pool_ids)]
test_users = liked_test_pool["user_id"].unique()
out["users with >= 1 liked test recipe (any in-scope recipe)"] = users_liked_any
out["TEST USERS (>= 1 liked test recipe in pool)"] = len(test_users)
out["liked test ratings in pool"] = len(liked_test_pool)
per_user = liked_test_pool.groupby("user_id").size()
out["liked test recipes per test user: median / mean / max"] = f"{per_user.median():.0f} / {per_user.mean():.2f} / {per_user.max()}"
out["test users with exactly 1 liked test recipe"] = f"{(per_user == 1).mean():.0%}"

# Cold-start subset: >= 5 liked recipes in train + validation (the history a model may use for the final score)
hist = r[r["user_id"].isin(test_users) & r["part"].isin(["train", "validation"]) & r["liked"]]
hist = hist.merge(clean[["id", "meat_free"] + TOP4], left_on="recipe_id", right_on="id")
liked_n = hist.groupby("user_id").size()
cs_users = liked_n[liked_n >= 5].index
h = hist[hist["user_id"].isin(cs_users)]
g = h.groupby("user_id")
veg = g["meat_free"].mean() >= 0.8
cuisine_share = g[TOP4].mean()
cuisine_pref = cuisine_share >= 0.3
out["COLD-START USERS (>= 5 liked in train+val)"] = len(cs_users)
out["  vegetarian (>= 80% meat-free)"] = f"{veg.sum():,} ({veg.mean():.1%})"
out["  no cuisine >= 30%"] = int((~cuisine_pref.any(axis=1)).sum())
out["  number of preferred cuisines: 1 / 2 / 3 / 4"] = " / ".join(
    f"{(cuisine_pref.sum(axis=1) == k).sum():,}" for k in [1, 2, 3, 4])
for c in TOP4:
    out[f"  prefers {c}"] = int(cuisine_pref[c].sum())

# Slices: liked test ratings in pool by cuisine of the recipe
lt = liked_test_pool.merge(clean[["id"] + TOP4 + EXTRA_SLICES], left_on="recipe_id", right_on="id")
for c in TOP4 + EXTRA_SLICES:
    out[f"slice {c}: liked test ratings / test users"] = f"{lt[c].sum():,} / {lt.loc[lt[c], 'user_id'].nunique():,}"

# Data date range of the test part
out["test dates: min / median / max"] = f"{test['date'].min().date()} / {test['date'].median().date()} / {test['date'].max().date()}"

w = max(len(k) for k in out)
for k, v in out.items():
    print(f"{k:<{w}}  {v:,}" if isinstance(v, (int, np.integer)) else f"{k:<{w}}  {v}")
