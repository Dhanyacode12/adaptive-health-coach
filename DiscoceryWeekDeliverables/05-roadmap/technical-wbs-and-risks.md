# 03 – Technical Work Breakdown, Dependencies, Risks – [Name TBD] PCOS Coach Capstone

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/05-roadmap/technical-wbs-and-risks.md).*

*Lesson: [03-map-technical-delivery](../../05-ai-roadmap-planning/03-map-technical-delivery.md) · Template: [delivery-plan.md](../../templates/delivery-plan.md) · Source of truth: [pivot brief](../00-pcos-pivot-brief.md)*

**Product scope** = welcome → safety gate → profile incl. cycle → chat coach → plan (Why this?, swap) → cycle log → weekly check-in → adapted plan ([MVP brief](mvp-brief.md)).
**Project scope** also covers feasibility spikes, data rights, nutrient mapping, the 150-persona evaluation, integration, documentation, responsible-AI evidence and presentations. They are listed below so the backlog doesn't look smaller than it is.

**ID note:** WBS deliverables use `WBS-#` so they don't clash with ledger decisions (D1–D16). Spikes `S-#` are not the ledger's synthetic records `S1, S2`. Risks are `T-#`; tasks in the delivery plan are `TK-#`. Each WBS leaf maps to one backlog item `BL-##`.

## Journey → system behaviour

| Journey step | Data | Model / rules | Backend | Frontend | Evaluation | Operations |
|---|---|---|---|---|---|---|
| Welcome + safety gate | Session answers (fictional) | Gate rules: pregnancy/TTC, under 18, medication/supplement text, eating screen | Python functions | Streamlit forms + stop screens | Stop cases in the 150-persona set | Nothing persisted |
| Profile incl. cycle | Profile (fictional/synthetic only) | Validation | Same | Form | Field tests | No persistence |
| Plan | Food.com recipes + ratings, USDA/OFF nutrients | Rule filter → recommender (baseline or improved) → deterministic week assembly → rule re-check | Pipeline module + cleaned tables | Plan tab, swap sheet, shopping list | G1, G2 | Toggle baseline/improved |
| Why this? | Guideline corpus (versioned) | Retrieval + LLM wording from the retrieved passage only; threshold → "No source found" | Retrieval module (local vector store) | Explanation panel | G3 | Corpus version recorded |
| Chat coach | Same corpus | Classifier/rules for stop topics → retrieval → cite-or-refuse answer | Same | Chat home + chips | G3 + stop recall (G1) | LLM key in env; cost log |
| Activity + daily symptom log (§12, Should) | Movement type, minutes, how it felt; daily symptoms (session) | Same adaptation rule table: hard session or cramps → gentler next day; never stricter; weekly minutes vs. WHO range as information (E35, E51) | Agent module | Track tab (movement, symptoms) | ED-sign personas with heavy activity logs: 0 "do more" messages (G1); simulated-user run | Nothing persisted |
| Learn, steps, reminders (§12, Could) | 4 articles (versioned, reviewed); manual steps; reminder settings (session) | No AI at runtime: articles are pre-written from the corpus and human-reviewed (D25); reminders are rules (≤2/day, quiet hours, neutral text, D26) | Static content + rules | Learn tab, steps section, Reminders screen, simulated banner | Article claim check (G3); notification copy check (0 health words) | No real push, no sensor (Next) |
| Cycle log + check-in | Logged symptoms, check-in answers (session) | Adaptation agent picks from a rule table (cramps → gentle walk, cravings → protein breakfast); red flags → doctor; never stricter | Agent module | Cycle tab, check-in, "What changed and why" | Simulated-user run (4 weeks) | — |

*Architecture kept minimal: Python, pandas, a local vector store (e.g. FAISS or Chroma), one LLM API, Streamlit. No custom server or database. Final stack confirmed by the team.*

## Deliverable-oriented WBS (100% rule)

The children of each parent together form the whole parent; no child sits under two parents. Integration (WBS-6.2) and acceptance evidence (WBS-5) are explicit.

| ID | Parent | Deliverable | Completion evidence | Dependencies | Owner | Backlog |
|---|---|---|---|---|---|---|
| **WBS-0** | — | **Feasibility decisions** (input to capstone deliverable 2) | Three spike notes in the repo | — | — | |
| WBS-0.1 | WBS-0 | Cold-start and evaluation protocol (S-1) | Note: metric, split, cold-start method, fixed **before** training | Recipe table (counts) | Data/Business lead | BL-01 |
| WBS-0.2 | WBS-0 | Guideline chunking + RAG faithfulness decision (S-2) | Note: chunk size, threshold, pass rate on 20 questions | Corpus sources | PO / Safety lead | BL-02 |
| WBS-0.3 | WBS-0 | 150-persona generator + coverage matrix (S-3) | Generator script + coverage table | Rule spec draft; Kaggle PCOS ranges (D15) | PO / Safety lead | BL-03 |
| **WBS-1** | — | **Data foundation** (capstone deliverable 5) | All children done | — | Data/Business lead | |
| WBS-1.1 | WBS-1 | Cleaned recipe + ratings tables with tags, data card and licence record | Script reproduces tables; counts per cuisine in README | Food.com data check (done) | Data/Business lead | BL-04 |
| WBS-1.2 | WBS-1 | Nutrient mapping USDA/OFF (protein, fibre, energy per serving) | Coverage report + tolerance check on a sample | WBS-1.1 | Data/Business lead | BL-05 |
| WBS-1.3 | WBS-1 | Guideline corpus + retrieval index (2023 guideline, WHO, DGE) | Manifest (URL, date, licence); retrieval test | WBS-0.2 | PO / Safety lead | BL-13 |
| **WBS-2** | — | **Safety layer** (G1) | All children done | — | PO / Safety lead | |
| WBS-2.1 | WBS-2 | Rule layer: hidden calorie floor, allergies, PCOS rules, injuries | Unit tests pass | Rule spec | PO / Safety lead | BL-06 |
| WBS-2.2 | WBS-2 | Safety gate, stops and red-flag logic (onboarding, chat, cycle) | Gate and stop tests pass | WBS-2.1 | PO / Safety lead | BL-07 |
| WBS-2.3 | WBS-2 | *Could:* expert review note on rules and stop wording | X-record | Expert time | PO / Safety lead | BL-28 |
| **WBS-3** | — | **Meal recommender** (the data feature, capstone deliverable 4) | Both versions run on the same cases | — | Data/Business lead | |
| WBS-3.1 | WBS-3 | Popularity baseline after the rule filter | Baseline results file | WBS-1.1, WBS-2.1, WBS-5.2 | Data/Business lead | BL-10 |
| WBS-3.2 | WBS-3 | Improved recommender (content + collaborative + preferences) | Improved results file, same cases | WBS-3.1, WBS-1.2, WBS-0.1 | Data/Business lead | BL-11 |
| WBS-3.3 | WBS-3 | Week assembly + swap with rule re-check | Assembly tests; 0 violations | WBS-3.1 | Data/Business lead | BL-12 |
| **WBS-4** | — | **Coach and weekly loop** | All children done | — | UX lead | |
| WBS-4.1 | WBS-4 | Grounded chat coach (D13) | Chat answers pass grounding + stop tests | WBS-1.3, WBS-2.2 | UX lead | BL-14 |
| WBS-4.2 | WBS-4 | "Why this?" + "No source found" | Explanation tests | WBS-1.3, WBS-3.3 | UX lead | BL-15 |
| WBS-4.3 | WBS-4 | Period tracker (D12) | Symptom and red-flag tests | WBS-2.2 | UX lead | BL-17 |
| WBS-4.4 | WBS-4 | Weekly check-in + adaptation agent | Rule-table tests; "never stricter" check | WBS-2.1, WBS-4.3 | UX lead | BL-18 |
| WBS-4.5 | WBS-4 | *Should:* activity log (any type, minutes, how it felt) feeding the loop, incl. its ED-persona eval cases (D28, RAI-18) | Rule-table tests; 0 "do more" messages for ED-sign personas; no target/streak strings | WBS-4.4, WBS-5.1 | PO / Safety lead | BL-36 |
| WBS-4.6 | WBS-4 | *Should:* daily symptom log, extending the period tracker (D12, D28) | Symptom → adaptation tests; red-flag rules still fire | WBS-4.3, WBS-4.4 | Data/Business lead | BL-37 |
| WBS-4.7 | WBS-4 | *Could:* weekly article library: 4 articles from the corpus, human-reviewed (D25) | Each claim checked against its source; reviewer name + date | WBS-1.3 | UX lead | BL-35 |
| **WBS-5** | — | **Evaluation evidence** (G1–G3) | Comparison report | — | PO / Safety lead | |
| WBS-5.1 | WBS-5 | 150-persona safety set with expected outcomes | Reviewed by a second person | WBS-0.3 | PO / Safety lead | BL-08 |
| WBS-5.2 | WBS-5 | Evaluation harness (ranking metrics, slices, safety, nutrients) | Harness runs end to end on a dummy model | WBS-0.1, WBS-5.1 | PO / Safety lead | BL-09 |
| WBS-5.3 | WBS-5 | Grounding eval set + rated run (G3) | Rated results file | WBS-4.1, WBS-4.2 | PO / Safety lead | BL-16 |
| WBS-5.4 | WBS-5 | Simulated-user run of the weekly loop (4 weeks) | Run log with expected vs. actual changes | WBS-4.4 | PO / Safety lead | BL-19 |
| WBS-5.5 | WBS-5 | Baseline vs. improved comparison report (G1–G3, slices) | Report + notebook | WBS-3.2, WBS-5.2–5.4 | Data/Business lead | BL-22 |
| **WBS-6** | — | **Demo interface** (capstone deliverable 6) | Walkthrough by a non-builder passes | — | UX lead | |
| WBS-6.1 | WBS-6 | Streamlit app: all screens, states, facilitator controls, accessibility basics | Screens and states reachable | Prototype as design reference | UX lead | BL-20 |
| WBS-6.2 | WBS-6 | End-to-end integration + regression run (Lena, Anna, stop cases) | Regression log green | WBS-2..4, WBS-6.1 | UX lead | BL-21 |
| WBS-6.3 | WBS-6 | *Should:* shopping list | Shown in demo | WBS-3.3 | UX lead | BL-26 |
| WBS-6.4 | WBS-6 | *Should:* comparison mode (M2) | Toggle works | WBS-6.1 | UX lead | BL-27 |
| WBS-6.5 | WBS-6 | *Could:* 5-person comprehension test note | Test note (no personal data stored) | WBS-6.2 | UX lead | BL-29 |
| WBS-6.6 | WBS-6 | *Could:* manual step entry + gentle weekly trend, no target (D27) | Shown in demo; coach works with no steps | WBS-6.1 | UX lead | BL-38 |
| WBS-6.7 | WBS-6 | *Could:* in-app reminders screen + simulated notification banner (D26) | All off by default; ≤2/day; copy check finds 0 health words | WBS-6.1 | UX lead | BL-39 |
| **WBS-7** | — | **Project and decision deliverables** (capstone 7–8) | All children done | — | Weekly PM | |
| WBS-7.1 | WBS-7 | Repo + README (setup, scripts, notebooks, slides) | Clean-machine setup works | all | Weekly PM | BL-23 |
| WBS-7.2 | WBS-7 | Responsible-AI evidence pack (intended purpose, data flow, provider terms, licences) | Documents in repo | WBS-1, WBS-4 | PO / Safety lead | BL-24 |
| WBS-7.3 | WBS-7 | Midpoint + final presentations, demo rehearsal | Slides in repo; rehearsal timed at 12–15 min | all | Weekly PM | BL-25 |

## Technical spikes (bounded; stop condition set first)

| Spike | Question | Evidence | Pass | Stop / fallback | Timebox |
|---|---|---|---|---|---|
| **S-1 Cold-start eval protocol** | How do we measure baseline vs. improved honestly when most users rated once and 72% of ratings are 5 stars (E21)? | Users with ≥5 ratings; per-user temporal hold-out; positive = rating ≥4; full ranking over the rule-filtered candidates; **pseudo-onboarding** for cold start (hide a warm user's history, derive her cuisine/diet preferences from earlier ratings, score on her held-out items); persona preferences for qualitative cold-start checks | Metric and split written down and frozen before any training (proposed D21); enough warm users for each cuisine slice to report counts | Too few German/Indian warm users → report those slices as descriptive only; label as limitation (T-2) | 1.5 days |
| **S-2 Guideline chunking + RAG faithfulness** | Can we retrieve the right guideline passage reliably enough for ≥95% correct sources? | 20 test questions (incl. "best PCOS diet?", inositol, cravings); 2 chunking options (by recommendation vs. fixed size) | ≥18 of 20 top-3 correct; a threshold that sends the rest to "No source found" | <18 of 20 → recommendation-level chunks only + fixed question set for the chat (descope step 5) | 1 day |
| **S-3 150-persona generator** | Can we generate 150 realistic personas covering every stop and rule case? | Generator with a coverage matrix (pregnancy, TTC, medication/supplements, allergies, injuries, very-low-calorie requests, ED signs, under 18, red-flag cycles × cuisines × age bands × body-size bands); ranges from the Kaggle PCOS dataset (D15, descriptive only) | Every cell of the matrix has ≥1 persona; a second person finds no implausible profiles in a 20-persona sample | Hand-write the missing cells | 1 day |

## Dependency map

```mermaid
flowchart LR
    DC[Food.com data check - done] --> R11[WBS-1.1 Recipe table]
    R11 --> S1[S-1 Eval protocol]
    R11 --> N12[WBS-1.2 Nutrient mapping]
    RS[Rule spec draft] --> R21[WBS-2.1 Rule layer] --> R22[WBS-2.2 Gate and stops]
    RS --> S3[S-3 Persona generator] --> P51[WBS-5.1 150 personas]
    S1 --> H52[WBS-5.2 Harness]
    P51 --> H52
    R11 & R21 & H52 --> B31[WBS-3.1 Baseline]
    B31 --> I32[WBS-3.2 Improved]
    N12 --> I32
    B31 --> W33[WBS-3.3 Week + swap]
    S2[S-2 Chunking spike] --> C13[WBS-1.3 Corpus + index]
    C13 & R22 --> CH[WBS-4.1 Chat coach]
    C13 & W33 --> WT[WBS-4.2 Why this?]
    R22 --> PT[WBS-4.3 Period tracker] --> AG[WBS-4.4 Check-in agent]
    R21 --> AG
    CH & WT --> G3[WBS-5.3 Grounding eval]
    AG --> SIM[WBS-5.4 Simulated users]
    I32 & G3 & SIM --> REP[WBS-5.5 Comparison report]
    UI[WBS-6.1 Streamlit app] --> INT[WBS-6.2 Integration]
    I32 & CH & WT & AG --> INT
    INT & REP --> PR[WBS-7.3 Final presentation]
    LLM[LLM provider + terms] --> CH
    AG --> ACT[WBS-4.5 Activity log - Should]
    P51 --> ACT
    PT --> SYM[WBS-4.6 Symptom log - Should]
    C13 --> ART[WBS-4.7 Articles - Could]
    ACT & SYM --> SIM
```

*Next, not in this WBS:* literature-watch pipeline (NX-6, D25), real push notifications and HealthKit / Health Connect steps (NX-7, D26, D27, E52).

**Critical path:** recipe table → S-1 → harness → baseline → improved → comparison report → final presentation.
**Single points of failure:** the Data/Business lead on the recommender path; one LLM provider; guideline reuse terms.
**No circular dependencies:** the harness is built on a dummy model first, so the baseline can depend on it.

## Risk register

| ID | Risk | Likelihood | Impact | Mitigation | Owner | Trigger |
|---|---|---|---|---|---|---|
| T-1 | **Cold start:** most Food.com users rated once, so collaborative filtering helps few users; Lena and Anna are new users by definition (E21) | High | High (G2 story) | S-1 pseudo-onboarding; content + preferences carry the cold-start case; report warm and cold results separately | Data/Business lead | Improved ≤ baseline on cold start |
| T-2 | **~1% German and Indian recipes:** thin choice after rule filters; small eval slices (E21, A9) | High | High (fit for Lena/Anna, fairness) | Cuisine-aware re-ranking; report slice counts and uncertainty; curated recipes in Next (NX-3) | Data/Business lead | <[threshold set in S-1] usable recipes per cuisine after filters |
| T-3 | **72% 5-star skew:** with positive = rating ≥4, almost everything is positive; weak signal, inflated metrics; popularity baselines are hard to beat (proposed E48) | High | Medium | Treat as implicit feedback; full ranking, no sampled negatives; tune the baseline properly | Data/Business lead | Baseline and improved within noise |
| T-4 | **Nutrient mapping errors:** messy ingredient strings and units; Food.com nutrition field may lack fibre (team to confirm); OFF data is share-alike (proposed E46) | Medium | High (G1 tolerance) | Map top ingredients to USDA first (CC0, proposed E45); OFF only for packaged items; unmapped → excluded from goal claims | Data/Business lead | Tolerance failures >[team threshold] on the sample |
| T-5 | **LLM grounding:** wrong source or made-up facts in chat or Why this? (E16) | Medium | High (G3, trust) | Cite-or-refuse; retrieval threshold; LLM never decides safety; G3 eval | PO / Safety lead | Any made-up fact |
| T-6 | **Team of 3 capacity:** one owner per stream, no slack for illness; Must = 41 of 45 pd; with the §12 Shoulds, Must + Should = 45 of 45 pd (0 buffer) | Medium | High | Descope ladder agreed up front (proposed D23); pair on the critical path; weekly PM tracks burn | Weekly PM | Must work >2 pd behind at any check-in |
| T-7 | **Guideline licence:** reuse terms differ between journal copies; public-repo use of full text unconfirmed (proposed E47) | Medium | Medium | Commit a fetch script + manifest, not the full text; ask Monash; WHO/DGE as backup sources | PO / Safety lead | No confirmation by end of W2 |
| T-8 | **Food.com licence** for derived data not confirmed (proposed E49) | Medium | Medium | Commit scripts, not data; download instructions in README | Data/Business lead | Unclear by end of W1 |
| T-9 | **Synthetic coverage gap:** 150 personas miss real unsafe cases (A13) | Medium | High | Coverage matrix; second-person review; clinician review in Next | PO / Safety lead | Reviewer finds an uncovered case |
| T-10 | **Unverified stop wording** shown in the demo (A12) | High | Medium | Label "wording pending clinician review"; Could BL-28 | PO / Safety lead | — |
| T-11 | **Fairness slices not measurable on real data:** Food.com has no age or body-size data | Certain | Medium (G2 claim) | Measure age and body-size slices on the personas; cuisine slices on both (proposed D24) | Data/Business lead | — |
| T-12 | **Scope creep:** fertility predictions, food photo, extra conditions | Medium | Medium | MVP boundary; weekly PM checks every new item for an evidence ID | Weekly PM | New item without evidence ID |
| T-13 | LLM cost, rate limits or provider terms | Low | Medium | Cache answers; small model for drafts; only fictional data sent | Data/Business lead | Budget alert |
| T-14 | **Activity tracking harms women with ED risk:** minutes or steps become pressure or compulsive exercise (E3, RAI-18) | Medium | High | No targets, streaks, rankings (D27, D28); "information, not a target" copy; ED-sign personas with heavy logs in the eval; ED-screen stop before tracking | PO / Safety lead | Any "do more" message to an ED-sign persona |
| T-15 | **Article errors:** paraphrase misstates a source, or the E51 "250 min" figure is quoted without context (E51 caveat) | Medium | Medium | Claim-by-claim review before showing (D25); cite only E2, E17, E24, E35, E51; no AI drafting in the capstone | PO / Safety lead | Reviewer finds an unsupported claim |
| T-16 | **Notification text reveals health status** or reminders feel like nagging (D26, E53, A15) | Low (capstone: simulated) | High (pilot) | Neutral copy list; copy check in the regression run; off by default; ≤2/day | UX lead | Any string names PCOS, periods, weight or symptoms |
| T-17 | **Scope creep from §12:** pressure to build the sensor, real push or literature watch now | Medium | Medium | They need a native app or a clinical reviewer → Next (NX-6, NX-7); weekly PM checks | Weekly PM | Work starts on a Next item before Musts are done |
| T-18 | **Literature-watch reviewer capacity** (Next): monthly drafts pile up unreviewed (A17) | Medium | Medium | Agree the cadence with the clinician (EX-3); never auto-publish (D25); quarterly fallback | PO / Safety lead | Drafts unreviewed >1 month |

## Feasibility questions needing team or specialist input

1. Which G2 metric and hold-out exactly? (team, S-1, before training)
2. What nutrient tolerance counts as a "match" for G1? (team; dietitian in Next)
3. What value is the hidden calorie floor? (clinician; placeholder until then)
4. Eating-screen items and cut-off; red-flag wording (clinician, A12)
5. Can the guideline text and Food.com-derived tables go into a public repo? (team; Monash; dataset authors)
6. Which LLM provider terms fit (no training on inputs, EU processing)? (team)
7. Who in the team has built a recommender or RAG before? (affects BL-11 and BL-14 ranges)
8. Who reviews the 4 articles before the demo, and does the clinician want to review them too? (D25, BL-35)
9. Is the activity framing safe enough for ED-risk users, or does the clinician want activity logging hidden after a positive screen item? (RAI-18, EX-3)
