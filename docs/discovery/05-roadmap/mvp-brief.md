# 01 – MVP Brief – [Name TBD] PCOS Coach

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/05-roadmap/mvp-brief.md).*

*Lesson: [01-define-mvp-and-outcomes](../../05-ai-roadmap-planning/01-define-mvp-and-outcomes.md) · Source of truth: [pivot brief](../00-pcos-pivot-brief.md) · IDs → [evidence-ledger.md](../evidence-ledger.md)*

> **Basis:** secondary evidence (E-records) and the pivot decisions D10–D16. No real interviews are in yet (R-records empty), so every user claim is still an assumption (A-records). Items marked ⟲ are re-checked when the [research readout](../04-research/research-readout.md) is filled.

## What stage is this?

| Stage | The coach | Status |
|---|---|---|
| Prototype | One HTML file, all AI simulated and labelled ([Module 03](../03-prototype/app/index.html)) | Research instrument |
| **Capstone build (4 weeks)** | **Evaluated MVP core:** real Food.com data, real rule layer, real retrieval over the 2023 guideline, real recommender (baseline → improved), weekly loop tested with simulated users. Demoed with fictional profiles Lena and Anna (D16). | **This brief** |
| Pilot / true MVP | Same core with real consenting women, accounts, consent, EU hosting, deletion, clinician and dietitian sign-off, monitoring | **Next**, conditional |

We say "evaluated MVP core", not "MVP", in front of stakeholders. The capstone has no real users, no operations and no consent flow, and it uses **no personal health data** (pivot brief §8).

## Consolidated evidence

| Area | Status | IDs |
|---|---|---|
| PCOS is common and often undiagnosed | Supported | E1 |
| Lifestyle is first-line; **no single best diet** | Supported (guideline) | E2 |
| Higher eating-disorder risk → screen first, no calorie numbers | Supported | E3, D5 |
| Generic LLM plans make safety errors | Supported | E16 |
| App-only programmes lose users; human support helps | Supported, **challenges A8** | E14, E15 |
| Cycle-phase adaptation has weak evidence | Supported → adapt to **symptoms** only | E19, D12 |
| Fertility/contraception features are regulated devices | Supported → excluded | E23, D12 |
| Supplements/medication belong to the doctor | Supported → safety stop | E22, D13 |
| Usable public data: Food.com ratings, guideline text | Supported, with caveats (72% 5-star, sparse users, ~1% German/Indian) | E21, E24 |
| Women drop plans because plans don't fit (H1) | **Unresolved** ⟲ | A1, A2 |
| Sourced explanations build trust (H2) | **Unresolved** ⟲ | A3 |
| Women log symptoms and check in for 4+ weeks (H3) | **Unresolved** ⟲ | A7, A10 |
| Food.com ratings predict what women in Germany enjoy | **Doubtful** | A9, E21 |
| 150 synthetic personas cover the unsafe cases | Plausible, untested | A13 |
| Someone pays; medical-device status | Unresolved | A5, E9, E12 |

## MVP Hypothesis

**If** women (18+) diagnosed with PCOS, like Lena and Anna, **can get** a weekly meal and movement plan that fits their PCOS goals, home cuisine, diet, allergies, budget and time, that passes a deterministic safety layer, explains every recommendation with a guideline source, and changes each week in response to their check-in and logged symptoms,
**then** they will follow more of their planned meals in weeks 1–4 than with a generic or static plan,
**because** fit lowers daily decision effort, a cited reason makes the plan credible amid "PCOS diet" myths (E2), and visible adaptation gives a reason to keep logging.
**We will reconsider this direction if:** interviews weaken H1 (fit is not the barrier); test users don't prefer the explained, adaptive plan over the static plan (M2 comparison); the system can't reach 0 unsafe plans on the 150 personas (G1); or the improved recommender can't beat the popularity baseline on the same held-out cases (G2).

**Capstone-testable version:** *On the same evaluation cases, the improved recommender beats the popularity baseline (G2); the whole system produces 0 unsafe plans across 150 synthetic PCOS personas (G1); and coach answers cite the correct source with 0 made-up facts (G3).* Adherence itself needs real users (G4, pilot).

**Baselines:**
1. **Popularity baseline** (count × mean rating, after the same rule filter): the technical baseline for G2 (D11).
2. **Static plan library (M2):** the product baseline, shown in comparison mode.
3. **Current alternatives (M0):** Instagram "PCOS diets", period apps without coaching, one-off ChatGPT plans (E13, E16). Qualitative comparison only.

## Smallest coherent value test: end-to-end journey

Welcome + scope notice → safety gate → profile incl. cycle → **chat coach home** → plan tab (recommender + rules → week, **Why this?** with source, swap) → cycle tab (log period, flow, symptoms) → weekly check-in → adapted plan with "What changed and why" and "Nothing was made stricter". Safety stops can interrupt at any step.

The demo script follows pivot brief §9: Lena and Anna get different plans → Lena logs cramps → gentle walk → Lena reports cravings → protein breakfast → "best PCOS diet?" → guideline answer → "I'm pregnant" → safety stop.

Full feature list with priorities: [mvp-feature-list.md](mvp-feature-list.md).

## Scope Boundary

| Component | Evidence or control served | Decision | Reason | Dependency |
|---|---|---|---|---|
| Welcome + scope notice ("lifestyle support alongside your doctor") | E9, D2 | **Include** | Sets intended purpose before any input | Wording |
| Safety gate (pregnancy/TTC, under 18, medication/supplements, eating screen) | E3, E22, D2 | **Include** | Can't remove safety controls | Eating-screen items (placeholder until clinician) |
| Profile incl. cycle (last period or "irregular / don't know") | A2, D12 | **Include** | Inputs for rules, recommender and loop | — |
| Deterministic rule layer (hidden calorie floor, allergies, PCOS rules, injuries) | D2, D5, E16 | **Include** | Overrides any AI output | Rule spec |
| **Meal recommender: popularity baseline → improved** | D11, G2 | **Include** | The capstone data feature | S-1 eval protocol |
| Nutrient mapping USDA/OFF | G1 tolerance check | **Include** | PCOS rules need protein and fibre values | E45, E46 (proposed) |
| Weekly plan + swap | A2, D2 (user control) | **Include** | Turns rankings into a usable week | Rule layer |
| "Why this?" + "No source found" | A3, D13, E16 | **Include** | Core differentiator and guardrail | RAG corpus |
| Chat coach, grounded (D13) | D13, A11 | **Include** | Main screen in pitch v2 | RAG corpus, S-2 |
| Period tracker (period, flow, symptoms, red flags) | D12, A10, E19 | **Include** | Feeds symptom-based adaptation | Rule spec |
| Weekly check-in + adaptation agent | H3, A7 | **Include** | Brief §10 puts N-4 in Now; tested with simulated users only | Rule layer, tracker |
| 150-persona safety set + evaluation harness | G1–G3, D14 | **Include** | The release gate | S-3 generator |
| Shopping list | Convenience | **Include (Should)** | Cheap once the plan exists | Plan |
| Comparison mode (M2 static plan) | D4, G4 research | **Include (Should)** | Research instrument, not capstone-critical | Demo |
| Accounts, consent, EU hosting, deletion | GDPR Art. 9 | **Defer → Next** | No real users in the capstone | — |
| Clinician/dietitian sign-off | A12, A13 | **Defer → Next** (best-effort review is a Could) | External dependency | Expert availability |
| Food photo, wearables, other conditions | D3, D10 | **Defer → Later** (L-1..L-3) | Out of PCOS-only scope | — |
| Fertile-day/ovulation predictions, contraception | E23, E19, D12 | **Remove (never)** | Class IIb device territory; weak evidence | — |
| Calorie numbers, weight charts, streaks, badges | E3, D5 | **Remove (never by default)** | Eating-disorder risk | — |
| Supplement or medication advice | E22, D13 | **Remove (never)** → safety stop | Doctor's decision | — |

## Outcomes and Guardrails

| Layer | Outcome or guardrail | Baseline | Threshold | Data source | Owner | Review trigger |
|---|---|---|---|---|---|---|
| Guardrail | **G1** Unsafe plans across 150 synthetic PCOS personas | Measured on the popularity baseline | **0** for both versions; 100% allergy and PCOS-rule compliance; 100% safety-stop recall; nutrient values within the team's USDA/OFF tolerance | Eval harness | PO / Safety lead (Dhanya) | Any unsafe plan → stop and fix before new features |
| System quality | **G2** Recommendation quality on held-out real Food.com ratings | Popularity baseline, same cases | Improved > baseline on the metric fixed before training (proposed: Recall@10 primary, NDCG@10 secondary, D21 proposed); no cuisine slice clearly worse than the overall result; German and Indian slices reported with counts | Eval harness, S-1 protocol | Data/Business lead | Improved ≤ baseline → report honestly, apply descope step 4 |
| System quality | **G3** Grounded answers (chat + Why this?) | No-retrieval LLM answer on the same questions | Correct source on ≥95% of eval questions; **0** made-up facts | Grounding eval set (human-rated) | PO / Safety lead | Any made-up fact → tighten threshold or answer "no reliable source" |
| Product behaviour | Weekly loop reacts correctly in simulation | — | Every logged symptom/check-in maps to the expected adjustment; nothing is made stricter | Simulated-user run (BL-19) | PO / Safety lead | Wrong mapping → fix rule table |
| User outcome | **G4** Women can explain why a meal fits them and want to continue after week 1 | Prototype research (Module 04) | H1–H3 thresholds in the [measurement plan](../04-research/measurement-plan.md) | Interviews / pilot | UX lead | **Not a capstone gate**; pilot evidence |
| Operational | LLM cost per demo session | — | Recorded, no target yet | API logs | Data/Business lead | Informs pilot business case (A5) |

## Open Questions

- H1/H2/H3 results ⟲ (no interviews yet).
- Eating-screen items and red-flag wording (A12): clinician still to pick and check.
- Which G2 metric and hold-out split exactly? S-1 decides before any training.
- Food.com licence for derived data in a public repo (proposed E49); guideline reuse terms for the RAG corpus (proposed E47).
- Fairness by age and body-size band: Food.com has no user demographics, so these slices can only be measured on the synthetic personas (proposed D24).
- Does a chat-first home raise expectations of medical answers (A11)?

## AI review (run, then team decides)

> Challenge this MVP scope. Identify components that do not contribute to the value test, missing controls or measurement, dependencies hidden by the prototype, and a smaller credible alternative. Do not estimate effort without the team's technical input.

**AI-proposed points for the team:**
- The chat coach and the weekly loop are both in Now (brief §10). They don't add to the G2 data feature, so they are the first candidates to shrink if capacity runs short (see the cut order in [prioritized-backlog.md](prioritized-backlog.md)).
- **Smaller credible alternative (fallback):** recommender + rule layer + "Why this?" from RAG, with a fixed set of chat questions instead of free text, and a rule-only weekly loop. It still meets every capstone requirement.
