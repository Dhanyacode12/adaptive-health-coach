*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/01-scoping/discovery-brief.md).*

# 04 – Discovery Brief – [Name TBD] PCOS Coach

*Lesson: [04-bound-discovery-scope](../../01-ai-product-scoping/04-bound-discovery-scope.md) · Template: [discovery-brief.md](../../templates/discovery-brief.md) · Source of truth: [pivot brief](../00-pcos-pivot-brief.md)*

This brief defines the decision we need to make and the evidence that could change it. It is not a requirements document.

## Product Hypothesis

**We believe** women (18+) in Germany diagnosed with PCOS **experience** a gap between "change your lifestyle" and what to actually cook and do each day, **in the weeks and months after diagnosis**. **If we enable** a weekly meal and movement plan that fits their PCOS goals, home cuisine, diet, budget and time, adapts to their weekly check-in and logged symptoms, and explains each recommendation with a guideline source, **they will** keep following the plan for at least 4 weeks (vs. their current approach), **because** fit removes daily decision effort, visible adaptation makes logging worthwhile, and sources build the trust to keep going (H1–H3).

**We will reconsider this direction if:**

- fewer than half of interviewed women name "not knowing what fits *me*" as a main reason for stopping (→ the barrier is information, motivation, time or money: reframe to M1 guideline Q&A, M4 human support, or stop);
- women don't log symptoms today and wouldn't add a second tracker next to Clue/Flo (→ drop symptom-based adaptation; keep the weekly check-in only);
- women mainly want help preparing gynaecology visits (→ reframe to M5);
- the clinician/dietitian cannot approve a minimum PCOS rule set and safety-stop list (→ stop showing it to real users).

## Scope

- **Primary user and context:** Women 18+ in Germany diagnosed with PCOS (D10), told to change diet and exercise, cooking at home at least sometimes. Not pregnant or trying to conceive.
- **Decision this discovery must support:** *Prototype* the adaptive coach (M3 vs. M2 comparison), *research first*, *reframe* (M1, M4, M5), or *stop*.
- **In scope:** what women tried after diagnosis and why they stopped; current sources and trust; current period/symptom tracking; chat vs. plan as entry point; questions they bring to their gynaecologist; cultural food fit; who might pay.
- **Out of scope:** fertile-day/ovulation prediction and contraception (D12); supplement and medication advice (E22); pregnancy; under-18s; lab-value interpretation; food photo and wearables (D10); other conditions (L-3); production architecture; pricing experiments.
- **Constraints:** ~1 week for discovery; team of 3; no real health data in AI tools; one clinician/dietitian contact [TEAM TO CONFIRM]; public data only (E21, E24).
- **Known responsible-AI boundaries:** automation level *Recommend*; rule layer outside the LLM (D2); weight optional, no calorie numbers (D5); safety stops (see [responsible-ai-review.md](responsible-ai-review.md)).
- **Decision deadline:** end of Discovery Week (course schedule).

## Current Evidence

| Claim | Evidence or source | Confidence | Limitation |
|---|---|---|---|
| PCOS is common and often undiagnosed | E1 | High | Size ≠ demand |
| Lifestyle is first-line; no single best diet | E2 | High (guideline) | Underlying evidence mostly low quality |
| Higher eating-disorder odds; screen before counselling | E3 | Medium–High | Association, not cause |
| App interventions lose many users | E14 | High | Not PCOS-specific |
| Human support improves app results | E15 | Medium–High | Obesity apps, not PCOS |
| Generic LLM advice drops in accuracy for complex cases | E16 | Medium | Older models |
| Cycle-phase effects on exercise are trivial | E19 | Medium–High | Regular cycles only |
| Public recipe/rating data and guideline corpus exist | E21, E24 | High (counts) | US-centric; ~1% German/Indian |
| PCOS apps already exist | E13 | Medium | Store listings only |
| Women stop because the plan doesn't fit | A1 | **Low** | Untested, the core risk |

## Discovery Questions

| # | Question | Why it matters | Method | Decision criterion |
|---|---|---|---|---|
| Q1 | **Fit barrier:** What did you try for food and movement after your diagnosis, and when and why did you stop or change it? | Tests A1, A2 (core mechanism, H1) | 6–8 recent-behaviour interviews | ≥50% name "doesn't fit my food/life" as a main barrier → continue; else reframe |
| Q2 | **Symptom tracking habits:** What do you track today (period app, notes, nothing), for how long, and what did you ever do with it? | Tests A10, A7 (H3) | Interviews (past behaviour, not intentions) | ≥half show ≥4 weeks of past tracking → keep symptom adaptation |
| Q3 | **Trust in sources:** Where do you get PCOS food advice (doctor, Instagram, ChatGPT, apps), and what made you trust or doubt it? | Tests A3 (H2); baseline M0 | Interviews + review of 3–5 competitor apps (E13) | Women describe doubting sources and value a named source → keep "Why this?" |
| Q4 | **Chat vs. plan:** When you open a health app, do you want to ask something first or see what to do today? | Tests A11 | Prototype: watch where participants start; first actions | Majority start in the chat and stay within its scope → keep chat as home |
| Q5 | **What women ask their gynaecologist:** What questions did you bring to your last visits, and what was left unanswered? | Tests M5; shows which questions the chat must refer back (supplements, fertility, E22, E23) | Interviews | Doctor-visit prep is the strongest pull → consider M5; frequent medical questions → tighten D13 stops |
| Q6 | **Payer:** Who has paid for health support you used (you, insurer, employer), and what made it worth it? | Tests A5 | 2 interview questions + desk research (prevention programmes, DiGA E12) | Any credible payer signal; none → keep as business risk, not a capstone blocker |

## Learning Sequence

| Priority | Assumption | Smallest credible test | Evidence expected | Owner |
|---|---|---|---|---|
| 1 | A1 – barrier is lack of fit (Q1) | Recent-behaviour interviews | Stories of stopping + stated reasons | UX lead |
| 2 | Safety feasibility (RAI-1, 3, 4, 6, 10; A12, A13) | Clinician review of draft rule set, safety-stop list, red-flag wording (X1) | Approved/rejected rules | Dhanya (Safety & Quality Lead) |
| 3 | A10/A7 – symptom logging and check-in (Q2) | Interview questions on past tracking | Past behaviour | UX lead |
| 4 | A9 – Food.com fits German/Indian taste | Cold-start + cuisine slice on held-out data (G2) | Slice results | Data/Business lead |
| 5 | A3, A11 – sources and chat-first (Q3, Q4) | Prototype test, M3 vs. M2 mode | Comprehension, where they start | UX lead |
| 6 | A5 – who pays (Q6) | 2 interview questions + desk research | Payer signals | Data/Business lead |

## Responsible-AI Constraints

- **Data boundaries:** fictional or synthetic personas in all AI tools and prototypes; interviews anonymised (P1, P2…); no health records or cycle logs collected.
- **Human oversight:** user decides; clinician approves the rule set and stops; any team member can veto on safety grounds.
- **Material risks:** RAI-1 to RAI-13 (energy floor, allergens, eating disorders, supplements, hallucination, delayed care, MDR/AI Act, Art. 9 data, recommender bias, fertility, off-topic/prompt injection, Kaggle misuse, judgmental language).
- **Required controls or specialist review:** clinician (rules, screening, red flags); regulatory/GDPR specialist before any real launch.

## Decision Record

- **Current direction:** C1 adaptive PCOS lifestyle coach (D10; prototype M3 with M2 comparison, D4); automation level Recommend (D2); period tracker without predictions (D12); grounded chat (D13).
- **Alternatives retained:** M1 guideline Q&A (fallback from C2); M5 cycle & doctor companion (fallback from C3); M2/C0 static plan + period app (baseline); M4 hybrid with dietitian (if E15 holds).
- **Open questions:** Q1–Q6; MDR/AI Act classification (RAI-7).
- **Next review trigger:** after the first 4 interviews and the clinician review.

## Handoff to Product Discovery (Module 02)

- **Evidence ledger location:** [evidence-ledger.md](../evidence-ledger.md)
- **First user or market question:** Q1.
- **First prototype question, if already justified:** not yet. Candidate: *"Can Lena or Anna understand why their first plan fits them, and do they see how it changed after logging a symptom?"*
- **Conditions that would stop or reframe the work:** see "We will reconsider this direction if" above.
