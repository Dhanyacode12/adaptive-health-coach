# 03 – Opportunity Portfolio and Experiments – [Name TBD] PCOS Coach

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/02-discovery/opportunity-portfolio.md).*

*Lesson: [03-generate-and-test-opportunities](../../02-ai-product-discovery/03-generate-and-test-opportunities.md) · IDs → [evidence-ledger.md](../evidence-ledger.md) · Opportunity IDs as in [pivot brief §4](../00-pcos-pivot-brief.md)*

## 1. Opportunity questions (no solution inside)

- **HMW-1 (P-A Lena):** How might we help a woman newly diagnosed with PCOS know what is sensible for *her*, without searching conflicting sources, while keeping her doctor as the authority?
- **HMW-2 (P-B Anna):** How might we help a woman with PCOS adapt the meals her family already eats, without cooking twice or giving up her food culture?
- **HMW-3 (P-C Mia):** How might we help a woman with PCOS keep going through symptom days and restart after a lapse, without guilt, calorie focus or harmful restriction?

## 2. Mechanisms generated (generation first, evaluation below)

| ID | Category | Mechanism | Who does the work | Key assumption | Failure mode |
|---|---|---|---|---|---|
| M0 | Current alternative | Google, Instagram/TikTok, ChatGPT, period apps (Clue, Flo), PCOS apps (E13), gynaecologist leaflet | User alone | Already "good enough" | Conflicting advice (E2), personalisation errors (E16), dropout (E14) |
| M1 | Guidance (simpler) | **Guideline Q&A chat only:** RAG answers with a source, no plan | AI + guideline corpus | Information is the gap | Women know what to eat but still can't fit it into life |
| M2 | Rules-based (simpler) | **Static PCOS plan library:** dietitian-written plans chosen by rules, no adaptation | Rules + content team | Fit > adaptation | Can't handle symptom days or real life; content goes stale |
| M3 | AI-augmented (**selected**, D4) | **Adaptive AI coach:** recommender + rules → weekly plan; chat (RAG); check-in + symptom log → adapt → explain with a source | AI + rules; user decides | A1, A2, A3, A7, A9, A10 | Ungrounded answers, check-in fatigue, cuisine gap (E21) |
| M4 | Hybrid human + AI | M3 + monthly dietitian check-in | AI drafts; dietitian coaches | Human contact affordable | Cost; dietitian capacity |
| M5 | Workflow redesign | **Cycle & symptom log + doctor-visit summary**, no coaching | User + gynaecologist | Doctor visit motivates | Doctor ignores it; overlaps period apps (E31 *(proposed)*) |
| M6 | Social redesign | **Moderated peer community** | Peers + moderators | Peer support sustains change | **Rejected for now:** moderation and misinformation risk (pivot brief §4) |

*M1–M6 change **how** value is created. Different chat or plan UIs would not count as separate mechanisms.* M5 is folded into M3 as the period tracker (pivot brief §4); the doctor-visit summary stays a candidate.

**Feature additions folded into M3 (14 Dec 2026, [pivot brief §12](../00-pcos-pivot-brief.md)).** These are features of M3, not new mechanisms:

| Feature | What it adds to M3 | Overlap with other mechanisms | Assumption |
|---|---|---|---|
| A-1 Weekly article + Learn library | Explains the "why" behind the plan with sources (E2, E17, E24, E35, E51) | **≈ M1-lite:** guideline information without a plan. Read rate is an early signal for the M1 fallback. | A14 |
| A-2 Literature-watch updates (Next) | Keeps articles current; AI drafts, a human approves (D25) | Content upkeep, like M2's "content goes stale" failure mode | A17 |
| A-3 Step count (manual now, phone sensor Next) | Gentle weekly trend, no target (E50, D27) | — | A16 |
| A-4 Activity log | Any movement counts (E51); feeds the weekly loop (D28) | — | A16 |
| A-5 Daily symptom log | More signals for symptom-based adaptation (D12) | **Overlaps M5** (cycle & symptom log); still no doctor-visit summary | A10 |
| A-6 Reminders + notifications | Prompts for check-in, logging, article, own appointments; neutral text (D26) | Addresses the adherence failure mode (E14) | A15 |

## 3. Opportunity portfolio (matches the ledger)

| Opportunity | User and job | Mechanism | Evidence IDs | Key assumption | Simpler alternative | Cheapest useful test |
|---|---|---|---|---|---|---|
| M0 Current alternatives | All personas: make progress today | Self-directed search, apps, doctor | E2, E13, E14, E16, E31 *(proposed)* | Good enough | — | EX-1: what is missing today? |
| M1 Guideline Q&A chat | P-A: "Is there a best PCOS diet? Should I quit carbs?" | RAG chat, no plan | E2, E16, E24 | Information is the gap | Guideline patient leaflet | EX-1: what do they search for? |
| M2 Static PCOS plan library | All: "tell me what fits me" | Rules choose dietitian-written plans | E2, E17 | Fit > adaptation | M0 | EX-2: comparison mode in the same prototype |
| **M3 Adaptive AI coach** (selected) | All: "tell me what fits me and keep adjusting it" | Recommender + rules → plan; chat (RAG); check-in + symptom, activity and step log → adapt → explain; weekly article; opt-in reminders (§12) | E2, E14, E16, E17, E19, E21, E24, E35, E50, E51 | A1, A2, A3, A7, A9, A10, A14, A15, A16 | M2 static library | EX-1 interviews + EX-2 prototype comparison |
| M4 Hybrid with dietitian | P-C: accountability | M3 + monthly dietitian check-in | E15 | Human contact affordable | M2 + dietitian | EX-3: ask the expert about effort per user |
| M5 Cycle & symptom log + doctor summary | "Prepare for my gynaecologist" | Log → summary PDF | E11, E19 | Doctor visit motivates | Existing period app | EX-1 question 10 |
| M6 Peer community | P-C: not alone | Moderated forum | None | Peer support sustains change | Existing online groups | Not tested (rejected for now) |

## 4. Compare existing and proposed options

| Option | User value | Supporting evidence | Feasibility (4 weeks) | Risk | Differentiation | Test |
|---|---|---|---|---|---|---|
| **M0 Current** | Free, familiar | E13, E16, E31 *(proposed)* | — | Unproven diets; personalisation errors (E16); dropout (E14) | — | EX-1 |
| **M1 Q&A chat (simpler)** | Trustworthy answers with a source | E2, E24 | High | Hallucinated sources; still no plan | Guideline-grounded vs. ChatGPT (E16) | EX-1 |
| **M2 Static library (simpler)** | Plan that fits PCOS and cuisine, safe by construction | E2, E17 | High: content + rules | Low | Culture-aware content | EX-2 comparison mode |
| **M3 Adaptive AI coach** | Fit + adapts to symptoms and check-ins + explains why | A1, A3, A10 untested; E15 says app-only effects fade | Medium | Ungrounded output, ED harm (E3), cuisine gap (E21), MDR (E9) | PCOS guideline + symptom-aware + culture + sourced explanations (to test) | EX-1 + EX-2 |
| **M4 Hybrid** | Adds human accountability | E15 | Low for capstone (needs a dietitian) | Cost | Similar to clinician/dietitian-led PCOS apps (E13) | EX-3 |

**Competitor snapshot (store listings, checked Dec 2026; not independent reviews):** Allara (clinician-led), Cysterhood (dietitian-led coaching), Briom, PCOS Polly, Ovara, mostly US and paid (E13). Clue and Flo log periods and symptoms and predict cycles and fertile windows; neither is a contraception method; Clue lists PCOS symptom tracking (E31 *(proposed)*). **Gap (inference only):** we found no app that combines the 2023 guideline, symptom-aware weekly plans, German/Indian home cooking and sourced explanations. A fuller scan is needed before claiming this in the pitch.

## 5. Experiment cards

| Element | EX-1 Problem interviews | EX-2 Prototype comparison: M3 vs. M2 | EX-3 Clinician/dietitian review |
|---|---|---|---|
| Assumption | A1 (lack of fit is a main barrier); A10 (women log symptoms); A8 (automation is enough) | A3 (why + source → trust); A11 (chat as main screen); symptom adaptation is understood | Safe PCOS rules exist; red-flag triggers and wording are right (A12); screening items are suitable; persona set covers unsafe cases (A13) |
| Riskiest consequence | We build a plan tool for an information, time or accountability problem | Chat, RAG and adaptation add cost without value | Unsafe advice; missed red flags; ED harm (E3) |
| Method | 6–8 past-behaviour interviews using the [script](experience-map-personas.md#5-problem-interview-script-ex-1-20-min-women-18-with-pcos) | Task-based test, within subjects: same participant uses M3 and the M2 comparison mode (static plan, no Why, no adaptation, no chat); order alternated | 60-min structured review of the draft rule list, safety stops, red flags (A12), placeholder eating-screening items and the 150-persona list |
| Sample / data | Women 18+ with PCOS (real participants coded P1, P2…) | Same participants, after the interview part | Our clinician/dietitian contact [TEAM TO FILL: name/role] (X-records) |
| Threshold | **Continue M3** if ≥ half name fit (cuisine, diet, budget, time) as a main reason for stopping. **Reframe to M1/M5** if < half name fit. **Drop symptom adaptation** if most don't log symptoms and wouldn't start. **Watch M4** if most name a person as what kept them going. | **Keep Why/adaptation** if most participants can explain why a meal fits them and what changed after a symptom log, and prefer M3. **Fall back to M2** if explanations and changes are ignored or misread. | **Keep** rules and stops the expert approves; **change** wording they reject; **stop** if the expert judges safe PCOS lifestyle advice impossible without individual assessment. |
| Limitation | Small, network-based sample; no prevalence | Stated preference ≠ behaviour over weeks (H3 untested); simulated AI | One expert's view; not a regulatory opinion |

## 6. Recommendation

**Prototype M3 (adaptive AI coach: chat + plan + cycle log)** with **M2 built in as comparison mode** (D4). EX-1 interviews run **before** the prototype task in each session; EX-3 runs in parallel before any real participant sees the safety gate.

- **Simpler alternative kept:** M2 is a complete fallback product; M1 is the fallback if information, not fit, is the gap.
- **Watch list:** M4 (human support, E15), M5 doctor-visit summary.
- **Feature additions (§12):** folded into M3 (table in §2). The Learn library is a light version of M1; the daily symptom log overlaps M5. If articles are read far more than plans are used, revisit the M1 fallback.
- **Rejected for now:** M6 peer community.
