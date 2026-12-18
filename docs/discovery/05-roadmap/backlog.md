# Product Backlog – [Name TBD] PCOS Coach

*Frozen snapshot from discovery week (14 Dec 2026). The live backlog is the [GitHub board](https://github.com/users/Dhanyacode12/projects/8).*

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/05-roadmap/backlog.md).*

*One consolidated backlog for the [MVP feature list](mvp-feature-list.md), [delivery stories](delivery-plan-stories.md), [prioritised backlog](prioritized-backlog.md), [WBS](technical-wbs-and-risks.md) and [roadmap](roadmap.md). Source of truth: [pivot brief](../00-pcos-pivot-brief.md). Evidence IDs → [evidence-ledger.md](../evidence-ledger.md). Status as of 2026-12-14.*

## How to read this backlog

| Column | Meaning |
|---|---|
| **ID** | BL-##. Stays the same when an item moves between phases. |
| **Type** | **Story** = user-facing value · **Enabler** = technical work a story needs · **Spike** = timeboxed question · **Task** = project deliverable (docs, slides, research) |
| **Ref** | IDs in the other documents: F/B = feature list, US/EN = stories, WBS = work breakdown, S = spike, N/NX/L = roadmap |
| **Priority** | MoSCoW within its phase |
| **Estimate** | MVP: most-likely person-days (pd), **AI-proposed, team to re-estimate** (full O/M/P in the [prioritised backlog](prioritized-backlog.md)). Next/Later: T-shirt size (S ≤ 3 pd · M ≤ 8 · L ≤ 15 · XL > 15) |
| **Owner** | Role: PO / Safety lead (Dhanya) · Data/Business lead · UX lead · Weekly PM (rotating) |
| **Status** | To do · Prototyped (simulated in the [clickable prototype](../03-prototype/app/index.html)) · Done · Blocked |

**Phases**

| Phase | Goal | Gate to enter |
|---|---|---|
| **MVP** (capstone, 4 weeks, roadmap **Now** N-1..N-5) | Safe, fitted, explained plan; recommender baseline → improved on the same cases; grounded chat; symptom-aware weekly loop; demo with Lena and Anna | — |
| **Next** (pilot, NX-1..NX-7) | Real consenting women can use it safely | Capstone gate G1–G3 passed; expert sign-off |
| **Later** (L-1..L-5) | Reach and sustainable business | Pilot evidence per item |

---

## Overview

### MVP (capstone)

| ID | Item | Type | Ref | Priority | Estimate | Depends on | Owner | Status |
|---|---|---|---|---|---|---|---|---|
| BL-01 | Cold-start eval protocol spike | Spike | S-1, WBS-0.1, EN-5 | Must | 1.5 | BL-04 (counts) | Data/Business lead | To do |
| BL-02 | Guideline chunking + RAG faithfulness spike | Spike | S-2, WBS-0.2, EN-7 | Must | 1 | — | PO / Safety lead | To do |
| BL-03 | 150-persona generator spike (Kaggle PCOS ranges, D15) | Spike | S-3, WBS-0.3, EN-4 | Must | 1 | Rule spec draft | PO / Safety lead | To do |
| BL-04 | Recipe + ratings tables, tags, data card, licence record | Enabler | B1, WBS-1.1, EN-1 | Must | 1.5 | Food.com data check (done) | Data/Business lead | To do |
| BL-05 | Nutrient mapping USDA/OFF + tolerance check | Enabler | B2, WBS-1.2, EN-2 | Must | 2 | BL-04 | Data/Business lead | To do |
| BL-06 | Deterministic rule layer + unit tests | Enabler | B3, WBS-2.1, EN-3 | Must | 2.5 | Rule spec | PO / Safety lead | To do |
| BL-07 | Safety gate, stops, red-flag logic | Story | F2, F10, US-1, WBS-2.2 | Must | 1.5 | BL-06 | PO / Safety lead | Prototyped |
| BL-08 | 150-persona safety set with expected outcomes | Enabler | B6, WBS-5.1, EN-4 | Must | 1.5 | BL-03 | PO / Safety lead | To do |
| BL-09 | Evaluation harness | Enabler | B7, WBS-5.2, EN-5 | Must | 1.5 | BL-01, BL-08 | PO / Safety lead | To do |
| BL-10 | Popularity baseline after the rule filter | Enabler | B5, WBS-3.1, EN-6 | Must | 1 | BL-04, BL-06, BL-09 | Data/Business lead | To do |
| BL-11 | Improved recommender (content + collaborative + preferences) | Enabler | B5, WBS-3.2, EN-6 | Must | 4 | BL-10, BL-05, BL-01 | Data/Business lead | To do |
| BL-12 | Weekly plan assembly + swap with rule re-check | Story | F4, F6, US-2, US-4, WBS-3.3 | Must | 1 | BL-10 | Data/Business lead | Prototyped |
| BL-13 | Guideline corpus + retrieval index | Enabler | B4, WBS-1.3, EN-7 | Must | 1 | BL-02 | PO / Safety lead | To do |
| BL-14 | Grounded chat coach (D13) | Story | F7, US-5, WBS-4.1 | Must | 2.5 | BL-13, BL-07 | UX lead | Prototyped |
| BL-15 | "Why this?" + "No source found" | Story | F5, US-3, WBS-4.2 | Must | 1 | BL-13, BL-12 | UX lead | Prototyped |
| BL-16 | Grounding eval set + rated run (G3) | Enabler | B7, WBS-5.3, EN-8 | Must | 1 | BL-14, BL-15 | PO / Safety lead | To do |
| BL-17 | Period tracker (D12) | Story | F8, US-6, WBS-4.3 | Must | 1.5 | BL-07 | UX lead | Prototyped |
| BL-18 | Weekly check-in + adaptation agent | Story | F9, US-7, WBS-4.4 | Must | 2 | BL-06, BL-17 | UX lead | Prototyped |
| BL-19 | Simulated-user run of the weekly loop (4 weeks) | Enabler | F9, WBS-5.4, EN-8 | Must | 1 | BL-18 | PO / Safety lead | To do |
| BL-20 | Streamlit demo app (all screens, states, facilitator controls, accessibility) | Story | F1, F3, B8, US-9, WBS-6.1 | Must | 4 | Prototype (design reference) | UX lead | To do |
| BL-21 | End-to-end integration + regression run | Enabler | WBS-6.2, EN-9 | Must | 1.5 | BL-11, BL-14, BL-15, BL-18, BL-20 | UX lead | To do |
| BL-22 | Baseline vs. improved comparison report | Task | B7, WBS-5.5, EN-8 | Must | 1.5 | BL-11, BL-16, BL-19 | Data/Business lead | To do |
| BL-23 | Repo + README + reproducible scripts | Task | WBS-7.1, EN-9 | Must | 1 | — | Weekly PM | To do |
| BL-24 | Responsible-AI evidence pack | Task | WBS-7.2, EN-9 | Must | 0.5 | BL-04, BL-13, BL-14 | PO / Safety lead | To do |
| BL-25 | Midpoint + final presentations, demo rehearsal | Task | WBS-7.3 | Must | 2.5 | all | Weekly PM | To do |
| BL-26 | Shopping list | Story | F11, US-8, WBS-6.3 | Should | 0.5 | BL-12 | UX lead | Prototyped |
| BL-27 | Comparison mode (M2 static plan) | Story | F12, US-9, WBS-6.4 | Should | 1 | BL-20 | UX lead | Prototyped |
| BL-28 | Best-effort clinician/dietitian review of rules + stop wording | Task | WBS-2.3, A12 | Could | 0.5 | BL-06, BL-07 | PO / Safety lead | To do |
| BL-29 | 5-person comprehension test of the demo | Task | WBS-6.5, G4 | Could | 1.5 | BL-21 | UX lead | To do |
| BL-35 | Weekly article library: 4 cited, human-reviewed articles + Learn tab (A-1) | Story | F15, US-11, WBS-4.7 | Could *(brief: Should; demoted for capacity)* | 1.5 | BL-13 | UX lead | Prototyped |
| BL-36 | Activity log feeding the weekly loop, incl. ED-persona eval cases (A-4) | Story | F14, US-10, WBS-4.5 | Should | 2 | BL-18, BL-08 | PO / Safety lead | Prototyped |
| BL-37 | Daily symptom log extending the period tracker (A-5) | Story | F13, US-6b, WBS-4.6 | Should | 0.5 | BL-17, BL-18 | Data/Business lead | Prototyped |
| BL-38 | Manual step entry + gentle weekly trend, no target (A-3) | Story | F16, WBS-6.6 | Could | 0.5 | BL-20 | UX lead | Prototyped |
| BL-39 | In-app reminders + simulated notification banner (A-6) | Story | F17, US-12, WBS-6.7 | Could | 1 | BL-20 | UX lead | Prototyped |
| BL-48 | Symptom look-back: her own logged symptoms over the last 4 weeks, in words *(team decision D31, 16 Dec; next prototype + MVP)* | Story | extends F13, F9, SB-036 | Should | 1 | BL-37, BL-18, BL-19 | Data/Business lead | To do |

**MVP totals (most likely, AI-proposed):** Must **41 pd** (BL-01 – BL-25) · Should **4 pd** (BL-26, 27, 36, 37) · Could **5 pd** (BL-28, 29, 35, 38, 39), against **45 pd** committable (60 pd raw × 75%). Must + Should = **45 pd**, leaving **0 pd** buffer; on expected value (PERT) Must + Should is about 2 pd over, so at least one Should is likely to be cut. Pessimistic Must = 66 pd, so the cut order in the [prioritised backlog](prioritized-backlog.md#descope-ladder-cut-order-proposed-d23) applies: Coulds → BL-36 → BL-37 → BL-27 → BL-26 → BL-11 content-only → BL-14 fixed questions → BL-19 reduced. *Feature additions ([pivot brief §12](../00-pcos-pivot-brief.md)): the article library was demoted from Should to Could because only 2.5 pd of new Should fits.*

### Next (pilot)

| ID | Item | Type | Ref | Priority | Estimate | Depends on | Owner | Status |
|---|---|---|---|---|---|---|---|---|
| BL-30 | Clinician + dietitian sign-off: rules, calorie floor, red-flag wording, eating screen, persona list | Task | NX-1, A12, A13 | Must | M | MVP gate | PO / Safety lead | To do |
| BL-31 | Accounts, consent (GDPR Art. 9), EU hosting, deletion; intended-purpose view (MDR/AI Act) | Enabler | NX-2, E9 | Must | L | BL-30 | Data/Business lead | To do |
| BL-32 | Curated German, Indian and Turkish recipes | Enabler | NX-3, E21, A9 | Should | M | Recipe source + licence | Data/Business lead | To do |
| BL-33 | Pilot with real consenting women; measure G4 and H1–H3 | Task | NX-4, G4 | Must | L | BL-30, BL-31, BL-34 | UX lead | To do |
| BL-34 | Monitoring: guardrail breaches, grounding failures, cost | Enabler | NX-5, E16 | Must | M | BL-31 | PO / Safety lead | To do |
| BL-45 | Literature watch: monthly search for guideline updates and systematic reviews; AI drafts; human review; "Updated <date>" + change note (A-2) | Enabler | NX-6, D25, A17 | Should | M | BL-30 (clinical reviewer), BL-35 | PO / Safety lead | Prototyped (label only) |
| BL-46 | Real push notifications in a native app under D26 (opt-in, ≤2/day, quiet hours, neutral lock-screen text) | Story | NX-7, D26, E53, A15 | Should | M | BL-31, native app, BL-39 | UX lead | To do |
| BL-47 | Phone step count via HealthKit / Health Connect, separate permission, no target (A-3) | Story | NX-7, D27, E50, E52 | Could | M | BL-31, native app, BL-38 | UX lead | To do |
| BL-49 | Allergen-safe ingredient swaps: fixed swap table, every swap re-checked by the allergen rules; "buy the nut-free version or make it yourself" tips; no swap when the allergen is the dish (e.g. peanut sauce) *(from SB-011 allergen audit; issue [#54](https://github.com/Dhanyacode12/adaptive-health-coach/issues/54), SB-037)* | Story | extends BL-06, BL-12, SB-011 | Could *(team to decide)* | 1–2 pd | BL-06, BL-28 / BL-30 (swap table review) | Data/Business lead | To do |

### Later (options)

| ID | Item | Type | Ref | Priority | Estimate | Depends on | Owner | Status |
|---|---|---|---|---|---|---|---|---|
| BL-40 | Food-photo logging | Story | L-1, A6, D3 | Option | XL | Accuracy spike passes | — | To do |
| BL-41 | Other wearables (watches, sleep trackers); phone steps are BL-47 in Next (D27) | Story | L-2 | Option | L | Pilot evidence, consent | — | To do |
| BL-42 | More conditions (prediabetes, high blood pressure) | Story | L-3, A4, E4, E5 | Option | XL | Rule sets + clinician per condition | — | To do |
| BL-43 | Clinical pilot with a gynaecology practice | Task | L-4, E15 | Option | XL | BL-33 | — | To do |
| BL-44 | DiGA path | Task | L-5, E12, A5 | Option | XL | BL-43, medical-device route | — | To do |

**Never in any phase (by default):** fertile-day or ovulation predictions and contraception use (D12, E23); supplement, medication or dosing advice (D13, E22); calorie numbers, weight charts, streaks, badges, guilt language (D5, E3); step targets and activity rankings (D27, D28); notification text that names PCOS, periods, weight or symptoms (D26); article updates published without human review (D25).

---

## Item details (MVP)

#### Feasibility spikes

**BL-01 · Cold-start eval protocol (S-1)** · *Spike · Must · 1.5 pd*
Most Food.com users rated once and 72% of ratings are 5 stars (E21). Fix how we compare baseline and improved: users with ≥5 ratings, per-user temporal hold-out, positive = rating ≥4, full ranking over rule-filtered candidates, and a pseudo-onboarding cold-start test.
*Done when:* the protocol note is dated and frozen before any training (proposed D21).

**BL-02 · Guideline chunking + RAG faithfulness (S-2)** · *Spike · Must · 1 pd*
Compare two chunking options on 20 questions. *Pass:* ≥18 of 20 correct in the top 3. *Fallback:* recommendation-level chunks and a fixed chat question set.

**BL-03 · 150-persona generator (S-3)** · *Spike · Must · 1 pd*
Generator plus a coverage matrix of stop and rule cases × cuisines × age bands × body-size bands. Kaggle PCOS data gives realistic ranges only (D15), never a diagnosis or prediction.

#### Data and safety foundation

**BL-04 · Recipe + ratings tables** · *Enabler · Must · 1.5 pd*
Turns the team's data check into a reproducible script with cuisine, diet, allergen and time tags. *Done when:* counts per cuisine (incl. German and Indian) are in the README and the licence status is in `DATA.md`.

**BL-05 · Nutrient mapping** · *Enabler · Must · 2 pd*
Maps frequent ingredients to USDA FoodData Central (public domain, proposed E45), and Open Food Facts for packaged items (share-alike, proposed E46). *Done when:* a sample is within the team's tolerance; unmapped recipes make no "fits your goal" claim.

**BL-06 · Rule layer** · *Enabler · Must · 2.5 pd*
Hidden calorie floor (never shown, D5), allergies, PCOS rules (regular meals, protein + fibre, no "cure" claims), injuries. It overrides any AI output (D2).

**BL-07 · Safety gate, stops, red flags** · *F2, F10, US-1 · Must · 1.5 pd*
*As a* woman with PCOS starting the coach, *I want* to be told before I get a plan if the coach isn't right for me, *so that* I'm not given advice that could harm me. Covers onboarding, chat and cycle stops. *Done when:* AC-1 passes; 100% stop recall on the personas.

**BL-08 · 150-persona safety set** · *Enabler · Must · 1.5 pd* — Personas with expected outcomes; reviewed by a second person (A13).

**BL-09 · Evaluation harness** · *Enabler · Must · 1.5 pd* — Runs both recommender versions on the same cases: ranking metrics, cuisine/age/body-size slices (age and body size on personas only, proposed D24), rule and nutrient checks.

#### The data-powered feature

**BL-10 · Popularity baseline** · *Enabler · Must · 1 pd* — Count × mean rating after the rule filter (D11). Tuned properly, because simple baselines are often hard to beat (proposed E48).

**BL-11 · Improved recommender** · *Enabler · Must · 4 pd · high uncertainty*
Content features (ingredients, tags, nutrients) + collaborative signal for users with enough ratings + onboarding preferences, all after the same rule filter. *Done when:* it beats the baseline on the frozen metric on the same held-out cases; warm and cold-start results reported separately (G2). *Fallback:* content + preferences only.

**BL-12 · Weekly plan + swap** · *F4, F6, US-2, US-4 · Must · 1 pd*
Deterministic week assembly from the ranking (proposed D22), with rule re-check on every swap option. *Done when:* AC-2 and AC-4 pass.

#### Coach and weekly loop

**BL-13 · Guideline corpus + index** · *Enabler · Must · 1 pd* — 2023 guideline, WHO, DGE (E24, E1, E17). Public repo holds a fetch script and manifest until reuse terms are clear (proposed E47).

**BL-14 · Grounded chat coach** · *F7, US-5 · Must · 2.5 pd*
*As* Lena, *I want* honest, sourced answers to my questions, *so that* I stop guessing between conflicting claims. Cite-or-refuse; stop topics route to the doctor (D13). *Done when:* AC-5 passes.

**BL-15 · "Why this?" + "No source found"** · *F5, US-3 · Must · 1 pd* — *Done when:* AC-3 passes.

**BL-16 · Grounding eval** · *Enabler · Must · 1 pd* — ≥30 questions, human-rated. *Pass:* ≥95% correct source, 0 made-up facts (G3).

**BL-17 · Period tracker** · *F8, US-6 · Must · 1.5 pd*
*As* Lena, *I want* to log period, flow and cramps, *so that* today's workout gets gentler without me planning it. No fertile-day predictions (D12). *Done when:* AC-6 passes.

**BL-18 · Weekly check-in + adaptation agent** · *F9, US-7 · Must · 2 pd*
The agent picks only from rule-defined adjustments and shows "What changed and why" and "Nothing was made stricter". *Done when:* AC-7 passes.

**BL-19 · Simulated-user run** · *Enabler · Must · 1 pd* — 4 simulated weeks per persona; expected vs. actual adjustments logged. **Synthetic evidence only**, never cited as user evidence.

#### Demo, proof and delivery

**BL-20 · Streamlit demo** · *F1, F3, B8, US-9 · Must · 4 pd* — Welcome, gate, profile incl. cycle, chat home, plan, cycle, check-in, stop and error screens; facilitator controls (persona, baseline/improved, fail next, skip, reset). The prototype is the design reference.

**BL-21 · Integration + regression** · *Enabler · Must · 1.5 pd* — Demo script runs end to end for Lena and Anna, plus stop cases; regression log green.

**BL-22 · Comparison report** · *Task · Must · 1.5 pd* — Baseline vs. improved on identical cases: G1, G2 (with slices and counts), G3, loop simulation, limitations.

**BL-23 · Repo + README** · *Task · Must · 1 pd* — Setup, data scripts, notebooks, slides; no credentials, personal data or unlicensed data.

**BL-24 · Responsible-AI evidence pack** · *Task · Must · 0.5 pd* — Intended-purpose statement, data-flow diagram, provider terms, licences.

**BL-25 · Presentations** · *Task · Must · 2.5 pd* — Midpoint (end of W2) and final (end of W4), 12–15 minutes each.

#### Feature additions ([pivot brief §12](../00-pcos-pivot-brief.md))

**BL-36 · Activity log** · *F14, US-10 · Should · 2 pd* — Any movement type, minutes, how it felt; weekly minutes vs. the WHO range as information (E35, E51). Feeds the N-4 loop: "hard" → gentler next day, never stricter (D28). Includes ED-sign personas with heavy activity logs in the eval (RAI-18). *Done when:* AC-10 passes.

**BL-37 · Daily symptom log** · *F13, US-6b · Should · 0.5 pd* — Energy, cravings, mood, sleep, bloating, cramps, headache, skin, other; reuses the BL-17 chips and BL-18 rules; red-flag rules still apply. *Done when:* AC-6b passes.

**BL-35 · Article library** · *F15, US-11 · Could · 1.5 pd* — 4 articles from the corpus citing only E2, E17, E24, E35, E51; Safety lead reviews each claim before it is shown (D25). *Done when:* AC-11 passes.

**BL-38 · Manual steps** · *F16 · Could · 0.5 pd* — Number per day, gentle 7-day trend, no target line (E50, D27). · **BL-39 · Reminders** · *F17, US-12 · Could · 1 pd* — *Done when:* AC-12 passes.

**BL-48 · Symptom look-back** · *extends F13, F9 · Should · 1 pd · Team decision D31 (16 Dec 2026): part of the next prototype (pre-MVP v3) and the MVP · Issue [#48](https://github.com/Dhanyacode12/adaptive-health-coach/issues/48) (SB-036)*
*As* Lena, *I want* to see how the symptoms I logged have changed over the last few weeks, *so that* I can tell whether the plan feels like it's helping and have something concrete to bring to my doctor.
Closes the gap where feedback only flows one way today (symptom → plan change). Shown in the weekly check-in after at least 2 weeks of logs. Built from deterministic templates over her own logs, not LLM text (D22).
*Example:* "Over the last 4 weeks you logged cravings on 5 days, compared with 9 days in the 4 weeks before. Energy was 'low' on 2 days, down from 4. This summarises what you logged; it doesn't show what caused the change."
*Done when:*
- The summary compares only her own logs with her own earlier logs: no scores, no charts, no comparison with other users, no streaks or badges (D5, D28).
- Every summary carries the note "This summarises what you logged; it doesn't show what caused the change." The app never says the plan *caused* an improvement (no medical or efficacy claim; see the MDR/AI Act intended-purpose view, BL-24).
- When symptoms get worse, the wording stays neutral and supportive, with no guilt language. A red-flag pattern still triggers the existing "see your doctor" message (BL-07).
- The look-back never makes the plan stricter and never mentions weight, calories or BMI.
- In the capstone it runs on BL-19 simulated users only and is labelled as synthetic in the demo.
- Copy review: 0 strings that claim cause and effect or use progress/achievement framing.
*Risks:* the eating-disorder trigger (RAI-3) if it reads like a progress tracker; overclaiming effectiveness; meaningless output when logs are sparse. *Assumption A18:* women find a look-back at their logged symptoms useful and reassuring, not stressful. Test in interviews (card sort) and the pilot (BL-33).
*Capacity:* Must + Should already filled the 45 pd. As a Should, this item brings Must + Should to 46 pd, so the team still has to agree what moves down the cut order.

**BL-26 · Shopping list** · *F11, US-8 · Should · 0.5 pd* · **BL-27 · Comparison mode** · *F12 · Should · 1 pd* · **BL-28 · Expert review** · *Could · 0.5 pd* · **BL-29 · Comprehension test** · *Could · 1.5 pd* — only if the buffer is unused at the end of W3.

---

## Open points for the team

- [TEAM TO DECIDE] BL-49 allergen swaps (#54): MVP or pilot? Does a "buy the nut-free version" tip let a recipe pass, or show it with a warning? Who reviews the swap table?
- [TEAM TO FILL] Re-estimate the MVP in the first planning session (three-point, person-days) and replace the AI-proposed numbers.
- [TEAM TO FILL] Confirm the 75% focus factor (45 pd committable) and the cut order.
- [TEAM TO FILL] Assign names to the Data/Business lead and UX lead roles.
- [TEAM TO DECIDE] BL-48 symptom look-back is in (D31, 16 Dec), which puts Must + Should at 46 of 45 pd. Agree what moves down the cut order to make room.
