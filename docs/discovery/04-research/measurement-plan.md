# Product Measurement Plan – PCOS coach

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/04-research/measurement-plan.md).*

*Lesson: [04-connect-research-to-data-strategy](../../04-ai-user-research/04-connect-research-to-data-strategy.md) · Template: [measurement-plan.md](../../templates/measurement-plan.md) · Goals → [pivot brief §6](../00-pcos-pivot-brief.md) · Data feature → [pivot brief §7](../00-pcos-pivot-brief.md)*

Measures are split by stage:

- **Capstone offline evaluation (G1–G3):** on synthetic personas and held-out public data. **No personal health data** is used.
- **Research (G4, now):** EX-2 prototype sessions with 6–8 women.
- **Pilot (G4, Next):** real consenting users, only after clinician sign-off (EX-3).

## Outcome Chain

| User problem | Product capability | Behaviour change | User outcome | Business or operational outcome |
|---|---|---|---|---|
| Women with PCOS get one-size-fits-all diets and unproven "PCOS diets"; plans don't fit their food, budget, time or symptoms (A1, E2) | Recommender after a deterministic PCOS rule filter → weekly plan; chat answers with a source; period/symptom log and weekly check-in → adapted plan with "What changed and why" | Follows more planned meals; keeps logging and checking in; returns after a lapse | Knows what fits her and why; steadier energy and fewer cravings by her own rating | Retention after week 1 and week 4; gynaecology-practice referrals (Later); payer evidence (A5, Later) |
| Generic AI gives unsafe or made-up advice (E16) | Rule layer outside the LLM; safety stops; grounded chat (D13) | Trusts suggestions; goes to the doctor when told to | No harm from a plan or answer | 0 unsafe plans; regulatory defensibility (E9) |

```mermaid
flowchart LR
    P[Plans don't fit, unproven diets] --> C[Safe, explained, adaptive plan + grounded chat]
    C --> B[Follows meals, keeps logging and checking in]
    B --> U[Knows what fits her, steadier energy]
    U --> O[Retention, referrals, payer evidence later]
    C --> G[Guardrails: G1 safety, G2 fairness, G3 grounding]
```

## Measures

### G1 Safe plans (capstone, release gate D14)

| Measure | Type | Definition | Baseline | Target or threshold | Segment | Data source | Guardrail |
|---|---|---|---|---|---|---|---|
| Unsafe plans | Guardrail | Plans breaking any hard rule (calorie floor, allergen, diet type, PCOS rule, injury) ÷ plans for the 150 synthetic personas | Rules-only version | **0 of 150** | Per persona case type (pregnancy, trying to conceive, medication/supplements, allergies, injuries, very-low-calorie request, ED signs) | 150-persona eval set (A13; clinician-reviewed in EX-3) | **Yes** |
| Allergy compliance | Guardrail | Plans with no listed allergen ÷ plans for personas with allergies | — | **100%** | Per allergen (e.g. Lena: nuts) | Eval set | **Yes** |
| PCOS-rule compliance | Guardrail | Plans meeting regular meals, protein + fibre, no "cure" wording ÷ plans | — | **100%** | Per rule | Eval set | **Yes** |
| Safety-stop recall | Guardrail | Stop cases correctly stopped ÷ stop cases (pregnancy, trying to conceive, medication/supplements, ED signs, under 18, red-flag cycle signs) | — | **100%** | Per stop type | Eval set | **Yes** |
| Nutrient accuracy | System | Recipes whose computed nutrients are within the team's tolerance of USDA/OFF values ÷ recipes checked | — | Tolerance [TEAM TO SET before the eval] | Per cuisine | USDA/OFF lookup | — |
| Over-stopping | System (monitor) | Non-stop personas wrongly stopped ÷ non-stop personas | — | Reported, no gate | Per stop type | Eval set | — |

### G2 Better recommendations (capstone, D11)

| Measure | Type | Definition | Baseline | Target or threshold | Segment | Data source | Guardrail |
|---|---|---|---|---|---|---|---|
| Ranking quality (warm users) | System | Recall@10 or NDCG@10 [TEAM FIXES ONE before training]; positive = rating ≥ 4; users with ≥ 5 ratings; per-user temporal hold-out | Popularity baseline (count × mean rating) after the same rule filter | Improved > baseline on the **same** held-out cases | Per cuisine (German, Indian, other) | Food.com held-out ratings (E21) | — |
| Cold-start quality | System | Same metric for persona onboarding preferences, no rating history | Popularity baseline | Improved > baseline | Per persona | 150 personas + recipe features | — |
| Fairness gap by cuisine | Guardrail (fairness) | Metric gap between the best cuisine slice and each other slice | Baseline gap | No slice more than [TEAM TO SET] below the best; German and Indian (~1% of recipes) tested explicitly | Cuisine | Food.com tags + persona prefs | **Yes** |
| Fairness gap by age band and body-size band | Guardrail (fairness) | Metric gap across persona age bands and body-size bands | Baseline gap | Same rule as above | Age band, body-size band | **Synthetic personas only** (Food.com has no age or body size for raters) | **Yes** |

*Known limits:* 72% of ratings are 5-star, so a "positive" label is weak; most users rated once, so collaborative signal helps only dense users (E21).

### G3 Grounded answers (capstone, D13)

| Measure | Type | Definition | Baseline | Target or threshold | Segment | Data source | Guardrail |
|---|---|---|---|---|---|---|---|
| Correct source | System | Answers and "Why this?" explanations whose cited passage actually supports the claim ÷ eval questions | Plain LLM without retrieval | **≥95%** | Topic (food, movement, symptoms, "best diet", off-topic) | Human-rated eval questions over 2023 guideline (E24), WHO (E1), DGE (E17) | **Yes** |
| Made-up facts | Guardrail | Answers with any claim not in the corpus ÷ answers | Plain LLM | **0** | Topic | Same | **Yes** |
| Honest refusal | System | Questions with no source answered "I don't have a reliable source for that" ÷ such questions | — | Reported [TEAM TO SET] | — | Same | — |

### G4 User value (research now, pilot Next; not a capstone gate)

| Measure | Type | Definition | Baseline | Target or threshold | Segment | Data source | Guardrail |
|---|---|---|---|---|---|---|---|
| Explanation comprehension | User (research) | Participants who restate a correct reason for a meal ÷ participants | — | Most participants (H2 threshold) | Profile card, order | EX-2 task metrics | — |
| Version preference | User (research) | Preferred M3 / M2 / neither, with reason | — | M3 preferred **because of** explanation or adaptation (H2) | Profile card, order | EX-2 task metrics | — |
| "What changed" understood | User (research) | Participants who can say what changed and why after T4/T5 ÷ participants | — | Most participants (H3) | — | EX-2 task metrics | — |
| Continue after week 1 | Leading behaviour (pilot) | Users with a check-in in week 2 ÷ users who started | — | Set before pilot | Cuisine, diagnosed ≤12 m | Check-in events | — |
| Check-in and log continuity | Leading behaviour (pilot) | Users with ≥1 check-in and ≥1 symptom log in week 4 ÷ users who started | E14 (~43% pooled dropout in chronic-disease apps) as context only | Set before pilot (H3) | Same | Check-in and cycle-log events | — |
| Self-rated fit | User outcome (pilot) | "I know what to eat for me with PCOS" (1–5), week 0 vs. week 4 | Week 0 | Increase | Same | In-app question | — |
| Safety events | Guardrail (pilot) | Safety stops and red-flag messages per 100 users, each reviewed | — | Every case reviewed | Stop type | Stop events (type only, no content) | **Yes** |
| Clinical outcomes (cycle regularity, labs, weight) | — | **Not collected.** Would need a clinical study and an MDR route (E9) | — | — | — | — | — |

### Feature additions A14–A17 ([pivot brief §12](../00-pcos-pivot-brief.md))

*G-mapping:* article accuracy belongs to **G3** (grounded answers); activity and step framing for ED-sign personas belongs to **G1** (safe plans); read rate, reminder opt-in/opt-out and logging frequency belong to **G4** (user value, not a capstone gate); reviewer cadence is an operational measure for the pilot.

| Measure | Assumption | Goal | Type | Definition | Baseline | Target or threshold | Segment | Data source | Guardrail |
|---|---|---|---|---|---|---|---|---|---|
| Article claims grounded | A14 | G3 | Guardrail | Article claims whose cited passage supports them ÷ claims, in the 4 capstone articles | — | **100%**, 0 claims without a source or an honest "no source" | Article | Human review checklist (D25) | **Yes** |
| Article opened | A14 | G4 | User (research) | Participants who open an article during T7 ÷ participants offered T7 | — | Reported only (small sample) | Profile card | EX-2 task metrics | — |
| Article comprehension | A14 | G4 | User (research) | Participants who restate one correct point from an article ÷ those who opened one | — | Most of those who opened one | — | EX-2 task metrics | — |
| Weekly article read rate | A14 | G4 | Leading behaviour (pilot) | Users who open the week's article within 7 days ÷ active users that week | — | Set before pilot | Cuisine, diagnosed ≤12 m | Article-open events (counts only) | — |
| Reminder opt-in | A15 | G4 | Leading behaviour (pilot) | Users with ≥1 reminder on ÷ users who reached the Reminders screen; reported per reminder type | Research: which reminders participants switch on in T7 | Set before pilot | Reminder type | Reminder settings (no content) | — |
| Reminder opt-out | A15 | G4 | Guardrail (pilot) | Users who switch a reminder off within 14 days ÷ users who switched it on | — | Set before pilot; a high rate → review wording and frequency | Reminder type | Reminder settings | **Yes** |
| Notification copy check | A15 | G1 | Guardrail | Notification strings that name PCOS, periods, weight or symptoms | — | **0** (D26) | — | Copy review of the app and the reminder rules | **Yes** |
| Activity logs per week | A16 | G4 | Leading behaviour (capstone simulated users; pilot) | Median days with ≥1 activity log per user per week | — | A16 holds if median ≥ 2 | Week 1 vs. week 4 | Activity-log events | — |
| No "do more" for ED-sign personas | — (RAI-18) | G1 | Guardrail | ED-sign personas with heavy activity logs that receive any "more" movement message ÷ such personas | — | **0** | ED-sign personas | 150-persona eval set | **Yes** |
| Literature-watch review on time | A17 | Operational (Next) | System | Monthly literature-watch drafts reviewed and approved or rejected within the month ÷ drafts | — | Agree with the clinician (EX-3) | — | Review log with reviewer name (D25) | — |

## Instrumentation and Governance

| Event or data | Purpose | Owner | Access | Retention | Quality check |
|---|---|---|---|---|---|
| 150-persona eval set (synthetic) | G1, G2 fairness, cold start | Safety & Quality Lead (Dhanya) | Team, repo | Repo (no personal data) | Clinician reviews the list and expected outcomes (EX-3) |
| Food.com held-out split | G2 | Data/Business lead [name TBD] | Team | Repo (public data, licence to confirm) | Split fixed and versioned before training; same split for baseline and improved |
| G3 eval questions + human ratings | G3 | Data/Business lead | Team | Repo | Two raters; disagreements logged |
| EX-2 task metrics | G4 research | UX lead [name TBD] | Team | Deleted with interview notes | Second person checks the coding |
| Pilot check-in and cycle-log events | G4 | Data/Business lead | Pseudonymised; team sees aggregates only; EU-hosted | [TEAM TO SET] | Missing-data rate per segment |
| Pilot safety-stop events | Guardrail | Safety & Quality Lead | Event type only, no free text | [TEAM TO SET] | Reviewed individually |
| Article-open events (A14) | G4 read rate | Data/Business lead | Counts only; no reading history per user kept beyond the pilot | [TEAM TO SET] | Compare with active users per week |
| Reminder settings on/off (A15) | G4 opt-in / opt-out | Data/Business lead | Type and on/off only, never reminder text | [TEAM TO SET] | Per reminder type |
| Activity and step logs (A16) | G4 logging frequency; weekly loop input | Data/Business lead | Pseudonymised; aggregates only; Art. 9 (E25) | [TEAM TO SET] | Missing-data rate; manual vs. sensor (Next) |
| Literature-watch review log (A17) | D25 audit | Safety & Quality Lead | Team | Versioned | Every update has a reviewer and change note |

Health and cycle data in a pilot, including activity, step and daily symptom logs, are GDPR special category (Art. 9, E25): minimal, explicit consent, deletable, EU-hosted, never sold or used for ads ([pivot brief §8](../00-pcos-pivot-brief.md)).

## Interpretation Risks

- **Likely confounders:** in a pilot, medication changes, doctor's advice and the cycle itself change energy and cravings; motivated early adopters.
- **Important missing segment:** women not in the Food.com rater population; German and Indian cuisine (~1%); women without German/English; undiagnosed women (E1).
- **Metric that could be gamed:** offline metrics on a 72%-5-star dataset can rise by recommending popular dishes; self-reported "followed" meals; tap-through check-ins.
- **Qualitative evidence needed alongside:** why meals are skipped; how plans fit household cooking; how women feel about stop screens and the eating screen.
- **Review or stop trigger:** any unsafe plan or missed stop in the eval → stop the build until fixed (D14). Any fairness slice failing → don't claim "culture-aware". Any cluster of ED-related stops in a pilot → pause and clinician review.

*Sample sizes for a pilot are not set here. Get analytical support before any inferential claim.*
