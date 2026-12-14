# MVP Investment Recommendation – [Name TBD] PCOS Coach (Module 05 showcase)

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/05-roadmap/final-recommendation.md).*

*One connected story for the final Discovery Week presentation. Source of truth: [pivot brief](../00-pcos-pivot-brief.md). Items marked ⟲ are updated once real interviews are in.*

## Recommendation

**Invest the 4-week capstone (45 committable person-days) in an evaluated MVP core for women with PCOS:** a safety-gated weekly plan from a **meal recommender trained on Food.com ratings** (popularity baseline → improved, on the same held-out cases), with sourced "Why this?" explanations, a grounded chat coach, and a period tracker + weekly check-in that adapt the plan to logged **symptoms**. Ship it only if it passes the release gate: **0 unsafe plans across 150 synthetic PCOS personas** (G1), improved beats baseline (G2), grounded answers (G3).

**Do not** build fertility predictions, food photo, wearables, other conditions, accounts or a real-user pilot now. Each has a named condition to move forward ([roadmap](roadmap.md)).

## The eight questions

**1. What problem and context did we investigate?**
PCOS affects an estimated 10–13% of women of reproductive age, and up to 70% are undiagnosed (E1). Lifestyle is the first recommended treatment, but the guideline names **no single best diet** (E2). Women get one-size-fits-all apps, social-media "PCOS diets" and one-off ChatGPT plans (E13, E16). That they give up because plans don't fit is still an assumption (A1).

**2. Which evidence changed our understanding most?**
- **E2:** there is no special PCOS diet → the value is *fit and adherence*, plus an honest answer to the myths.
- **E19 + E23:** cycle-phase effects are trivial and phases are hard to predict in PCOS; contraception apps are Class IIb devices → we adapt to **logged symptoms**, never predicted phases, and make no fertility claims (D12).
- **E3:** higher eating-disorder risk → screen first, no calorie numbers, non-judgmental language (D5).
- **E21:** the data is clean but skewed (72% 5-star), sparse (most users rated once) and US-centric (~1% German/Indian) → cold start and cuisine fairness are the main technical risks.
- ⟲ [Interview finding that changed the direction]

**3. What alternatives did we consider?**
Current alternatives (M0): Google, Instagram/TikTok, ChatGPT, Clue/Flo, PCOS apps (E13). Simpler options: guideline Q&A chat only (M1), static plan library (M2, kept as the comparison mode), cycle log + doctor summary (M5, folded into the period tracker). Hybrid with a dietitian (M4) stays an option if human support proves to matter (E15). Peer community (M6) rejected for now.

**4. What did the prototype and research reveal?**
- The pivoted prototype simulates the whole journey, including the five-step demo script (pivot brief §9). All AI is labelled as simulated.
- Synthetic rehearsals (S1, S2) improved the interview guide; they are **not** user evidence.
- ⟲ Real interviews: is fit the barrier (H1)? Do sources raise trust (H2)? Will women log and check in (H3)?

**5. MVP hypothesis and measurement**
If women with PCOS get a plan that fits their goals, cuisine and life, is safety-checked, is explained with a guideline source and adapts to their symptoms, they will follow more of it than a generic or static plan.
Capstone measures: **G1** 0 unsafe plans of 150 personas, 100% stop recall · **G2** improved > popularity baseline on held-out Food.com ratings, with cuisine slices · **G3** ≥95% correct source, 0 made-up facts. **G4** (user value) needs a pilot.

**6. Committed now vs. options**
- **Committed (Now, Must = 41 of 45 pd, AI-proposed):** N-1 safety layer + 150-persona eval · N-2 recommender baseline → improved · N-3 RAG + grounded chat · N-4 weekly loop + period tracker (simulated users) · N-5 demo, README, pitch.
- **Options (Next):** expert sign-off, accounts/consent/EU hosting, curated German/Indian/Turkish recipes, real-user pilot, monitoring.
- **Options (Later):** food photo, other wearables, other conditions, clinical pilot, DiGA.

**Feature additions (14 Dec 2026, [pivot brief §12](../00-pcos-pivot-brief.md)).** The team added six functions: a weekly article, articles updated from new studies, step counting, an activity tracker, a daily symptom tracker and reminders. They follow the same rules: no streaks, badges or targets, everything optional, sources shown, neutral notification text and human review before any article is published (D25–D28). Capacity forced a trade-off. Before the additions, Must + Should was 42.5 of 45 pd. We kept only the activity log and the daily symptom log as Should (2.5 pd), because they feed the weekly loop, which brings Must + Should to **45.0 pd with no buffer** (72.5 pd pessimistic; about 2 pd over on expected value, so at least one Should will probably be cut). The article library, manual steps and in-app reminders are **Could** (5 pd), even though the brief listed articles as Should. The literature watch, real push notifications and phone step counting go to **Next**; other wearables stay **Later**. The HTML research prototype already shows all six, so we can test A14–A16 in interviews before spending build time on them.

**7. Which responsible-AI constraint materially changed the product?**
- **Deterministic rule layer outside the LLM**, and plan assembly without the LLM (D2, proposed D22; E16).
- **No fertile-day or ovulation predictions**, symptoms only (D12; E19, E23).
- **Cite-or-refuse chat** and safety stops for pregnancy, supplements and eating-disorder signs (D13; E3, E22).
- **No personal health data** in the capstone; synthetic personas only; Kaggle PCOS data for realism, never diagnosis (D15).

**8. What important uncertainty remains?**
Whether fit is why women stop (H1 ⟲); whether they will log and check in (H3, weakened by E14/E15); whether Food.com ratings say anything useful for women in Germany (A9); whether 150 synthetic personas cover real unsafe cases (A13); stop wording (A12); reuse terms for the guideline and Food.com (proposed E47, E49); payer (A5); medical-device status (E9).

## Evidence behind the investment

| Claim | Evidence |
|---|---|
| The problem is common and lifestyle is first-line | E1, E2 |
| Generic LLM plans aren't safe enough → rules + grounding | E16 |
| Safety stops are needed for supplements and ED risk | E3, E22 |
| Symptom-based, not phase-based, adaptation | E19, E23 |
| Real data exists for the data feature | E21, E24 |
| A popularity baseline is a fair, hard-to-beat comparison | proposed E48 |

## Top risks (full register: [technical-wbs-and-risks.md](technical-wbs-and-risks.md#risk-register))

- **T-1 cold start** and **T-3 5-star skew**: the improved model may not beat the baseline clearly → honest reporting, warm vs. cold results shown separately.
- **T-2 ~1% German/Indian recipes**: thin fit for Lena and Anna → explicit slices, curated recipes in Next.
- **T-5 LLM grounding**: made-up facts → cite-or-refuse, G3 gate.
- **T-6 team of 3**: pessimistic Must = 66 pd vs. 45 committable → agreed descope ladder.
- **T-7 guideline licence**: corpus via fetch script until terms are clear.

## What would change this recommendation

- **G1 can't reach 0** after fixes → no demo of free generation; show the rule-checked static plan (M2) and report the failure.
- **Improved ≤ baseline** at the end of W3 → keep the baseline in the demo; present the improvement attempt and what the data allows (honest result beats a forced win).
- **Interviews weaken H1** (fewer than half name fit as a barrier) → reframe toward M1 (guideline Q&A) or M5 (symptom log + doctor summary), keeping the safety layer and RAG.
- **Women won't log symptoms** (H3) → drop symptom adaptation; keep the weekly check-in only.
- **Capacity slips >2 pd** at a weekly check-in → next descope step (chat to fixed questions, loop to rule-only).

## Capstone mapping ([07-capstone-requirements](../../07-capstone-requirements.md))

| Requirement | Where it comes from |
|---|---|
| 1 Problem & value proposition | [Pivot brief §2](../00-pcos-pivot-brief.md), [scoping](../01-scoping/scoping-decision-pack.md) |
| 2 Feasibility (data / model / ethics) | Spikes S-1–S-3 and risks in [WBS](technical-wbs-and-risks.md); [RAI review](../01-scoping/responsible-ai-review.md) |
| 3 Scope & roadmap | [Roadmap](roadmap.md): 3 capstone goals (G1–G3) + G4, 5 opportunities, 5 Now initiatives, assumptions/constraints/exclusions/dependencies |
| 4 One data-powered feature, baseline → improved, same cases | Meal recommender BL-10 → BL-11, evaluated in BL-09/BL-22 |
| 5 Minimal data backend | Cleaned recipe and ratings tables, nutrient mapping, guideline index, scripts (BL-04, BL-05, BL-13) |
| 6 Demo interface | Streamlit (BL-20, BL-21) |
| 7 GitHub repo | BL-23 |
| 8 Presentation | BL-25 + this document |

## Open items for the team

- [ ] Re-estimate all MVP items (three-point) and confirm the **45 pd** committable figure (proposed D20).
- [ ] Freeze the G2 metric and split in S-1 **before** training (proposed D21).
- [ ] Confirm deterministic plan assembly (proposed D22) and the descope ladder (proposed D23).
- [ ] Confirm age/body-size fairness on personas only (proposed D24).
- [ ] Check Food.com and guideline reuse terms (proposed E47, E49); commit scripts, not data, until clear.
- [ ] Ask a clinician to review stop wording and the eating screen (A12; BL-28, best-effort).
- [ ] Fill names for the Data/Business lead and UX lead.
- [ ] Rehearse: the team can defend the recommendation and say what would change it.
