*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/01-scoping/product-direction.md).*

# 01 – Product Direction Record – [Name TBD] PCOS Coach

*Lesson: [01-select-product-direction](../../01-ai-product-scoping/01-select-product-direction.md) · Source of truth: [pivot brief](../00-pcos-pivot-brief.md) · Evidence IDs: [evidence-ledger.md](../evidence-ledger.md)*

## 1. Separate the levels first

The pitch (v2) mixes problems, solutions and features. Sorted:

| Level | Item from pitch v2 |
|---|---|
| Problem signal | Lifestyle is the first recommended PCOS treatment (E2), yet there is no single best diet (E2), social media sells unproven "PCOS diets", and generic apps don't adapt. *That women give up because of this is assumption A1.* |
| Opportunity | Help women with PCOS turn guideline lifestyle advice into daily meals and movement that fit their symptoms, home cuisine, diet, budget and time, and keep going for weeks, not days. |
| Solution hypothesis | An adaptive coach that **recommends** a weekly plan, adapts it to check-ins and logged symptoms, and explains every recommendation with a guideline source. |
| Features | Chat coach (home screen), weekly plan with "Why this?", swap sheet, shopping list, period tracker (period, flow, symptoms), weekly check-in, safety gate. Added 14 Dec ([pivot brief §12](../00-pcos-pivot-brief.md)): weekly article + Learn library, articles updated from new studies after human review (D25), activity log, step count (manual now, phone sensor Next, D27), daily symptom log, opt-in reminders (D26). Later: food photo, wearables (D10). |

The chat, the period tracker and the recommender are **features**. We compare directions at the problem/opportunity level only.

## 2. Candidate problem statements

| # | Problem statement |
|---|---|
| **C1** Adaptive PCOS lifestyle coach | Women (18+) with PCOS struggle to **turn "change your lifestyle" into daily meals and movement** that fit their symptoms, culture and daily life, resulting in giving up within weeks (A1). |
| **C2** PCOS guideline Q&A / information | Women with PCOS struggle to **find trustworthy answers** ("Is there a best PCOS diet? Should I quit carbs?") among conflicting online advice, resulting in confusion and myth-based diets (E2, E16). |
| **C3** Cycle & symptom companion for doctor visits | Women with PCOS struggle to **remember and describe their cycles and symptoms** at gynaecology visits, resulting in short, poorly prepared appointments (E11 – team knowledge only). |
| **C0** Simple alternative / do nothing new | Women use a static, dietitian-written PCOS plan plus an existing period app (Clue, Flo) and the gynaecologist's leaflet (M0, M2). No AI. |

## 3. Scoring (1 = weak, 5 = strong)

| Criterion | Weight | C1 Adaptive coach | C2 Guideline Q&A | C3 Cycle & doctor companion | C0 Static plan + period app |
|---|---|---|---|---|---|
| User relevance | 3 | 4 (E1, E2; struggle assumed, A1) | 3 (E2 confusion plausible; "information is the gap" untested) | 3 (E11, team only) | 3 |
| Consequence | 2 | 4 (lifestyle is first-line care, E2; giving up means losing it [Inf]) | 3 | 3 | 3 |
| Access | 2 | 4 [As: women with PCOS in our network + clinician contact, TEAM TO CONFIRM] | 4 | 4 | 4 |
| AI rationale | 2 | 4 (ranking over many preferences + symptoms; grounded explanations) | 3 (RAG helps, but a leaflet answers much of it) | 2 (logging and summaries are mostly rules) | 1 (no AI) |
| Feasibility (4 weeks, 3 people) | 2 | 3 (rules + recommender + RAG + tracker; cold start, E21) | 5 | 4 | 5 |
| Responsible use | 3 | 3 (ED risk E3, cycle data, pregnancy questions) | 3 (hallucination E16, off-topic medical questions) | 3 (cycle data; close to fertility tools, E23) | 4 |
| Learning value | 2 | 5 (tests the core mechanism A1 + loop A10) | 3 | 3 | 2 |
| **Weighted total (/80)** | | **61** | **54** | **50** | **51** |

*Arithmetic (checked by hand):* C1 = 12+8+8+8+6+9+10 = 61 · C2 = 9+6+8+6+10+9+6 = 54 · C3 = 9+6+8+4+8+9+6 = 50 · C0 = 9+6+8+2+10+12+4 = 51.

### Reading the score, not obeying it

- **Weakest evidence:** C1's "User relevance" and "Learning value" both rest on A1. Prevalence (E1) shows the group is large, not that women struggle the way we think. Access is also an assumption until the team confirms its contacts.
- **Sensitivity:** Feasibility weight 3 → C1 64, C2 59, C0 56, C3 54. Responsible-use weight 4 → C1 64, C2 57, C0 55, C3 53. AI-rationale weight 1 → C1 57, C2 51, C0 50, C3 48. Only a Feasibility weight of **6** would put C2 ahead (C2 74 vs. C1 73). The ranking is stable, but C1's lead depends on believing A1.
- **Hidden constraint:** C1 carries the most harm surface: eating disorders (E3), fertility expectations (E23, D12), supplements (E22). Not a blocker, but it shapes scope (see [responsible-AI review](responsible-ai-review.md)).
- **Are we picking the easiest build?** No. C2 and C0 are easier. C0 scores close to C3, which is a reminder that a non-AI plan is a serious alternative. It stays the comparison mode (M2) in the prototype (D4).

## 4. Decision

**Selected: C1, the adaptive PCOS lifestyle coach (D10, D4 = M3).** C3's symptom logging is folded in as the period tracker (M5 → D12). C2's Q&A is folded in as the grounded chat coach (D13).

| Alternative | Why not selected now |
|---|---|
| C2 Guideline Q&A | Easier, but only helps if information is the real gap. Kept as the chat feature and as the fallback (M1) if Q1 shows information, not fit, is the barrier. The weekly article library (A-1) is a light version of M1 inside C1; its read rate (A14) is an early signal for this fallback. |
| C3 Cycle & doctor companion | Low AI rationale; period apps already exist (M0). Kept as the period tracker; fallback (M5) if women value doctor-visit prep most. |
| C0 Static plan + period app | Kept as the **comparison baseline** (M2 mode) in every test. |

**Remaining disagreement / open point:** whether a chat-first home screen (A11) raises expectations of medical answers. Agreed: test it in the prototype, keep the plan one tap away. [TEAM TO FILL: any dissent from individual members.]

## 5. Pre-mortem: "It's 6 months later and the coach failed. Why?"

*[TEAM TO FILL: each of the 3 members writes 1 reason independently, before reading the list below.]* AI-suggested starter reasons, clustered:

| Cluster | Plausible failure reason |
|---|---|
| User need | Women don't lack a fitting plan; they lack time, energy or motivation. A better plan changes nothing (A1). |
| Adoption | Women already use Clue/Flo and won't log symptoms twice; the weekly loop dies after week 1 (A10, A7, E14). |
| Data – cold start | New users have no ratings and most Food.com users rated once, so "personal" recommendations are just popular US dishes (E21, A9). |
| Data – cuisine | German and Indian recipes are ~1% of Food.com (E21). Lena and Anna get plans that don't look like their food. |
| Feasibility – chat | The chat coach hallucinates or answers off-topic medical questions, breaking trust (E16, D13). |
| Harm – eating disorders | Weight goals or a hidden calorie floor still feel like a diet and trigger disordered eating (E3, D5). |
| Harm / expectations – fertility | Users expect fertile-day predictions like other period apps and leave, or treat the coach as a fertility tool (D12, E23). |
| Business model | Nobody pays: users expect free, and DiGA needs medical-device certification (A5, E9, E12). |
| Operations – team of 3 | 3 people × 20 days = 60 person-days raw (pivot brief §10). Safety eval, recommender, RAG and tracker don't all fit; no clinician time for review. |

**Most consequential uncertain reason → first discovery question:** *User need (A1).* If fit is not the barrier, the whole mechanism is wrong. Second: *adoption of the symptom loop (A10).*

## 6. One-page record (deliverable)

1. **Problem statement:** C1 above.
2. **Primary user:** Women 18+ in Germany diagnosed with PCOS (D10), told to change diet and exercise, cooking at home at least sometimes; not pregnant or trying to conceive (safety stop). Demo profiles Lena and Anna (D16); rehearsal persona Mia (ED risk).
3. **Evidence today:** PCOS is common and often undiagnosed (E1); lifestyle is first-line and no single diet is best (E2); higher eating-disorder odds (E3); app dropout ≈ 43% (E14); generic LLM plans make errors (E16); usable public data exists (E21, E24). **No direct user evidence yet.**
4. **Riskiest assumptions:** A1 (fit is the barrier), A10 (women log symptoms), A9 (Food.com predicts German/Indian taste), A3 (sources build trust), A5 (someone pays).
5. **Why this over alternatives:** Highest learning value and AI rationale; tests the mechanism the capstone depends on (D11). Simpler options C0/C2 stay open as comparison and fallback.
6. **First discovery question:** *After diagnosis, what did women actually try for food and movement, and when and why did they stop?* (Q1 in the [discovery brief](discovery-brief.md))

## Quality Gate check

- [x] Problem understandable without the feature
- [x] Target group specific enough to recruit (women 18+ with PCOS, Germany)
- [x] Evidence and assumptions visibly separated (E vs. A IDs)
- [x] AI rationale explained; simpler option (C0, C2) kept open
- [x] Largest unresolved uncertainty named (A1)
