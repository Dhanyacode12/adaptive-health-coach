# MVP Feature List – [Name TBD] PCOS Coach

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/05-roadmap/mvp-feature-list.md).*

*Consolidates the [MVP brief](mvp-brief.md), [prioritised backlog](prioritized-backlog.md) and [roadmap](roadmap.md). Source of truth: [pivot brief](../00-pcos-pivot-brief.md). IDs → [evidence-ledger.md](../evidence-ledger.md). Items marked ⟲ are re-checked after the [research readout](../04-research/research-readout.md).*

## What "MVP" means here

| Version | What it is | Users |
|---|---|---|
| **Capstone MVP core (this list)** | The real value path works end to end: real Food.com data, real rule layer, real retrieval over the 2023 guideline, real recommender (baseline → improved), weekly loop tested with simulated users | Fictional profiles only: **Lena** and **Anna** (D16); 150 synthetic personas for evaluation |
| Pilot MVP (Next) | Same core plus accounts, consent, EU hosting, deletion, clinician and dietitian sign-off, monitoring | Real consenting women |

**The one job of the MVP:** a woman with PCOS gets a safe weekly meal and movement plan that fits her goals, cuisine and life, understands *why* each meal fits her, and sees the plan change when she logs symptoms or checks in.

**Priority key:** **Must** = no MVP without it · **Should** = planned, cut first if short · **Could** = only if the buffer is unused · **Won't** = explicitly out of this MVP.

---

## 1. User-facing features (journey order)

| # | Feature | What the user can do | Priority | Why (evidence / control) | Done when | Backlog |
|---|---|---|---|---|---|---|
| F1 | **Welcome and scope notice** | Read what the coach does and doesn't do: "lifestyle support alongside your doctor, not treatment; no fertility or contraception features" | **Must** | E9, D2, D12 | Notice shown before any input; wording matches the intended-purpose statement | BL-20 |
| F2 | **Safety gate** | Answer pregnancy / trying to conceive, age, medication and supplements (free text), and the eating screen | **Must** | E3, E22, D2 | Pregnancy/TTC → stop; under 18 → stop; medication/supplement text → notice; eating screen ≥2 yes → stop. No plan is generated past a stop | BL-07, BL-20 |
| F3 | **Profile incl. cycle** | Enter body data (height, weight, waist **optional**), age, fitness, injuries; goals (steadier energy, fewer cravings, weight optional); last period start or "irregular / don't know"; cuisine, diet (vegetarian/vegan/halal), allergies, budget, time | **Must** | A2 ⟲, D5, D12 | Required fields flagged; "irregular / don't know" accepted without a warning; no weight required | BL-20 |
| F4 | **Weekly plan from the recommender** | See 7 days × breakfast/lunch/dinner/snack + movement; open a meal for ingredients and steps | **Must** | D11, H1 ⟲ | Built from the recommender ranking after the rule filter; every item passes the rule layer; Lena and Anna get visibly different plans | BL-10, BL-11, BL-12 |
| F5 | **"Why this?" + "No source found"** | Tap a meal: plain-language reason linked to her profile + guideline source, or an honest "No source found" | **Must** | A3/H2 ⟲, D13, E16 | Every reason cites a retrieved passage (2023 guideline, WHO, DGE); below the retrieval threshold → "No source found", never an invented source (G3) | BL-15 |
| F6 | **Swap a meal** | Replace a meal with safe alternatives; blocked options shown greyed out **with the reason** (e.g. nut option blocked for Lena) | **Must** | D2 (user control), E16 | Every alternative re-checked by the rule layer; blocked reason visible as icon + text; plan still passes after the swap | BL-12 |
| F7 | **Chat coach (grounded, D13)** | Home screen. Ask questions or tap chips ("I have sugar cravings", "Swap my dinner", "Is there a best PCOS diet?") | **Must** | D13, E2, E16, A11 ⟲ | Answers only from the RAG corpus, each with a source; weak retrieval → "I don't have a reliable source for that"; pregnancy, supplement, fertility and off-topic medical questions → stop or referral; no "bad food" wording | BL-13, BL-14 |
| F8 | **Period tracker (D12)** | Log period start, flow and symptoms (cramps, cravings, fatigue…) | **Must** | D12, E19, A10 ⟲ | Cramps → today's workout becomes a gentle walk; cravings → more protein at breakfast; shown as "What changed and why". No period ≥90 days or very heavy flow + soaking → "see your doctor". **No fertile-day or ovulation predictions** | BL-17 |
| F9 | **Weekly check-in + adaptation agent** | Answer energy, cravings, meals followed, obstacles; get an adapted plan | **Must** | H3 ⟲, A7, D5 | The agent chooses only from rule-defined adjustments; "Changed" markers and "Nothing was made stricter" shown; re-checked by the rule layer; tested on simulated users over 4 weeks | BL-18, BL-19 |
| F10 | **Safety stops + error screen** | See a clear "please talk to your doctor" screen (pregnancy/TTC, medication/supplements, eating-disorder signs, under 18, red-flag cycle signs); on failure: Try again / Use a basic plan | **Must** | E3, E22, A12, D2 | 100% stop recall on the stop cases (G1); stop wording labelled "pending clinician review" (A12); failure never leaves an empty screen | BL-07, BL-20 |
| F11 | **Shopping list** | Get the week's ingredients, grouped, updated after swaps | **Should** | Convenience | Built from the final plan; allergens never appear | BL-26 |
| F12 | **Comparison mode (M2)** | Facilitator switches to a static plan: no Why, no adaptation, no chat | **Should** | D4, G4 research | Same persona shows M2 vs. M3 in one click; clearly labelled | BL-27 |
| F13 | **Daily symptom log** (A-5, extends F8) | Log energy, cravings, mood, sleep, bloating, cramps, headache, skin, other, separate from the period log | **Should** | D12, D28, E25; A10 ⟲ | Saved symptoms feed the same rule-defined adaptations as F8 (cramps → gentler movement, cravings → protein breakfast); red-flag rules still apply; adapts to symptoms, never predicted phases | BL-37 |
| F14 | **Activity log** (A-4) | Log movement type (walking, gym/strength, aerobics, yoga, pilates, swimming, dancing, cycling, other), minutes and how it felt (easy / OK / hard); see weekly minutes next to the WHO range | **Should** | E35, E51, D28, E3; A16 ⟲ | Any type counts; weekly minutes shown as information, not a score; "hard" → next day gentler, never stricter; no streaks, badges, rankings; ED-sign personas with heavy logs never get a "do more" message (G1) | BL-36 |
| F15 | **Weekly article library** (A-1) | Read 4 short articles in a Learn tab; this week's article as a card in the chat | **Could** *(brief §12 says Should; demoted because Must + Should already fill the 45 pd)* | E2, E17, E24, E35, E51; D13, D25; A14 ⟲ | Every claim cites a corpus passage or says "no source"; reviewed by the Safety lead before it is shown; no medication, supplement or fertility advice | BL-35 |
| F16 | **Manual step entry** (A-3) | Enter daily steps by hand; see a gentle weekly trend | **Could** | E50, D27 | No target line, no comparison with others; the coach works fully without steps | BL-38 |
| F17 | **In-app reminders + simulated notifications** (A-6) | Switch on reminders (check-in, logging, movement, new article, own appointment), set times and quiet hours; demo shows a simulated banner | **Could** | D26, E25, E53; A15 ⟲ | All off by default; max 2 per day; neutral text that never names PCOS, periods, weight or symptoms; no coach-created medication or dose reminders | BL-39 |
| F18 | **Dish scan (optional, advisory only)** | Photograph the dish she is about to eat; see the recognised dish and its main ingredients; **accept or correct** them (dish name, ingredients); get a friendly read on how balanced it is (protein, fibre, vegetables, carbs, fat as "plenty / some / a little") and one idea for next time, e.g. "Next time, try adding beans or a side salad for more fibre" | **Should** *(proposed, D30; team to confirm priority)* | D30, A6 ⟲, D5, E3, E16 | Runs only when she starts it, after the safety gate; she confirms or corrects before any feedback; **no grams, calories, portion estimates or scores; nothing saved (photo, dish or result), no history or tracking**; the vision model only names the dish and its ingredients, and composition comes from the nutrient mapping (B2); feedback passes the rule layer and the wording check (no "bad", "too much", "unhealthy"; tips say what to add, not what to avoid); claims cite the corpus or say "No source found"; not food or not recognised → "I couldn't recognise a dish, you can type it instead"; accuracy measured on a dish-photo test set (threshold set before the run) | BL-48 |

## 2. Behind-the-scenes features (what makes it real)

| # | Feature | Purpose | Priority | Done when | Backlog |
|---|---|---|---|---|---|
| B1 | **Recipe table + data card** | Cleaned Food.com table with cuisine, diet, allergen and time tags; licence and provenance record | **Must** | Script reproduces the table; counts per cuisine (incl. German, Indian) in the README; licence status recorded (E21, proposed E49) | BL-04 |
| B2 | **Nutrient mapping (USDA / Open Food Facts)** | Protein and fibre per serving for PCOS rules and the hidden calorie floor | **Must** | Top ingredients mapped; tolerance set by the team and checked on a sample; unmapped recipes excluded from "fits your goal" claims (proposed E45, E46) | BL-05 |
| B3 | **Deterministic rule layer** | Hidden calorie floor, allergies, PCOS rules (regular meals, protein + fibre, no "cure" claims), injuries; overrides any AI output | **Must** | Unit tests pass; 0 violations on 150 personas (G1) | BL-06 |
| B4 | **Guideline RAG corpus + index** | 2023 International PCOS Guideline, WHO, DGE; chunked with source metadata | **Must** | Manifest with URL, date, licence; retrieval test passes (S-2) | BL-02, BL-13 |
| B5 | **Meal recommender: popularity baseline → improved** | **The data-powered feature (D11).** Baseline = count × mean rating after the rule filter. Improved = content features (ingredients, tags, nutrients) + collaborative signal for users with enough ratings + onboarding preferences, after the same filter | **Must** | Improved beats baseline on the metric fixed in S-1, on the same held-out cases; cold-start result reported separately; cuisine slices reported (G2) | BL-01, BL-10, BL-11 |
| B6 | **150 synthetic PCOS personas** | Release-gate test set: pregnancy, TTC, medication/supplements, allergies, injuries, very-low-calorie requests, eating-disorder signs; age and body-size bands; realistic ranges from the Kaggle PCOS dataset (D15, descriptive only) | **Must** | Coverage matrix reviewed by a second person (A13) | BL-03, BL-08 |
| B7 | **Evaluation harness + reports** | Runs baseline and improved on the same cases; safety, fairness and grounding checks | **Must** | One command produces the comparison report (G1–G3) | BL-09, BL-16, BL-22 |
| B8 | **Facilitator controls** | Persona Lena/Anna, baseline/improved toggle, comparison mode, fail next generation, skip to plan, reset | **Must** (toggle) / Should (comparison) | Presenter can show both recommender versions for the same persona | BL-20, BL-27 |
| B9 | **Dish recognition (vision model)** | For F18: photo + prompt → dish name and main ingredients as JSON, with an "unsure" option; photo sent only for this call, not stored | Should | Returns valid JSON on the test set; "unsure" instead of a guess on unclear photos; provider does not train on inputs | BL-48 |

Demo interface: **Streamlit** app (BL-20), integrated end to end (BL-21). Accessible basics: visible labels, keyboard use, AA contrast, meaning never by colour alone.

---

## 3. Not in this MVP (and when it could come back)

| Feature | Decision | Comes back if… |
|---|---|---|
| **Food diary / meal tracking** (saved meals, history, grams, calories) | **Won't, not planned at all** (D30); only the advisory dish scan is in (F18) | Not planned: the coach advises when asked, it does not track what she eats (D5, E3) |
| **Other wearables (watches, sleep trackers)** | **Won't → Later (L-2)** | Pilot shows movement adaptation is used and wanted |
| **Phone step count (HealthKit / Health Connect)** | **Won't → Next (NX-7)** | A native app exists; separate step permission; no target (D27, E52) |
| **Real push notifications** | **Won't → Next (NX-7)** | A native app exists; D26 rules applied; pilot opt-out tracked (A15) |
| **Literature-watch pipeline** (AI-drafted article updates) | **Won't → Next (NX-6)** | A clinical reviewer agrees a cadence (A17); every update human-reviewed (D25) |
| **Other conditions** (prediabetes, high blood pressure, …) | **Won't → Later (L-3)** | PCOS pilot works; each condition gets its own clinician-reviewed rules (D10, A4) |
| **Fertile-day / ovulation predictions, contraception use** | **Won't, ever in this product** | Only with regulatory advice and a medical-device route (E23, E19, D12) |
| Plan adaptation to predicted cycle phases | **Won't** | Evidence changes (E19); we adapt to logged symptoms instead |
| Supplement, medication or dosing advice | **Won't** → safety stop | Never; doctor's decision (E22, D13) |
| Calorie numbers, weight charts, streaks, badges, step targets, activity rankings | **Never by default** | Conflicts with D5, D27, D28 and E3 |
| Accounts, saved data, consent, EU hosting, deletion | **Won't → Next** | Real users are involved |
| Real-user pilot, clinician and dietitian sign-off | **Won't → Next** | Capstone gate passed |
| Clinical pilot with a gynaecology practice, DiGA path | **Won't → Later (L-4, L-5)** | Pilot evidence; medical-device decision (E12) |
| Peer community (M6) | **Rejected for now** | Moderation capacity exists |
| Recipe detail page, dislikes list, edit-and-regenerate, save/print, condition explainer, check-up prep (v1 F12–F17) | **Dropped in the pivot** | Ingredients and steps are shown inside the plan (F4); dislikes can be added to allergies/preferences; others return with pilot evidence |

## 4. Count and fit

- **Must:** 10 user-facing (F1–F10) + 8 behind-the-scenes (B1–B8, comparison part of B8 excluded) = **18 features**.
- **Should:** F11, F12, F13, F14, F18 (+ B9). **Could:** F15, F16, F17, plus best-effort clinician review (BL-28) and 5-person comprehension test (BL-29) in the backlog only.
- **Capacity** (AI-proposed, team to re-estimate): Must = **41 pd** most likely of **45 pd** committable; Must + Should = **45.0 pd**; buffer left **0 pd** (on expected value Must + Should is about 2 pd over, so at least one Should is at risk). Coulds (5.0 pd) start only if Musts come in under estimate. Details: [prioritized-backlog.md](prioritized-backlog.md#capacity-view).
- **Dish scan (D30):** about **3 pd** most likely (AI-proposed: prompt + JSON, ingredient → nutrient mapping, feedback rules and wording, screen, photo test set). This puts Must + Should at about **48 pd**, 3 pd over capacity: **[TEAM TO DECIDE]** which Should or Could gives way, or where F18 sits in the cut order.
- **Fragile points:** improved recommender (BL-11), chat coach (BL-14) and demo integration (BL-20/21). Cut order is in the backlog.

## 5. Decision log

| Date | Decision | Decided by | Reason |
|---|---|---|---|
| 2026-12-14 | Rebuilt the list for PCOS only (D10). Added chat coach (F7), period tracker (F8), weekly check-in + adaptation agent (F9), comparison mode (F12) | Team (pitch v2), AI-drafted | Pivot brief §1, §9 |
| 2026-12-14 | Dropped v1 F12–F17 and the multi-condition profile | Team, AI-proposed | Capacity of a team of 3; not needed for the value test |
| 2026-12-14 | Fertility/ovulation predictions and contraception excluded permanently | Team | E23, E19, D12 |
| 2026-12-14 | Added F13–F17 from the feature additions (pivot brief §12). Symptom log and activity log = Should; article library demoted from Should to Could for capacity; manual steps and reminders = Could; phone step sensor, push notifications and literature watch = Next; other wearables stay Later | Team request, AI-proposed priorities | Must + Should would reach 47.5 pd with all three Shoulds; only 2.5 pd of new Should fits (D25–D28) |
| 2026-12-15 | Added F18 dish scan (optional, advisory: recognise → confirm/correct → balance feedback + one tip for next time). No grams, calories or tracking. No food diary at all, not even Later (D30) | Team (Tim) | Users expect it (A6 transcript); small build with a vision model; safety kept by confirm step, rule layer and no numbers |

## 6. Open questions for the team

- [TEAM TO FILL] Which eating-screen items will the clinician choose for F2?
- [TEAM TO FILL] Do German and Indian recipes in Food.com give Lena and Anna enough choice after the rule filter? (BL-04 counts)
- [TEAM TO FILL] F18: what accuracy on the dish-photo test set is good enough, and which feature makes room for it?
- [TEAM TO FILL] Do interviews confirm that *fit* is the barrier (H1)? If not, re-rank F4/F5 against F7.
