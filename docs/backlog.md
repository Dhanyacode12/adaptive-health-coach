# Sprint Backlog – PCOS/PMOS Coach Capstone

*Living document. We plan in weekly sprints (see [timeline](timeline.md)). Each item here becomes a GitHub issue on the board "PCOS Coach – Capstone Board" when a sprint picks it up. The board is the source of truth for **status**. This file is the source of truth for **what** and **why**.*

The full product backlog from discovery week (BL-01 … BL-21, with estimates and dependencies) is in [DiscoceryWeekDeliverables/05-roadmap/backlog.md](../DiscoceryWeekDeliverables/05-roadmap/backlog.md). The `Ref` column links to it, so nothing is written twice.

## How to use this file
1. **Monday planning:** the PM of the week moves items from "Next sprints" into the current sprint, creates or updates the GitHub issue, and fills in `Issue #`.
2. **During the week:** move cards on the board (To do → Doing → Done). Update this file only when scope changes.
3. **Friday review:** set `Status` here to match the board. Unfinished items go back to the next sprint or the icebox, with a one-line reason.

**Columns:** `Type` = Story (user value) · Task (deliverable, docs, research) · Spike (timeboxed question) · Enabler (technical groundwork) · `Deliv.` = capstone deliverable 1–8 · `Est.` = person-days · `Status` = To do / Doing / Done / Blocked

### Definition of Ready
- Clear outcome, written as a story or task, with acceptance criteria
- Owner named, estimate ≤ 2 pd (split it if bigger)
- Dependencies known

### Definition of Done
- Acceptance criteria met and checked by a second team member
- Work is in the repo (notebook, code, doc) and linked from the issue
- AI-generated claims checked by a human. Sources cited where relevant.
- No real personal health data committed

---

## Sprint 1 – Discovery (14–18 Dec)
**Sprint goal:** We understand our users and data well enough to fix scope: questionnaire live, first interviews done, data sources confirmed, preliminary EDA, architecture v1, one-pager final.
**PM:** Tim · **Capacity:** ~15 pd (≈ 11 pd committable)

| ID | Story / task | Type | Topic | Deliv. | Ref | Owner (proposed) | Est. | Status | Issue # |
|---|---|---|---|---|---|---|---|---|---|
| SB-001 | As a team, we have a project frame so everyone knows the plan, dates and current status | Task | PM | 7 | — | Tim | 0.5 | Doing | [#1](https://github.com/Dhanyacode12/adaptive-health-coach/issues/1) |
| SB-002 | As a team, we know which datasets we may use, under which licence and for what | Task | Data research | 2 | BL-04 | Tim | 1 | To do | [#2](https://github.com/Dhanyacode12/adaptive-health-coach/issues/2) |
| SB-003 | As a team, we have the guideline corpus collected so the RAG has trusted sources | Task | Data research | 2, 4 | BL-13 | Dhanya | 0.5 | To do | [#3](https://github.com/Dhanyacode12/adaptive-health-coach/issues/3) |
| SB-004 | As a team, we know whether Food.com can support a recommender (preliminary EDA) | Spike | EDA | 2, 4 | BL-01, BL-04 | Tim | 1.5 | To do | [#4](https://github.com/Dhanyacode12/adaptive-health-coach/issues/4) |
| SB-005 | As a team, we know realistic value ranges for our synthetic personas (EDA Kaggle PCOS) | Spike | EDA | 2 | BL-03 | Dhanya | 1 | To do | [#5](https://github.com/Dhanyacode12/adaptive-health-coach/issues/5) |
| SB-006 | As a team, we have a live, anonymous questionnaire so many women with PCOS/PMOS can tell us what they need | Task | Interviews | 1 | 04-research/survey | Irem | 1 | To do | [#6](https://github.com/Dhanyacode12/adaptive-health-coach/issues/6) |
| SB-007 | As a team, we have 10 interview participants invited and ≥ 5 booked | Task | Interviews | 1 | 04-research/research-plan | Irem | 1 | To do | [#7](https://github.com/Dhanyacode12/adaptive-health-coach/issues/7) |
| SB-008 | As a team, we have run ≥ 5 interviews and captured anonymised notes | Task | Interviews | 1 | 04-research/interview-guide | Irem + Tim | 2 | To do | [#8](https://github.com/Dhanyacode12/adaptive-health-coach/issues/8) |
| SB-009 | As a team, we have a first architecture concept so we can split the build work | Task | Architecture | 2, 5 | WBS | All | 1 | To do | [#9](https://github.com/Dhanyacode12/adaptive-health-coach/issues/9) |
| SB-010 | As a team, we have a final one-pager that matches our plan and data | Task | One-pager | 1 | — | Dhanya | 0.5 | To do | [#10](https://github.com/Dhanyacode12/adaptive-health-coach/issues/10) |

### Acceptance criteria – Sprint 1

**SB-001 Project frame**
- [ ] README updated for the PCOS/PMOS scope
- [ ] `docs/timeline.md` and `docs/backlog.md` in the repo
- [ ] GitHub Project with To do / Doing / Done, Sprint 1 issues added, all 3 members have access
- [ ] PM rota confirmed at Monday planning

**SB-002 Data sources and licences**
- [ ] Table with link, licence/reuse terms, size, intended use for: Food.com, Kaggle PCOS, USDA FDC, Open Food Facts, guideline/WHO/DGE
- [ ] [data/README.md](../data/README.md) `[TO CHECK]` cells filled in
- [ ] Any source we may *not* use is flagged, with an alternative

**SB-003 Guideline corpus**
- [ ] International PCOS Guideline 2023, relevant WHO and DGE documents saved in `data/raw/guidelines/` (local only)
- [ ] Reuse terms noted (can we quote/chunk them in a demo?)
- [ ] List of documents + versions in `docs/` (or in data/README)

**SB-004 Preliminary EDA Food.com** (reuses the first data check: `src/data/check_foodcom.py`, [docs/data_check_foodcom.md](data_check_foodcom.md); details: [#4](https://github.com/Dhanyacode12/adaptive-health-coach/issues/4))
- [ ] Notebook `notebooks/01_eda_foodcom.ipynb` runs top to bottom from `data/processed/`
- [ ] Ratings: star distribution, ratings per user (share ≥ 5 / ≥ 10), ratings per recipe, ratings per year (for a time-based split)
- [ ] Recipes: cuisine/diet tag shares (German, Indian, Turkish, vegetarian, vegan; "halal" is not a tag), cooking time, ingredient count
- [ ] Nutrition: distributions + outliers; nutrient gap for PCOS rules documented (no fibre → USDA, SB-020)
- [ ] Recipe counts left for Lena (German, no tree nuts) and Anna (Indian, vegetarian) after filters
- [ ] 3–5 findings with what they mean for v1, v2 and the metric (input for SB-012)

**SB-005 Preliminary EDA Kaggle PCOS** (details: [#5](https://github.com/Dhanyacode12/adaptive-health-coach/issues/5))
- [ ] **First:** dataset source and licence confirmed. The file in `data/raw/` (468 × 52) is not the documented Kaggle set (541 women); decide which one we use and update `data/README.md`
- [ ] Notebook `notebooks/02_eda_pcos_kaggle.ipynb` runs top to bottom; data-quality summary (missing, duplicates, impossible values)
- [ ] PCOS vs. non-PCOS table for persona fields only: age, height, weight, BMI, waist, cycle length, irregularity, activity, sugar intake, sleep, acne/skin
- [ ] `docs/persona-ranges.md`: median, IQR, 5th–95th percentile per field + edge cases (age/BMI bands, very long or no cycles), ready for SB-021
- [ ] Clear note: descriptive only, not representative of German users, **no diagnosis/prediction model**, lab values not used

**SB-006 Questionnaire**
- [ ] Survey (incl. Kano block) from [04-research/survey.md](../DiscoceryWeekDeliverables/04-research/survey.md) reviewed and built in a form tool
- [ ] Consent text and anonymity: no names, no health identifiers. Interview sign-up is a separate form.
- [ ] Link shared via allowed channels. Target ≥ 40 answers (goal 60–100).

**SB-007 Recruitment**
- [ ] 10 invitations sent via allowed channels (network, communities **only with moderator permission**)
- [ ] ≥ 5 sessions booked this week. Sample mix recorded in the research plan's "sample gap record".

**SB-008 Interviews**
- [ ] ≥ 5 interviews held with [interview-guide.md](../DiscoceryWeekDeliverables/04-research/interview-guide.md), including the feature card sort
- [ ] Notes coded P1, P2, … and stored without names or contact details
- [ ] First patterns noted in [pattern-table-and-hypotheses.md](../DiscoceryWeekDeliverables/04-research/pattern-table-and-hypotheses.md) (H1–H3)

**SB-009 Architecture concept v1**
- [ ] `docs/architecture.md` with a component diagram (Mermaid): data prep → rule filter → recommender v1/v2 → plan assembly → RAG chat → weekly agent → Streamlit
- [ ] Data flow + where the rule layer overrides AI output
- [ ] Tech choices with a short reason each: LLM provider, embeddings/vector store, Python libraries, Streamlit
- [ ] Open questions listed (owner + due date)

**SB-010 One-pager final**
- [ ] Product name decided (or shortlist with a decision date)
- [ ] "196 with PCOS" corrected to **177**. "PCOS/PMOS" terminology used.
- [ ] Team names filled in. Plan section matches [timeline.md](timeline.md).

---

## Next sprints (draft – refine at sprint planning)

### Sprint 2 – Scope locked (28–31 Dec, reduced, ~6 pd)
| ID | Story / task | Type | Deliv. | Ref | Est. | Status |
|---|---|---|---|---|---|---|
| SB-012 | Fix the evaluation protocol: metric (Recall@10 / NDCG@10), held-out split, cold-start eval, **before training** | Spike | 4 | BL-01 | 1.5 | To do |
| SB-013 | Clean recipe + ratings tables, tags, data card, prep script (minimal backend) | Enabler | 5 | BL-04 | 1.5 | To do |
| SB-014 | Research readout from interviews + survey (H1–H3 decisions) | Task | 1 | 04-research/research-readout | 1 | To do |
| SB-011 | As Safety & Quality Lead, I want one complete, testable list of safety rules (`docs/safety-rules.md`), so that the rule layer (SB-017) can be coded and the 150 personas (SB-021) can be generated with expected outcomes, without anyone guessing. *Moved from S1 (was stretch).* Details: [#11](https://github.com/Dhanyacode12/adaptive-health-coach/issues/11) | Task | 2 | BL-06 | 1.5 | To do |
| SB-015 | Safety rule spec v1 signed off by the team (review of SB-011) | Task | 2 | BL-06 | 1 | To do |
| SB-016 | Update scope & roadmap (2–3 goals, 3–5 opportunities, Now/Next/Later, assumptions) | Task | 3 | 05-roadmap/roadmap | 0.5 | To do |

**Acceptance criteria – SB-011 Safety rule spec v1** (owner: Dhanya)
- [ ] `docs/safety-rules.md` in the repo; every rule written as **When → Then → Why → Test** (ID, trigger, action, user message, source, status, test cases)
- [ ] Covers: safety stops, red-flag cycle signs, medication/supplements, fertility/contraception questions, food (hidden calorie floor, allergens, diet type), PCOS rules, movement, adaptation ("never stricter"), output (no calorie/weight numbers, source or "No source found")
- [ ] Every rule has a source (E-/D-/A- ID or "team decision") and ≥ 1 "fires" + ≥ 1 "does not fire" test case
- [ ] Priority order STOP > BLOCK > ADJUST > NOTICE written down
- [ ] Open numbers (calorie floor, protein per meal, fibre, eating screen, age limit) decided or marked *[TEAM TO DECIDE]*
- [ ] Coverage table RAI-1 … RAI-6 has no gaps; clinician items marked "needs clinician review"

### Sprint 3 – Baseline + midterm (4–8 Jan)
| ID | Story / task | Type | Deliv. | Ref | Est. | Status |
|---|---|---|---|---|---|---|
| SB-017 | Deterministic rule layer + unit tests | Enabler | 4, 5 | BL-06 | 2.5 | To do |
| SB-018 | Evaluation harness (same cases for v1 and v2) | Enabler | 4 | BL-09 | 1.5 | To do |
| SB-019 | **v1 popularity baseline** after the rule filter, scored on held-out ratings (target Thu 7 Jan) | Enabler | 4 | BL-10 | 1 | To do |
| SB-020 | Nutrient mapping USDA/OFF + tolerance check | Enabler | 5 | BL-05 | 2 | To do |
| SB-021 | 150-persona generator + expected outcomes | Enabler | 4 | BL-03, BL-08 | 2 | To do |
| SB-022 | Streamlit skeleton (early prototype for the midterm) | Story | 6 | BL-20 | 1.5 | To do |
| SB-023 | Midterm presentation (7–10 min): why, can we, what, next | Task | 8 | — | 1.5 | To do |

### Sprint 4 – Improve + integrate (11–15 Jan)
| ID | Story / task | Type | Deliv. | Ref | Est. | Status |
|---|---|---|---|---|---|---|
| SB-024 | **v2 improved recommender** (content + collaborative + preferences), compared with v1 on the same cases | Enabler | 4 | BL-11 | 4 | To do |
| SB-025 | Guideline retrieval index + grounded chat coach | Story | 4, 6 | BL-13, BL-14 | 3 | To do |
| SB-026 | Weekly plan assembly + swap + "Why this?" | Story | 6 | BL-12, BL-15 | 2 | To do |
| SB-027 | Period/symptom tracker + weekly check-in agent (simulated users) | Story | 6 | BL-17, BL-18, BL-19 | 3 | To do |
| SB-028 | Streamlit demo: all screens for Lena and Anna | Story | 6 | BL-20 | 2.5 | To do |

### Sprint 5 – Finish (18–20 Jan)
| ID | Story / task | Type | Deliv. | Ref | Est. | Status |
|---|---|---|---|---|---|---|
| SB-029 | 150-persona safety eval (G1) + fairness slices (G2) + grounding eval (G3) | Task | 4 | BL-16, BL-21 | 2 | To do |
| SB-030 | README with run instructions, requirements.txt, repo clean-up | Task | 7 | — | 1 | To do |
| SB-031 | Final slides (10–12 min) in the repo: problem, users, feasibility, roadmap, demo, v1 vs v2, learnings | Task | 8 | — | 2 | To do |
| SB-032 | Two full dry runs incl. live demo + backup video | Task | 8 | — | 1 | To do |

---

## Icebox / ideas (only after M4, if time allows)
*Discovery "Should/Could" items and new ideas. Quality of the core feature beats the number of extras.*

| ID | Idea | Source | Notes |
|---|---|---|---|
| | Activity log + daily symptom log feeding the weekly loop | Pivot brief §12 A-4, A-5 | Should, first to cut |
| | Learn library (4 reviewed articles) | §12 A-1 | Could |
| | Manual step entry, in-app reminders | §12 A-3, A-6 | Could |
| | Evaluation dashboard | Course optional extras | |
