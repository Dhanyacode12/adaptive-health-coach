# Allergen audit (safety-rules.md §4.4)

**Question:** can we find allergens in Food.com recipes reliably enough for rule R-FOOD-02 (block recipes with her allergen)? Food.com has no allergen field, so the detector reads the ingredient names ([src/safety/allergens.py](../../src/safety/allergens.py)).

## How to rebuild
```bash
uv run python -m src.data.allergen_sample   # 100 random recipes, seed 20261217 → data/processed/ (local only)
uv run python -m src.data.allergen_audit    # compares the labels below with the detector
```
Needs `data/raw/foodcom/RAW_recipes.csv` (Kaggle or the team Drive). Recipe texts stay out of git (licence); this folder only holds our own labels.

## Files
- `allergen-labels.csv`: reference labels for the 100 recipes, one column per EU allergen (1 = contains it), plus `unclear` = brand-dependent products. **Drafted by Claude** by reading each ingredient list, **before** the detector was written. `checked_by` and `correction` are filled in by the team member who checks them.

## Round 1 results (17 Dec 2026)

| | Missed allergens | False alarms (over-blocking) |
|---|---|---|
| Detector v1 (obvious words) | **32**, incl. **2 tree-nut cases** (unspecified "nuts": Lena's allergy) | 6 ("peanut butter" and "coconut milk" read as milk) |
| Detector v2 (hidden allergens + exclusions) | **0** | 10 (raisins → sulphites, chocolate chips → soy, tortilla chips → gluten): safe direction |
| Detector v3 (after researching every unclear product) | **0** | **0** |

**What v1 missed and v2 fixed:** gluten in breadcrumbs, toast, cake mix, pie shell, angel food cake, panko, rolls, linguine · fish in Worcestershire sauce · egg and mustard in Miracle Whip and Thousand Island dressing · soy in teriyaki and chocolate chips · milk in alfredo sauce and smen · tree nuts written only as "nuts" · sulphites in balsamic vinegar and sherry.

**Unclear products:** 69 of 100 recipes contain at least one ingredient whose allergens depend on the brand (broth, sauce, seasoning, cake mix, chocolate chips, margarine…). The detector's `unclear()` lists them; rule R-FOOD-03 blocks such recipes for anyone with an allergy.

### Human check, part 1 (Irem, 17 Dec, with research)
10 of 100 rows checked; every open question was researched. Changes:
- **Pine nuts → tree nuts** (recipe 15586): not on the EU list, but on the FDA list and proposed for the EU. Blocked for a tree-nut allergy to be safe.
- **Crispix and Rice Krispies → gluten** (81721, 272740): barley malt; sources conflict, so we block.
- Confirmed: Oreo = wheat + soy, no milk ingredient (Oreo UK warns of milk cross-contact) · hot fudge = milk, no egg found · alfredo = milk · Miracle Whip = egg + mustard flour (not wheat) · coconut is **not** a tree nut (EU, and FDA since 2025) · beef broth and relish vary by brand → stay "unclear" (blocked for allergies).

The detector was updated (pine nuts, Crispix, Rice Krispies) and still has 0 misses.

### Human check, part 2: every unclear product researched (17 Dec)
All 100 rows checked: 10 by Irem, the rest researched or re-read by Claude. Main findings:
- **Chocolate chips** (semi-sweet): milk fat + soy lecithin → milk + soy. **Soy lecithin** is a soy-based emulsifier; it must be labelled as soy in the EU.
- **Cooking spray:** usually soy lecithin → soy.
- **Worcestershire sauce:** fish (anchovies); the UK/EU version also has barley malt vinegar → gluten (the US version is gluten-free).
- **Broth, stock, bouillon:** celery is common → celery; wheat only in some cubes → unclear for gluten.
- **Condensed tomato soup:** wheat + milk (some also celery) · **cream of mushroom soup:** wheat, milk, soy.
- **Sulphites** (a preservative that can cause allergy-like reactions; one of the 14 EU allergens): raisins and other dried fruit, sun-dried tomatoes, wine, sherry, balsamic, Dijon mustard, instant mashed potatoes, sriracha.
- **Fresh pasta** usually has egg; **dried pasta** (macaroni, angel hair, bow ties) is durum wheat + water, no egg.
- **Tortilla chips** and corn tortillas are corn → no gluten (flour tortillas: gluten).
- **Vanilla frosting:** milk and soy are common.
- **Ice cream:** egg only in custard / French style → unclear for egg.
- **Almond extract:** sellers call it allergen-free (bitter almond or apricot-kernel oil), but allergy guidance says avoid → tree nuts.
- **No EU allergens:** root beer, Kahlua, cranberry juice cocktail, fruit cocktail, ketchup, salsa, marinara, cornflour (corn starch). Refined soybean oil (shortening) is exempt.

**Design change:** "unclear" is now **allergen-specific**. Each brand-dependent product lists the allergens it *might* contain, and a recipe is blocked only for someone with that allergy (`blocked_for()`). Example: strawberry ice cream is unclear for egg → blocked for an egg allergy, not for Lena's nut allergy.

**Detector v3:** 0 missed, 0 false alarms on this sample.

## Round 2: 100 fresh recipes (17 Dec 2026)

Seed 20261218, no recipe from round 1. Labels written **blind**, before the detector ran (`allergen-labels-r2.csv`).

| | Missed | False alarms |
|---|---|---|
| **Detector v3 on unseen recipes (the honest number)** | **24 of 285 allergen labels**, **0 tree nuts** | 1 ("vegan chocolate chips" read as milk) |
| Detector v4 (round-2 product names added) | 0 | 0 (round 1 still 0 / 0) |

**What v3 missed:** mostly gluten in products it didn't know (shortbread, baguette, croutons, tortellini, pizza crust, Bisquick, ice cream cones, vermicelli, fettuccine) · sulphites in maraschino cherries, candied peel, dried pears and apricots, zinfandel · soy in condensed soups and milk chocolate · milk in gorgonzola · egg in tortellini.

**Human check of round 2 (17 Dec):** all 100 rows checked (12 by Irem, the rest researched or re-read by Claude). Findings: chili **powder** has no celery (Irem was right), but chili **seasoning mix** has wheat flour · sausages, hot dogs, chorizo: wheat (rusk) and milk in many → unclear · Hellmann's Real mayonnaise has no mustard, light and other versions do → unclear for mustard · margarine: most are vegan, some contain whey → unclear for milk · maraschino cherries: sulphur dioxide brine → sulphites · dried fettuccine is often egg pasta · Thai green curry paste: traditional pastes contain shrimp paste → crustaceans · walnut oil: NHS and FARE advise avoiding nut oils → tree nuts · onion soup mix: soy + barley · Cheez Whiz: milk + mustard · Craisins: no sulphites listed. Detector updated; both rounds 0 / 0.

**What this tells us:** about **1 in 12 allergen labels** was missed on unseen recipes, mainly because a word list only knows the product names it has seen. Tree nuts (Lena) were found every time, but we can't promise that for every new product name.

**Recommendation for SB-017 (safer design):** turn the check around for people with an allergy. Instead of only looking for known allergen words, a recipe passes **only if every ingredient is recognised**: either a known allergen word or a known allergen-free food (vegetables, fruit, meat, spices…). **Any unknown ingredient → treated as unclear for her allergens → blocked.** Unknown product names then cause over-blocking (safe) instead of misses (unsafe).

## Limits (be honest in the report)
- **Not independent yet:** the same AI drafted the labels and the word list. A team member must check every label row.
- **Tuned on the same sample:** v4 is now tuned on both rounds, so its 0 / 0 is optimistic. The honest estimate is the round-2 first pass (24 missed). A round 3 would measure v4 the same way.
- Ingredient names, not products: "chocolate chips" may or may not contain milk or soy; we treat them as unclear.
- Pine nuts and coconut are not on the EU tree-nut list; they are marked unclear, not tree nuts.

## Next steps
- [x] All 100 rows checked (10 by Irem, 90 researched or re-read by Claude) · [ ] a team member signs off the final labels in `data/processed/allergen_review.csv` (ingredients next to Claude's labels) and writes corrections into `allergen-labels.csv`
- [ ] Re-run the audit with the corrected labels
- [x] Round 2: a fresh sample, labelled blind: 0 missed tree nuts; 24 other misses fixed in v4
- [x] Round-2 labels checked (12 rows by Irem, 88 researched or re-read by Claude)
- [ ] SB-017: "every ingredient recognised" check (allowlist) for people with an allergy
- [ ] Record the final numbers in the Food.com data card (BL-04)
