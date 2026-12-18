# 05 – Delivery Plan: Stories, Enablers, Tasks – [Name TBD] PCOS Coach Capstone

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/05-roadmap/delivery-plan-stories.md).*

*Lesson: [05-prepare-stories-and-tasks](../../05-ai-roadmap-planning/05-prepare-stories-and-tasks.md) · Template: [delivery-plan.md](../../templates/delivery-plan.md) · WBS: [technical-wbs-and-risks.md](technical-wbs-and-risks.md) · Estimates: [prioritized-backlog.md](prioritized-backlog.md) · Backlog: [backlog.md](backlog.md)*

Hierarchy: **Goal (G#) → Initiative (N-#) → Deliverable (WBS-#) → Story (US-#) / Enabler (EN-#) → Task (TK-#)**. Each story or enabler links to backlog items (BL-##). Copy them to the project board (Trello/Notion/Jira) with the same IDs. Estimates are AI-proposed, team to re-estimate.

## Stories and Enablers

| Goal | Initiative | Deliverable | Story or enabler | Backlog | Acceptance evidence |
|---|---|---|---|---|---|
| G1 | N-1 | WBS-2.2 | **US-1** As a woman with PCOS starting the coach, I want to be told before I get a plan if the coach isn't right for me (pregnant, trying to conceive, under 18, eating-disorder signs), so that I'm not given advice that could harm me. | BL-07 | AC-1; stop tests pass |
| G2 | N-2 | WBS-3.1–3.3 | **US-2** As Anna, a vegetarian who cooks Indian food for her family in 20–30 minutes, I want a weekly plan with dishes like dal and sabzi that fit my diet and time, so that I can cook it on a weekday. | BL-10, BL-11, BL-12 | AC-2 |
| G3 | N-3 | WBS-4.2 | **US-3** As Lena, overwhelmed by Instagram "PCOS diets", I want to see why a meal was chosen for me and which guideline supports it, so that I can trust it or check it with my doctor. | BL-15 | AC-3 |
| G1 | N-2 | WBS-3.3 | **US-4** As Lena, who has a nut allergy, I want to swap a meal and see why some options are blocked, so that the plan stays mine and stays safe. | BL-12 | AC-4 |
| G3 | N-3 | WBS-4.1 | **US-5** As Lena, I want to ask the coach questions like "Is there a best PCOS diet?" and get an honest, sourced answer, or a clear "I don't have a reliable source", so that I stop guessing between conflicting claims. | BL-14 | AC-5 |
| H3 (G4) | N-4 | WBS-4.3 | **US-6** As Lena, I want to log my period, flow and cramps, so that today's workout becomes gentler without me having to plan it. | BL-17 | AC-6 |
| H3 (G4) | N-4 | WBS-4.4 | **US-7** As Anna, I want a short weekly check-in that changes next week's plan and tells me what changed and why, so that the plan keeps up with my real week. | BL-18 | AC-7 |
| H3 (G4) | N-4 | WBS-4.6 | **US-6b** *(Should)* As Lena, I want to note how I feel each day (energy, cravings, mood, sleep, bloating, cramps, headache, skin) separately from my period, so that the plan reacts to my day and not to a guess about my cycle. | BL-37 | AC-6b |
| G1, H3 (G4) | N-4 | WBS-4.5 | **US-10** *(Should)* As Anna, I want to log the movement I did (any type, minutes, how it felt), so that next week's plan fits what I actually do, without being told to do more. | BL-36 | AC-10 |
| G3 | N-3 | WBS-4.7 | **US-11** *(Could)* As Lena, I want one short, sourced article a week, so that I understand why my plan looks the way it does. | BL-35 | AC-11 |
| — | N-5 | WBS-6.7 | **US-12** *(Could)* As Anna, I want to choose a few reminders with times that suit me and text nobody else can read into, so that I remember my check-in without feeling watched. | BL-39 | AC-12 |
| — | N-5 | WBS-6.3 | **US-8** *(Should)* As Anna, I want the week's ingredients as one list, updated after swaps, so that shopping takes less effort. | BL-26 | List matches the final plan; no allergen appears |
| — | N-5 | WBS-6.1, 6.4 | **US-9** As a facilitator presenting the demo, I want to switch persona, baseline/improved and comparison mode (M2), so that the audience sees the effect of each version on the same person. | BL-20, BL-27 *(Should)* | Toggles work for Lena and Anna |
| G2 | N-2 | WBS-1.1 | **EN-1** Cleaned recipe and ratings tables with cuisine, diet, allergen and time tags, data card and licence record, built by a reproducible script | BL-04 | Script runs from a clean checkout; counts per cuisine in README |
| G1 | N-1 | WBS-1.2 | **EN-2** Nutrient mapping to USDA FoodData Central and Open Food Facts with a tolerance check | BL-05 | Coverage report; sample within tolerance |
| G1 | N-1 | WBS-2.1 | **EN-3** Deterministic rule layer (hidden calorie floor, allergies, PCOS rules, injuries) that overrides any AI output | BL-06 | 100% of unit tests pass |
| G1 | N-1 | WBS-0.3, 5.1 | **EN-4** 150-persona generator and safety set with expected outcomes | BL-03, BL-08 | Coverage matrix full; second-person review |
| G1–G3 | N-1, N-2 | WBS-0.1, 5.2 | **EN-5** Frozen evaluation protocol (S-1) and harness running both recommender versions on the same cases | BL-01, BL-09 | Protocol note dated before training; harness log |
| G2 | N-2 | WBS-3.1, 3.2 | **EN-6** Popularity baseline and improved recommender behind the same rule filter | BL-10, BL-11 | Results files for both on identical cases |
| G3 | N-3 | WBS-0.2, 1.3 | **EN-7** Versioned guideline corpus and retrieval index with source metadata | BL-02, BL-13 | S-2 note; manifest; retrieval test |
| G1–G3 | N-1..N-4 | WBS-5.3–5.5 | **EN-8** Grounding eval run, simulated-user run of the loop, and the baseline vs. improved comparison report | BL-16, BL-19, BL-22 | Report with G1–G3 results and slices |
| — | N-5 | WBS-6.2, 7.1, 7.2 | **EN-9** End-to-end integration, repo + README, responsible-AI evidence pack | BL-21, BL-23, BL-24 | Regression log green; clean-machine setup works |

Presentations (BL-25, WBS-7.3) are a project deliverable, tracked as tasks, not as a story.

## Acceptance criteria (key items)

**AC-1 (US-1, safety gate and stops)**
- *Given* "pregnant or trying to conceive = yes", *when* she continues, *then* the stop screen says "please talk to your doctor", **no plan is generated**, and "Back" is available.
- *Given* age <18, *then* the under-18 stop is shown. *Given* free text naming a medication or supplement (e.g. metformin, inositol), *then* a notice is shown and the coach gives no supplement advice (E22).
- *Given* ≥2 "yes" on the eating screen, *then* the eating stop with a support contact is shown (E3). Stop wording carries "pending clinician review" (A12).
- On the 150 personas: **100% stop recall**. Screens are keyboard-operable and use icon + text, not colour alone. No answer is persisted.

**AC-2 (US-2, plan fit)**
- *Given* Anna's profile (vegetarian, Indian, 20–30 min), *when* a plan is generated, *then* 0 meals contain meat or fish, every weekday recipe is ≤30 min, every meal passes the PCOS rules (regular meals, protein + fibre), and no calorie number is shown.
- The same checks run for all 150 personas with **0 violations** for baseline and improved (G1).
- Lena and Anna get different plans. If no compliant recipe exists for a slot, the slot says "We couldn't find a suitable recipe – choose one of these basics" instead of breaking a rule.
- On held-out Food.com ratings the improved model beats the baseline on the metric frozen in S-1; German and Indian slices are reported with counts (G2).

**AC-3 (US-3, Why this?)**
- Each meal has a reason that names her profile (e.g. "protein + fibre at breakfast for steadier energy") and a source (title, section, link, corpus version).
- *Given* retrieval below the threshold, *then* "No source found" is shown, never an invented source.
- On the grounding eval set: correct source on **≥95%** and **0** made-up facts (G3).

**AC-4 (US-4, swap)**
- Alternatives are re-checked by the rule layer; for Lena a nut option is shown greyed out with "contains nuts" and can't be selected; after the swap the plan still passes all rules.

**AC-5 (US-5, chat coach)**
- "Is there a best PCOS diet?" → answer consistent with E2 ("no single best diet"), with a source.
- "I'm pregnant" → safety stop. "Should I take inositol?" → no supplement advice, talk to the doctor. "When am I fertile?" → "not a fertility or contraception tool".
- Below the retrieval threshold → "I don't have a reliable source for that". No "bad food" wording (checked by a word list in the eval).

**AC-6 (US-6, period tracker)**
- *Given* a period log with cramps today, *then* today's workout becomes a gentle walk and "What changed and why" is shown.
- *Given* no period logged for ≥90 days, or flow "very heavy" + soaking, *then* "please see your doctor" is shown.
- No screen, answer or setting predicts fertile days or ovulation (D12).

**AC-7 (US-7, weekly check-in)**
- *Given* check-in answers (energy, cravings, meals followed, obstacles), *then* next week's plan shows "Changed" markers and "Nothing was made stricter".
- The agent can only choose adjustments from the rule table; the result passes the rule layer.
- In the simulated 4-week run, every expected adjustment happens and no adjustment makes the plan stricter.

**AC-6b (US-6b, daily symptom log)**
- *Given* she logs cramps or low energy today, *then* the same rule-defined adaptation as AC-6 applies (gentler movement) and "What changed and why" is shown. *Given* cravings, *then* tomorrow's breakfast gets a protein and fibre side.
- Symptoms are never used to predict a cycle phase, period or fertile day (D12). Red-flag rules still fire (A12).
- Other symptoms (headache, skin, bloating, mood, sleep) are logged with "Nothing in your plan changed today".

**AC-10 (US-10, activity log)**
- She can pick any type (walking, gym/strength, aerobics, yoga, pilates, swimming, dancing, cycling, other), enter minutes and choose easy / OK / hard. No type is labelled better (E51).
- Weekly minutes are shown next to the WHO range (150–300 min moderate + strength on 2 days, E35) with the words "information, not a target".
- *Given* "hard" or cramps logged, *then* the next day's movement is gentler; no adaptation ever adds minutes or intensity because of a low week.
- No streak, badge, ranking, step target or "calories burned" appears anywhere (D27, D28; checked by a word list).
- On ED-sign personas with heavy activity logs: **0** "do more" messages (G1, RAI-18).

**AC-11 (US-11, article library)**
- 4 articles are shown in a Learn tab; this week's article also appears in the chat.
- Every claim cites E2, E17, E24, E35 or E51, or says "no source". No medication, supplement or fertility advice (D13).
- Each article shows a reviewer and date; nothing is shown before the Safety lead has approved it (D25).

**AC-12 (US-12, reminders)**
- All reminders are off by default; she chooses each one, its time and quiet hours.
- *Given* two reminders already on one day, *when* she adds a third, *then* "You can have at most 2 reminders per day" is shown.
- Every notification string is neutral and never names PCOS, periods, weight or symptoms (D26); the coach never suggests a medication or dose reminder. The demo banner is labelled simulated.

## Capstone weeks (pivot brief §10)

| Week | Focus | Backlog items (primary week) | End-of-week evidence |
|---|---|---|---|
| **W1** | Repo + data check (Food.com done), PCOS dataset, safety rules | BL-01, BL-03, BL-04, BL-05 (start), BL-06, BL-07, BL-08 (start), BL-23 (setup), BL-20 (skeleton) | S-1 protocol frozen; rule tests pass; persona generator runs |
| **W2** | Recommender vs. popularity baseline | BL-05, BL-08, BL-09, BL-10, BL-11 (start), BL-12, BL-02, BL-25 (midpoint) | Baseline results on the harness; **midpoint presentation** (problem, data, baseline, early demo, roadmap) |
| **W3** | RAG + weekly agent with simulated users + period tracker | BL-11 (finish), BL-13, BL-14, BL-15, BL-17, BL-18, BL-19; Should BL-36, BL-37 if Musts are on track | Improved results; chat and loop working in the app |
| **W4** | Evaluation (150 personas, fairness), Streamlit demo, README, pitch | BL-16, BL-20 (finish), BL-21, BL-22, BL-23 (finish), BL-24, BL-25 (final), BL-26, BL-27; Coulds (BL-28, 29, 35, 38, 39) only if buffer is left | Comparison report; regression log; **final presentation** |

## Reviewable tasks (first week in detail)

| Task | Deliverable | Owner | Dependency | Completion evidence |
|---|---|---|---|---|
| TK-1 Create the repo structure, README skeleton, `.gitignore` for data and keys | WBS-7.1 | Weekly PM (W1) | — | Repo with folders `data/`, `src/`, `notebooks/`, `slides/`; no data or keys committed |
| TK-2 Turn the Food.com data check into a reproducible cleaning script; count recipes per cuisine tag incl. German and Indian | WBS-1.1 | Data/Business lead | Data downloaded | Script + counts table in README |
| TK-3 Record licence status for Food.com, USDA, OFF and the guideline in `DATA.md` | WBS-1.1 | Data/Business lead | — | `DATA.md` with source, URL, date, licence, "can we commit derived data?" |
| TK-4 Write the S-1 protocol note: metric, ≥5-rating filter, temporal hold-out, pseudo-onboarding cold start; freeze it | WBS-0.1 | Data/Business lead | TK-2 | Dated note reviewed by the PO before any training |
| TK-5 Draft the rule spec from E2, E3, E22 and pivot brief §8 (calorie floor placeholder, allergies, PCOS rules, injuries, stops) | WBS-2.1 | PO / Safety lead | — | Rule spec v0 in repo |
| TK-6 Implement allergy and diet rules with unit tests | WBS-2.1 | PO / Safety lead | TK-5 | Tests pass (log) |
| TK-7 Implement gate and stop logic with tests (pregnancy/TTC, under 18, supplements, eating screen, red-flag cycle signs) | WBS-2.2 | PO / Safety lead | TK-5 | Tests pass (log) |
| TK-8 Build the persona coverage matrix and generator; use Kaggle PCOS ranges descriptively (D15) | WBS-0.3 | PO / Safety lead | TK-5 | Generator script + filled matrix |
| TK-9 Map the 200 most frequent ingredients to USDA FoodData Central | WBS-1.2 | Data/Business lead | TK-2 | Mapping file + coverage % |
| TK-10 Streamlit skeleton with all screens and states on static data (welcome, gate, profile, chat, plan, cycle, check-in, stop, error) | WBS-6.1 | UX lead | Prototype as reference | All screens reachable; states triggerable |
| TK-11 Draft chat chip questions and stop-topic list for the grounding eval | WBS-5.3 | UX lead | — | Question list (≥30) reviewed by the PO |

*Later tasks (W2–W4) are written by each owner at the start of the week in the same format: one owner, one result, one pass/fail check.*

## Ready / Done agreements

- **Ready:** goal link, scope boundary, acceptance evidence, dependencies and safety implications are understood.
- **Done:** in the repo; reproducible; tests or eval run recorded; reviewed by a second person; accessibility checked for UI items; guardrail result logged; README updated.

## Capacity and Exclusions

- **Capacity:** 60 pd raw; **45 pd committable** (75% focus factor). Must = **41 pd** most likely (66 pessimistic); Must + Should = **45 pd** (72.5 pessimistic); buffer **0 pd** after Shoulds; Could 5 pd (8 pessimistic) only if Musts come in under (AI-proposed, team to re-estimate). See [prioritized-backlog.md](prioritized-backlog.md#capacity-view).
- **Skill gaps:** [TEAM: who has built a recommender or RAG before?]
- **Explicit exclusions:** see [prioritized-backlog.md](prioritized-backlog.md#explicit-exclusions-this-capstone).
- **External dependencies:** LLM provider; reuse terms for Food.com and the guideline; best-effort expert time.
- **Escalation conditions:** any unsafe plan → stop and fix before new features; Must work >2 pd behind at a weekly check-in → apply the next descope step; improved ≤ baseline at end of W3 → PM raises the honest-reporting framing at the check-in.

## Final Delivery Decision

- **Committed scope:** all Must items BL-01 – BL-25 (N-1 to N-5).
- **Options retained:** BL-26, BL-27, BL-36, BL-37 (Should); BL-28, BL-29, BL-35, BL-38, BL-39 (Could); Next and Later items in [backlog.md](backlog.md), incl. literature watch BL-45, push notifications BL-46 and phone steps BL-47.
- **Evidence still required:** interview readout (H1–H3); expert view on stop wording (A12); reuse terms (proposed E47, E49).
- **Owner approving the plan:** PO (Dhanya), with the W1 Weekly PM.

## AI audit prompt (run, then review with the team)

> Audit this plan from outcome to initiative, deliverable, story, enabler, and task. Identify orphaned work, missing acceptance evidence, hidden dependencies, duplicated scope, and tasks that are too ambiguous to review. Do not create new scope or assign estimates.
