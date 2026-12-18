# 02 – Product Roadmap (Now / Next / Later) – [Name TBD] PCOS Coach

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/05-roadmap/roadmap.md).*

*Lesson: [02-build-product-roadmap](../../05-ai-roadmap-planning/02-build-product-roadmap.md) · Source roadmap; audience views at the bottom. Initiatives and goals as in [pivot brief §6 and §10](../00-pcos-pivot-brief.md).*

## Measurable goals

Capstone goals (the release gate, D14): G1–G3. G4 is a research/pilot goal and is **not** a capstone gate.

| ID | Goal | Measure |
|---|---|---|
| **G1** | Safe plans | **0 unsafe plans across 150 synthetic PCOS personas**; 100% allergy and PCOS-rule compliance; 100% safety-stop recall; nutrient values within the team's USDA/OFF tolerance |
| **G2** | Better recommendations | Improved recommender beats the popularity baseline on the same held-out Food.com ratings (metric fixed before training; proposed Recall@10 + NDCG@10); equal performance across cuisine, age and body-size slices; German and Indian recipes (~1%) tested explicitly |
| **G3** | Grounded answers | Correct source on ≥95% of eval questions; 0 made-up facts (2023 guideline, WHO, DGE) |
| G4 | User value (research/pilot) | Women can explain why a meal fits them and want to continue after week 1 (H1–H3 thresholds) |

## Evidence-backed opportunities

| # | Opportunity | Mechanism (pivot brief §4) | Evidence | Confidence |
|---|---|---|---|---|
| O1 | Turn "change your lifestyle" into a week she can cook, in her cuisine, diet and budget | M3 recommender + rules | E2, E21; A1, A2 ⟲ | Medium (problem) / Low (cause) |
| O2 | Replace "PCOS diet" myths with sourced, honest answers | M3 chat + Why this? (vs. M1 chat only) | E2, E16, E24; A3 ⟲ | Medium |
| O3 | Keep plans safe for pregnancy, supplements, allergies and eating-disorder risk | Rule layer + safety stops | E3, E16, E22, E23 | High (need) |
| O4 | Make the plan respond to how she actually feels (symptoms, not predicted phases) | Period tracker + weekly check-in (M5 folded into M3) | E19; A7, A10 ⟲ | Low |
| O5 | Keep women going past the first weeks | Adaptation + possible human support (M4) | E14, E15; A8 ⟲ | Low |
| O6 | Help her understand the "why" and keep that up to date (§12) | Weekly article + human-reviewed literature watch (≈ M1-lite inside M3) | E2, E17, E24, E35, E51; A14, A17 ⟲ | Low |
| O7 | Let the plan respond to movement and daily symptoms, and remind her only when she wants (§12) | Activity, step and symptom logs + opt-in reminders | E35, E50, E51, E52, E53; A15, A16 ⟲ | Low |

## Source roadmap

| Horizon | Initiative (outcome-shaped) | Expected outcome | Evidence IDs | Confidence | Dependency | Promotion / change / removal condition | Owner |
|---|---|---|---|---|---|---|---|
| **Now** | **N-1 Every plan is safe for her situation** (rule layer + 150-persona eval) | G1 | E3, E16, E22, E23; D2, D5, D14; A13 | **High** that it's needed; Medium that 150 personas are enough | Rule spec; S-3 persona generator | Any unsafe plan → stop new features until fixed. Personas judged incomplete → add cases before the demo | PO / Safety lead (Dhanya) |
| **Now** | **N-2 She gets meals she would actually choose** (recommender: popularity baseline → improved on Food.com) | G2 | E21, D11; A9 ⟲ | **Medium**: data is clean, but cold start, 72% 5-star skew and ~1% German/Indian recipes limit the signal | S-1 eval protocol; recipe table; nutrient mapping | Improved ≤ baseline → report honestly and fall back to content + preferences only; German/Indian slice too small → label as limitation, curated recipes move up in Next | Data/Business lead |
| **Now** | **N-3 Her questions get honest, sourced answers** (RAG over the guideline + grounded chat coach) | G3 | E2, E16, E22, E24; D13 | **Medium** | S-2 chunking spike; guideline reuse terms (proposed E47); LLM provider | Grounding <95% or any made-up fact → fixed question set only (descope step 5) | PO / Safety lead (corpus), UX lead (chat) |
| **Now** | **N-4 Her plan reacts to her week** (weekly loop agent + period tracker, tested with simulated users) | Correct adaptation in simulation; groundwork for H3 | E19, D12; A7, A10 ⟲ | **Low–Medium**: simulation only | Rule layer; tracker; simulated users | Simulation shows wrong or stricter changes → rule-only loop; interviews show women won't log → shrink to check-in only | UX lead |
| **Now** | **N-4+ (Should) Her plan also reacts to movement and daily symptoms** (activity log + daily symptom log feeding the N-4 loop; §12 A-4, A-5) | Correct, never-stricter adaptation in simulation | E35, E51, D12, D28; A16 ⟲ | **Low–Medium** | N-4 loop; rule layer | Cut first among Shoulds if the buffer goes (descope step 2). ED-sign personas get any "do more" message → fix before demo (G1) | PO / Safety lead (activity), Data/Business lead (symptoms) |
| **Now** | *(Could)* Learn library (4 reviewed articles), manual step entry, in-app reminders + simulated notifications (§12 A-1, A-3, A-6) | Demo of education and reminders | E2, E17, E24, E35, E50, E51; D25, D26, D27 | Low | Corpus (N-3); demo app (N-5) | Only if Musts come in under estimate by end of W3. The HTML research prototype already shows them | UX lead |
| **Now** | **N-5 Anyone can experience and judge the whole path** (Streamlit demo, README, pitch) | Capstone deliverables 6–8 | 07-capstone-requirements | **High** | N-1..N-4 | — (fixed course dates: midpoint end of W2, final end of W4) | Weekly PM (rotating) |
| **Next** | **NX-1 Experts approve the rules** (clinician + dietitian sign-off: rules, red-flag wording, eating screen, persona list) | Signed-off rule set | A12, A13, E3 | Medium | Expert availability | **Promote** when capstone G1 passes; **blocks** any real-user use | PO / Safety lead |
| **Next** | **NX-2 Real women can use it safely** (accounts, consent, EU hosting, deletion) | GDPR Art. 9-ready pilot | E9; pivot brief §8 | Low–Medium | NX-1; regulatory view (E9) | Promote when NX-1 is signed and the intended-purpose view holds | Data/Business lead |
| **Next** | **NX-3 It works for German, Indian and Turkish kitchens** (more curated recipes) | Cuisine slices no longer behind | E21, A2, A9 | Medium | Recipe source + licence | Promote if G2 cuisine slices are thin or worse than overall | Data/Business lead |
| **Next** | **NX-4 Real pilot with consenting users** | G4; H1–H3 tested | A1, A3, A7, A10 | Low | NX-1, NX-2 | Promote if research supports H1; reframe to M1/M5 if <half name fit as a barrier | UX lead |
| **Next** | **NX-5 We see problems before users do** (monitoring: guardrails, grounding, cost) | Alerts on any G1/G3 breach | E16 | Medium | NX-2 | Required before NX-4 starts | PO / Safety lead |
| **Next** | **NX-6 Her articles stay current with new evidence** (literature watch: monthly search for guideline updates and systematic reviews, AI drafts, human review, "Updated <date>" with change note) | Reviewed updates; guideline stays default | D25; A17; E2, E24 | Low | NX-1 clinical reviewer; article library | Promote when a clinician agrees a cadence (A17, EX-3). Any unreviewed publish → stop the pipeline | PO / Safety lead |
| **Next** | **NX-7 Reminders and steps work on her phone** (native app: real push notifications under D26; HealthKit / Health Connect step read with separate permission, D27) | A15 opt-out low; steps without manual entry | D26, D27; E50, E52, E53; A15 | Low | Native app; NX-2 | Promote if pilot users keep reminders on and log movement (A15, A16) | UX lead |
| **Removed** | ~~L-1 Food-photo logging~~: replaced by the advisory dish scan in the MVP (F18); a food diary or meal tracking is not planned at all (D30) | — | A6, D3, D30 | — | — | — | — |
| **Later** | L-2 Other wearables (watches, sleep trackers); phone steps moved to NX-7 (D27) | Movement adapts to real activity | D27 (scope only) | Very low | Pilot evidence; data consent | Pilot shows movement adaptation is valued | — |
| **Later** | L-3 More conditions (prediabetes, high blood pressure) | Reach | E4, E5, A4 | Low | Rule sets + clinician per condition | After a successful PCOS pilot | — |
| **Later** | L-4 Clinical pilot with a gynaecology practice | Clinical evidence | E15, E12 | Low | Partner practice, ethics | After NX-4 | — |
| **Later** | L-5 DiGA path | Insurer-paid route | E12, A5 | Very low | Medical-device certification | After L-4 evidence | — |

*Option under watch:* **M4 hybrid** (monthly dietitian check-in) moves into Next if pilot retention is low (E15, A8).

**No dates** beyond the fixed course milestones. Capstone weeks W1–W4 are a delivery view of **Now** only, see [delivery-plan-stories.md](delivery-plan-stories.md).

## Assumptions, constraints, exclusions, dependencies

| Type | Item | ID |
|---|---|---|
| Assumption | Women drop plans because plans don't fit (H1) | A1, A2 |
| Assumption | Sourced reasons raise trust (H2) | A3 |
| Assumption | Women log symptoms and check in for 4+ weeks (H3) | A7, A10 |
| Assumption | Food.com ratings say something useful for women in Germany | A9 |
| Assumption | 150 synthetic personas cover the unsafe cases that matter | A13 |
| Assumption | Red-flag triggers and wording are right | A12 |
| Assumption | Weekly articles are read and improve understanding | A14 |
| Assumption | Neutral, few, opt-in reminders are accepted | A15 |
| Assumption | Manual activity logging happens ≥2× a week | A16 |
| Assumption | Reviewers can keep a monthly literature-watch cadence | A17 |
| Constraint | Team of 3, 4 weeks: 60 pd raw, **45 pd committable** (proposed D20) | — |
| Constraint | No personal health data in the capstone; fictional/synthetic personas only | pivot brief §8 |
| Constraint | Deterministic rule layer outside the LLM; no calorie numbers shown | D2, D5 |
| Constraint | Kaggle PCOS dataset: descriptive use and persona realism only | D15 |
| Exclusion | Fertility/ovulation predictions, contraception, supplement/medication advice, other conditions, food diary or meal tracking (not planned at all; the advisory dish scan is in, D30), wearables | D10, D12, D13, D30 |
| Exclusion (Now) | Phone step sensor, real push notifications, live literature watch; step targets, streaks, rankings | D25–D28 |
| Dependency | LLM provider with acceptable terms (no training on inputs) | — |
| Dependency | Reuse terms: Food.com (proposed E49), guideline text (proposed E47), USDA (E45), OFF share-alike (E46) | E21, E24 |
| Dependency | Clinician/dietitian time: best-effort in the capstone, required in Next | A12 |

## Decision log

| Decision | Evidence and alternatives | Owner | Date | Revisit when |
|---|---|---|---|---|
| Scope PCOS only; other conditions → L-3 | D10; v1 had 5 conditions | Team | 14 Dec 2026 | After pilot |
| Capstone data feature = meal recommender, popularity baseline → improved | D11; alternative: cited explanations as the data feature (v1) | Team | 14 Dec 2026 | End of W2 |
| Weekly loop moved **into** Now (v1 had it in Next) | Pitch v2; tested with simulated users only; evidence still weak (E15, A7) | Team | 14 Dec 2026 | Research readout |
| Plan assembly deterministic from the ranking; LLM only for chat and wording (proposed D22; v1's fallback D9 becomes the default) | E16; lowers G1 risk and effort | Data/Business lead | 14 Dec 2026 | End of W2 |
| Feature additions (§12): activity + symptom logs as Should in Now; articles, manual steps, reminders as Could; literature watch NX-6; push + phone steps NX-7; other wearables L-2 | D25–D28; capacity: only 2.5 pd of new Should fits in 45 pd | Team, AI-proposed | 14 Dec 2026 | End of W3 (buffer check) |

## Audience views (same evidence, different detail)

**Executive / final-presentation view:**
```
NOW (committed, capstone)            NEXT (if the gate passes)            LATER (options)
• Safe plans, 0 unsafe of 150        • Clinician + dietitian sign-off     • Wearables
• Meals she'd choose (beats          • Accounts, consent, EU hosting      • More conditions
  popularity baseline)               • More German/Indian/Turkish recipes • Clinical pilot
• Honest, sourced answers            • Real-user pilot                    • DiGA path
• Plan reacts to her symptoms        • Monitoring
  and movement (if buffer allows)    • Articles updated from new studies
• Working demo (Lena, Anna)          • Real reminders + phone steps
• Optional dish scan with a
  friendly tip (no counting)
```

**Delivery-team view:** [technical-wbs-and-risks.md](technical-wbs-and-risks.md) · [prioritized-backlog.md](prioritized-backlog.md) · [delivery-plan-stories.md](delivery-plan-stories.md).

## AI audit prompt (run before the midpoint)

> Check whether every initiative states an outcome, evidence, confidence, dependency, owner, and review trigger. Identify feature-shaped initiatives, hidden date promises, contradictions with the MVP boundary, and items that cannot trace to the evidence ledger. Do not create new scope.

*AI pre-check result:* L-2 has no evidence ID yet (honest gap); NX-2 depends on a regulatory view that no ledger row covers beyond E9.
