# Data card: clean Food.com recipes and ratings (SB-013)

The tables the meal recommender (SB-018, SB-019) and the evaluation ([protocol](../evaluation/evaluation-protocol.md)) use. Built by [`src/data/prep_foodcom.py`](../../src/data/prep_foodcom.py) from the raw Food.com files. Numbers below are from the run on 23 Dec 2026.

## Source and licence
- **Food.com Recipes and User Interactions** (Majumder et al. 2019, EMNLP), downloaded from [Kaggle](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions) into `data/raw/foodcom/`. Files used: `RAW_recipes.csv`, `RAW_interactions.csv`.
- **No open licence** ("Data files © Original Authors"). Rule from [data/README.md](../../data/README.md): non-commercial student research only; cite the paper; commit scripts only, never raw or derived data; never republish recipe texts or reviews.
- The clean tables are therefore **not on GitHub**. Everyone rebuilds them:

```bash
uv run python src/data/prep_foodcom.py          # writes data/processed/clean/
uv run python scripts/eval_sanity_sb012.py data/processed/clean   # evaluation sanity numbers
```

The script always starts again from `data/raw/`, so it can be re-run at any time and gives the same result.

## Output
Both files are in `data/processed/clean/`. The older `data/processed/recipes.parquet` and `ratings.parquet` (from [`check_foodcom.py`](../../src/data/check_foodcom.py)) stay as they are: the [EDA notebook](../../notebooks/01_eda_foodcom.ipynb) describes the raw data, including the bad values removed here.

### `recipes.parquet`: 225,483 recipes, one row each

| Column | Meaning |
|---|---|
| `id` | Food.com recipe id (unique) |
| `name`, `description` | Recipe name and the author's short text (1 name and 4,180 descriptions missing). **Never republish.** |
| `minutes` | Total time, 1 to 1,440 min (median 40) |
| `n_steps`, `n_ingredients` | Number of steps and ingredients |
| `tags` | List of Food.com tags, plus `asian` for every `indian` recipe (see rule T1) |
| `ingredients` | List of ingredient names, no amounts |
| `in_scope` | True if the recipe has one of the top-4 cuisine tags (rule T2): 81,068 recipes |
| `has_nuts` | True if an ingredient contains a nut word (simple word list, **not** an allergen check; that is [`src/safety/allergens.py`](../../src/safety/allergens.py)) |
| `calories` | kcal per serving |
| `fat_pdv`, `sugar_pdv`, `sodium_pdv`, `protein_pdv`, `satfat_pdv`, `carbs_pdv` | % of the US daily value per serving, as Food.com gives them |
| `sodium_mg`, `salt_g`, `protein_g`, `sugar_g` | Converted for the safety rules. Assumed daily values: sodium 2,400 mg, protein 50 g, sugar 50 g. Salt = sodium × 2.5 |

### `ratings.parquet`: 1,048,644 star ratings from 192,658 users

| Column | Meaning |
|---|---|
| `user_id`, `recipe_id` | Who rated which recipe. One row per (user, recipe) pair |
| `date` | Day of the rating as text `YYYY-MM-DD`, 2000-01-25 to 2018-12-20 |
| `rating` | 1 to 5 stars. 76% are 5 stars, 18% are 4 stars. The evaluation counts only 5 stars as "liked" |

## Cleaning rules
Applied in this order. Each rule only sees what the rules above left.

| # | Rule | Why | Removed | Left |
|---|---|---|---:|---:|
| | **Recipes**, raw | | | 231,637 |
| R1 | Duplicate recipe ids | Each recipe once | 0 | 231,637 |
| R2 | Calories ≤ 0 or > 3,000 kcal per serving | Impossible values; EDA rule from the [data check](data-check-foodcom.md) | 3,204 | 228,433 |
| R3 | Cooking time 0 min or > 1 day (1,440 min) | Data errors (the maximum was 2,147,483,647 min), and no use for our users | 2,950 | 225,483 |
| R4 | Any negative nutrient value | Impossible | 0 | 225,483 |
| | **Ratings**, raw | | | 1,132,367 |
| A1 | 0 stars | 0 means "review without a star rating", not a bad rating | 60,847 | 1,071,520 |
| A2 | Ratings on recipes removed by R1–R4 | Every rating must point to a clean recipe | 22,876 | 1,048,644 |
| A3 | Repeated (user, recipe) pair: keep the newest | Her latest opinion counts | 0 | 1,048,644 |

R1, R4 and A3 remove nothing today. They stay in the script as checks, in case the source files change.

**Tags**

| # | Rule | Effect |
|---|---|---|
| T1 | Every `indian` recipe also gets `asian` (same rule as the [evaluation protocol](../evaluation/evaluation-protocol.md), section 2) | `asian` added to 419 recipes. Without it they would fall out of scope, which hurts the Anna persona |
| T2 | `in_scope` = has `north-american`, `european`, `asian` or `italian` (team decision, SB-004) | 81,068 of 225,483 recipes (36%) |

## Cuisine and diet coverage (clean recipes)

| Tag | Recipes | Share |
|---|---:|---:|
| `north-american` | 47,172 | 20.9% |
| `european` | 24,175 | 10.7% |
| `asian` (incl. all Indian) | 13,656 | 6.1% |
| `italian` | 7,271 | 3.2% |
| `indian` | 2,650 | 1.2% |
| `german` | 1,287 | 0.6% |
| `vegetarian` | 34,999 | 15.5% |
| `vegan` | 9,841 | 4.4% |
| `gluten-free` | 5,615 | 2.5% |

## Known gaps
- **No fibre.** Food.com gives no fibre value, but fibre matters for PCOS meals. Fibre comes from a nutrient database (BLS 4.0 or USDA) in SB-020.
- **Allergy tags are almost empty.** `nut-free` is on 211 recipes (0.1%), `dairy-free` on 192 (0.1%), `egg-free` 2.2%, `gluten-free` 2.5%. A missing tag does **not** mean "free of". Allergens must come from the ingredients ([`src/safety/allergens.py`](../../src/safety/allergens.py), SB-011).
- **No `halal` tag** (0 recipes). `kosher` exists (1.9%) but is not the same. A halal filter would need an ingredient rule (pork, alcohol, gelatine …).
- **German and Indian recipes are rare:** 0.6% and 1.2%. The evaluation reports them as separate slices (protocol, section 8), but the test groups are small (90 and 127 test users).
- **Nutrients are estimates per serving,** calculated by Food.com from US daily values around 2019. Serving sizes are set by the recipe author.
- **Ratings are very positive** (76% five stars) and old (median test date 2010). They show what Food.com users liked, not what women with PCOS like.
- **No user data about health.** The ratings contain no diagnosis, age or sex. PCOS fit comes from rules (SB-017), never from these ratings.

## Not done here
- Fibre and other nutrient mapping: SB-020
- PCOS rule filter (the "preview rules" in the evaluation sanity script are a placeholder): SB-017
