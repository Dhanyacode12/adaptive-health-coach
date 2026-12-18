# Decisions on pre-MVP v1 feedback

Filled in **before** pre-MVP v2 is built: one row per comment from the `review-*.json` and `artifact-comments.json` files in this folder. Every comment needs a decision. The new version is only done when no row is left empty ([working agreement](../../../docs/project-management/working-agreement.md#prototype-review-loop)).

Decision = **done** (built as asked) · **changed** (solved differently: say how) · **rejected** (say why) · **later** (moved to an issue: link it).

| # | Comment id | Screen | Element | Request | By | Decision | Note / issue |
|---|---|---|---|---|---|---|---|
| 1 | c-mxojxnil-xv8o | Scan food | Fibre "≈ 4 g" | Remove: in general, don't show fibre, carbs, protein or fat in grams | Tim | **changed** (Tim, 2026-12-15) | Done on **Scan food only**, by Tim's choice: grams replaced with plenty / some / a little (F18). Other screens keep their grams for now (Today's meals cards and day total, meal detail window, coach messages): review them again in v2. |
| 2 | c-mxojyfoq-f910 | Scan food | Row "Fibre · Carbs · Protein · Fat" | Remove this line | Tim | **changed** (Tim, 2026-12-15) | The four gram tiles are replaced with one row of levels: Vegetables a little · Fibre a little · Protein some · Carbs plenty · Fat plenty. |
| 3 | (not a comment) | Scan food | "Confirm portion size" | Spotted while checking: F18 says no portion estimates | Claude | **done** (Tim, 2026-12-15) | Portion step removed. The scan goes straight from the dish to the balance. The footnote and step 2 of "how it works" no longer mention portion size. |

Built in [pre-MVP v2](../../pcos-coach-prototype-v2.html).
