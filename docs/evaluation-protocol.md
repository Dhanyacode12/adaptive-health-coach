# Evaluation protocol: meal recommender (SB-012)

**Status:** draft, fixed before training · **Owner:** Dhanya · **Issue:** [#13](https://github.com/Dhanyacode12/adaptive-health-coach/issues/13)

## 1. Why this document
We decide **how** the recommender is graded **before** any model is trained, so that we cannot (even by accident) pick the metric that makes our model look best.
- v1 (popularity baseline, SB-019) and v2 (improved model, SB-024) are scored with **exactly** this protocol, on the **same** test cases (harness: SB-018).
- A change to this protocol needs a team decision, logged in the decision log in [timeline.md](timeline.md). Results computed under an older version are re-run.

## 2. Data
- **Ratings:** cleaned ratings table from SB-013, rating > 0 only. 0 stars means "review without stars" and is dropped.
- **Scope:** only ratings on recipes tagged `north-american`, `european`, `asian` or `italian` (team decision, SB-004).
- **Liked = 5 stars.** 1–4 stars = not liked. Reason: 72% of ratings are 5 stars, and ~89% are 4 or 5, so "4 or more" would call almost everything liked ([EDA](../notebooks/01_eda_foodcom.ipynb)).

## 3. Split: per-user temporal hold-out
For every user, sort their ratings by date (ties: by `recipe_id`).

```
one user's ratings, oldest ──────────────────────────────► newest
[ train ......................... | validation | test (newest 20%) ]
                                    newest 20%
                                    of the rest
```

- **Test:** the newest 20% of each user's ratings (rounded up, at least 1).
- **Validation:** the newest 20% of what is left (rounded up). Used **only** to tune v2. Never use the test part for tuning, feature choice or model choice.
- **Train:** everything else. Users with fewer than 5 ratings keep **all** their ratings in train: they still help the models learn, but are not tested.
- **Test users:** users with **≥ 5 ratings** in scope **and ≥ 1 liked recipe in their test part that is in the candidate pool** (section 4). Recall cannot be computed for anyone else.
- For the final score, v2 may be retrained on train + validation with the tuned settings. v1 uses train + validation as well.

## 4. Candidate pool
What a model is allowed to recommend, the same for v1 and v2:
1. Recipe is in scope (top-4 cuisines) and in the cleaned recipes table (SB-013: impossible calories and cooking times removed).
2. Recipe passes the **PCOS rule filter** (SB-017). Until SB-017 is merged, we use the "PCOS preview" rules from the EDA, and every result is labelled **provisional**.
3. Recipes the user already rated in train or validation are **removed from her list**, so a model cannot score by repeating old favourites.

Each model returns a ranked **top 10** per test user from this pool.

## 5. Metrics
For one test user: *L* = her liked test recipes (in the pool), *top10* = the model's list.

| Metric | Formula (per user, then averaged over test users) | In plain words |
|---|---|---|
| **Recall@10** (headline) | \|L ∩ top10\| / min(10, \|L\|) | Of the recipes she really liked, how many made our top 10? |
| **NDCG@10** | DCG@10 / ideal DCG@10, with DCG@10 = Σ rel(i) / log₂(i + 1) over positions i = 1…10, rel = 1 if liked | Same as recall, but a hit at position 1 counts more than a hit at position 10. |
| **Catalogue coverage** | distinct recipes in all top-10 lists / size of the pool | Does the model use the whole menu, or always show the same popular dishes? |

Recall@10 and NDCG@10 are averaged over test users (every user counts once, however much she rated).

## 6. Win rule (goal G2)
**v2 beats v1** if both of these hold:
1. v2 has a higher mean Recall@10 than v1, **and**
2. the 95% confidence interval of the difference (v2 − v1) is **above 0**: paired bootstrap over test users, 1,000 resamples, random seed 42.

NDCG@10 and coverage are always reported next to it. If they disagree with Recall@10, we say so in the results.

## 7. Cold-start evaluation
Every real app user starts with **no ratings**, so we test this separately.

**(a) Quantitative: held-out users with history hidden**
- Test users from section 3 who have **≥ 5 liked recipes in train** (fewer is too little to infer a preference). Same test part, but the model **does not see her ratings**.
- It gets only **stated preferences** derived from her liked train recipes, like the onboarding answers in the app:
  - **cuisine** = every in-scope cuisine tag on **≥ 30%** of her liked train recipes (can be more than one; if none reaches 30%, no cuisine preference);
  - **vegetarian** = yes if **≥ 80%** of her liked train recipes are **meat-free by ingredients** (not by the `vegetarian` tag, which authors set unchecked). The meat/fish word list lives in code (SB-018) and is shared with the rule layer.
- **No allergies are inferred.** Allergies come from the user at onboarding and are tested through the rule layer (SB-017) and the personas (SB-021).
- Scored with Recall@10, NDCG@10 and coverage, using the same win rule.

**(b) Qualitative: persona review**
- Top-10 lists for **Lena** (European, no tree nuts) and **Anna** (Asian + vegetarian), from v1 and v2.
- Two team members check each list: in scope · passes the rules · matches her preferences · enough variety (not 10 versions of one dish) · realistic for a weekday.

## 8. Slices (reporting only)
Recall@10 is also reported **per cuisine** (`north-american`, `european`, `asian`, `italian`, by the cuisine of the liked test recipe). This supports G2 ("results hold across cuisines"). The win rule stays on the overall number; per-cuisine gaps are reported, not hidden. Further fairness slices (age bands, body-size bands) are done in SB-029.

## 9. Known limits
- **Positive ratings:** most ratings are 5 stars, so "not liked" mostly means 4 stars, not "disliked".
- **Unrated ≠ disliked:** a recipe she never rated counts as a miss even if she might like it. Absolute numbers are therefore low; only the **comparison** between v1 and v2 matters.
- **Popularity bias:** active users and popular recipes dominate the data, so a popularity baseline is hard to beat.
- **Food.com users are not PCOS users.** The protocol measures "recommends recipes people like", not "helps with PCOS". Safety is measured separately (G1, SB-029).
- **The rule filter shrinks the pool** (~13% of in-scope recipes pass the preview rules), so many test users may drop out. Section 10 shows how many remain.

## 10. Sanity numbers (from the real data)
Computed with [`scripts/eval_sanity_sb012.py`](../scripts/eval_sanity_sb012.py) (read-only). **Provisional:** uses the EDA clean (calories only) and the PCOS preview rules; re-run after SB-013 and SB-017.

| Step | What remains |
|---|---|
| Recipes in scope (top 4, EDA clean) | 81,896 |
| **Candidate pool** (+ PCOS preview rules) | **11,013** recipes |
| Star ratings in scope | 422,471 (322,665 liked) |
| Users with ≥ 5 in-scope ratings | 10,933 |
| Split: train / validation / test | 306,044 / 51,527 / 64,900 ratings |
| Users with ≥ 1 liked test recipe | 10,176 |
| **Test users** (liked test recipe in the pool) | **3,404** (6,702 liked test ratings) |
| **Cold-start users** (≥ 5 liked in train + validation) | **2,717** |

- **Recall@10 ≈ hit rate:** 69% of test users have exactly 1 liked test recipe (median 1, mean 2.0). Recall@10 then mostly asks "did her one liked recipe make the top 10?". Absolute values will be low; only the v1-vs-v2 difference matters.
- **Slices (test users):** north-american 2,507 · european 1,364 · italian 685 · asian 555. All are large enough to report.
- **Cold-start preferences:** 2,626 of 2,717 users prefer `north-american`, 1,080 `european`, 269 `asian`, 101 `italian` (always together with `european`). 9.5% count as vegetarian. The EDA meat word list is short (no sausage, salmon, tuna …), so this share is probably a little too high; SB-018 uses a longer list.
- **Test dates** run from 2001 to 2018 (median 2010): with a per-user split, "newest" means newest *for her*, not newest in the dataset.
