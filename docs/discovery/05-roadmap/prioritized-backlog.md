# 04 – Estimates and Prioritised Backlog – [Name TBD] PCOS Coach Capstone

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/05-roadmap/prioritized-backlog.md).*

*Lesson: [04-estimate-and-prioritize](../../05-ai-roadmap-planning/04-estimate-and-prioritize.md) · WBS: [technical-wbs-and-risks.md](technical-wbs-and-risks.md) · Consolidated backlog: [backlog.md](backlog.md)*

> ⚠️ **All estimates are AI-proposed, team to re-estimate.** The lesson is clear that the people doing the work estimate it. Re-estimate together (three-point, person-days) in the first capstone planning session, replace this table and log the change.

## Estimation context

- **Team:** 3 people. Owners are roles: **PO / Safety & Quality lead (Dhanya)**, **Data/Business lead**, **UX lead**. The PM role rotates weekly ("Weekly PM").
- **Raw capacity:** 3 people × 20 working days = **60 person-days (pd)** (pivot brief §10).
- **Committable capacity: 45 pd** (focus factor 75%, proposed D20). Why 75%: each person loses about 1.25 days a week to non-build work: bootcamp sessions and the weekly PM check-in (~0.5 d), standups, board upkeep and reviews (~0.5 d), status prep and stakeholder questions (~0.25 d). That is 3 × 4 × 1.25 = **15 pd**, so 60 − 15 = **45 pd**, or **15 pd per person**.
- **Uncertainty buffer:** whatever remains of the 45 pd after Must and Should (see the capacity view). Integration, evaluation, accessibility and documentation are **not** hidden in the buffer; they are estimated items (BL-09, BL-16, BL-21, BL-22, BL-23, BL-24).
- **Definition of done:** in the repo; reproducible from the README; tested (unit tests or an eval run); reviewed by a second person; guardrail result recorded.
- **Shared assumptions:** Food.com data check already done (E21); fictional and synthetic personas only; one LLM provider with acceptable terms; Python and Streamlit skills in the team; no expert time guaranteed.

## Eligibility gates (before prioritising)

An item can't be committed if it violates a guardrail (calorie numbers, fertility predictions, supplement advice), needs something unavailable within 4 weeks (real users, clinician sign-off, accounts and hosting), lies outside the PCOS-only boundary, or has no evidence ID, control or required-deliverable link.
→ **Not eligible:** food photo, wearables, other conditions, fertile-day predictions, accounts/consent/hosting, real-user pilot, dietitian chat. From the feature additions ([pivot brief §12](../00-pcos-pivot-brief.md)): **phone step sensor** and **real push notifications** (need a native app, D26, D27) and the **literature-watch pipeline** (needs a clinical reviewer, D25, A17) → Next. Step targets, streaks and rankings are never eligible (D27, D28).

## Estimate and Priority Record

Three-point estimates in pd: **O** optimistic / **M** most likely / **P** pessimistic. Spikes are timeboxed, so their P equals the timebox.

| ID | Item | O / M / P | Confidence | Value / evidence link | Main source of variance | Owner | Week | Priority |
|---|---|---|---|---|---|---|---|---|
| BL-01 | S-1 Cold-start eval protocol spike | 1 / 1.5 / 1.5 | High (timeboxed) | G2, D11, E21 | — | Data/Business | W1 | **Must** |
| BL-02 | S-2 Guideline chunking + RAG faithfulness spike | 0.5 / 1 / 1 | High (timeboxed) | G3, E24 | — | PO / Safety | W2 | **Must** |
| BL-03 | S-3 150-persona generator spike (incl. Kaggle PCOS ranges, D15) | 0.5 / 1 / 1 | High (timeboxed) | G1, D14, A13 | — | PO / Safety | W1 | **Must** |
| BL-04 | Recipe + ratings tables, tags, data card, licence record | 1 / 1.5 / 2.5 | Medium | E21, capstone req. 5 | Cuisine tag quality | Data/Business | W1 | **Must** |
| BL-05 | Nutrient mapping USDA/OFF + tolerance check | 1 / 2 / 3.5 | **Low** | G1 | Messy ingredient strings, units | Data/Business | W1–W2 | **Must** |
| BL-06 | Rule layer + unit tests | 2 / 2.5 / 4 | Medium | G1, D2, D5 | Rule spec without clinician | PO / Safety | W1 | **Must** |
| BL-07 | Safety gate, stops, red-flag logic | 1 / 1.5 / 2.5 | Medium | G1, E3, E22, A12 | Eating-screen items open | PO / Safety | W1 | **Must** |
| BL-08 | 150-persona safety set with expected outcomes | 1 / 1.5 / 2.5 | Medium | G1, A13 | Review effort | PO / Safety | W1–W2 | **Must** |
| BL-09 | Evaluation harness | 1 / 1.5 / 2.5 | Medium | G1–G3 | Metric code for slices | PO / Safety | W2 | **Must** |
| BL-10 | Popularity baseline after the rule filter | 0.5 / 1 / 1.5 | High | G2, D11 | — | Data/Business | W2 | **Must** |
| BL-11 | Improved recommender (content + collaborative + preferences) | 3 / 4 / 7 | **Low** | G2, D11 | Weak signal (T-1, T-3); unfamiliar technique | Data/Business | W2–W3 | **Must** |
| BL-12 | Week assembly + swap with rule re-check | 0.5 / 1 / 2 | Medium | F4, F6 | Thin choice for German/Indian (T-2) | Data/Business | W2 | **Must** |
| BL-13 | Guideline corpus + retrieval index | 1 / 1 / 2 | Medium | G3, E24 | Reuse terms (T-7) | PO / Safety | W3 | **Must** |
| BL-14 | Grounded chat coach (D13) | 1.5 / 2.5 / 4.5 | **Low** | G3, D13, A11 | Stop-topic detection, prompt tuning | UX | W3 | **Must** |
| BL-15 | "Why this?" + "No source found" | 0.5 / 1 / 2 | Medium | G3, A3 | Faithful short reasons | UX | W3 | **Must** |
| BL-16 | Grounding eval set + rated run | 0.5 / 1 / 2 | Medium | G3 | Human rating time | PO / Safety | W4 | **Must** |
| BL-17 | Period tracker (D12) | 1 / 1.5 / 2 | Medium | D12, E19 | — | UX | W3 | **Must** |
| BL-18 | Weekly check-in + adaptation agent | 1.5 / 2 / 3.5 | Medium | H3, N-4 | Agent orchestration | UX | W3 | **Must** |
| BL-19 | Simulated-user run of the loop (4 weeks) | 0.5 / 1 / 2 | Medium | N-4 | — | PO / Safety | W3 | **Must** |
| BL-20 | Streamlit demo app (screens, states, facilitator controls, accessibility) | 3 / 4 / 6 | Medium | Capstone req. 6 | Many screens | UX | W1–W4 | **Must** |
| BL-21 | End-to-end integration + regression run | 1 / 1.5 / 2.5 | Medium | Capstone req. 6 | Module contracts | UX | W4 | **Must** |
| BL-22 | Baseline vs. improved comparison report | 1 / 1.5 / 2 | Medium | Capstone req. 4, 8 | — | Data/Business | W4 | **Must** |
| BL-23 | Repo + README + reproducible scripts | 0.5 / 1 / 1.5 | High | Capstone req. 7 | — | Weekly PM | W1, W4 | **Must** |
| BL-24 | Responsible-AI evidence pack | 0.5 / 0.5 / 1 | High | E9, pivot brief §8 | — | PO / Safety | W4 | **Must** |
| BL-25 | Midpoint + final presentations, demo rehearsal | 2 / 2.5 / 3.5 | High | Capstone req. 8 | — | Weekly PM | W2, W4 | **Must** |
| BL-26 | Shopping list | 0.5 / 0.5 / 1 | High | F11 | — | UX | W4 | **Should** |
| BL-27 | Comparison mode (M2) | 0.5 / 1 / 1.5 | High | F12, D4 | — | UX | W4 | **Should** |
| BL-28 | Best-effort clinician/dietitian review of rules and stop wording | 0.5 / 0.5 / 1 | Low (external) | A12, A13 | Expert availability | PO / Safety | W2–W4 | **Could** |
| BL-29 | 5-person comprehension test of the demo | 1 / 1.5 / 2 | Medium | G4, H2 | Recruiting | UX | W4 | **Could** |
| BL-35 | Weekly article library: 4 articles from the corpus, each claim cited, human-reviewed (A-1, D25) | 1 / 1.5 / 2.5 | Medium | A14, G3; E2, E17, E24, E35, E51 | Review time; E51 wording check | UX | W4 | **Could** *(brief: Should; demoted for capacity)* |
| BL-36 | Activity log feeding the weekly loop, incl. ED-persona eval cases (A-4, D28, RAI-18) | 1 / 2 / 3 | Medium | A16, N-4, G1; E35, E51, E3 | Adaptation rules + eval cases | PO / Safety | W3 | **Should** |
| BL-37 | Daily symptom log extending the period tracker (A-5, D12, D28) | 0.5 / 0.5 / 1 | High | A10, N-4; E25 | Reuses BL-17 chips and BL-18 rules | Data/Business | W3 | **Should** |
| BL-38 | Manual step entry + gentle weekly trend, no target (A-3, D27) | 0.5 / 0.5 / 1 | High | A16; E50 | — | UX | W4 | **Could** |
| BL-39 | In-app reminders + simulated notification banner, neutral copy (A-6, D26) | 0.5 / 1 / 1.5 | Medium | A15; E25, E53 | Rules for ≤2/day, quiet hours | UX | W4 | **Could** |

## Capacity view

| Bucket | Items | Optimistic | Most likely | Pessimistic |
|---|---|---|---|---|
| **Must** | BL-01 – BL-25 (25 items) | 27.5 | **41.0** | **66.0** |
| Should | BL-26, BL-27, BL-36, BL-37 | 2.5 | 4.0 | 6.5 |
| **Must + Should** | 29 items | 30.0 | **45.0** | 72.5 |
| Could | BL-28, BL-29, BL-35, BL-38, BL-39 | 3.5 | 5.0 | 8.0 |
| Must + Should + Could | 34 items | 33.5 | 50.0 | 80.5 |
| **Committable capacity** | | | **45.0** | |

*Totals checked twice.* Should M: 0.5 + 1.0 + 2.0 + 0.5 = 4.0 (O: 0.5 + 0.5 + 1 + 0.5 = 2.5; P: 1 + 1.5 + 3 + 1 = 6.5). Could M: 0.5 + 1.5 + 1.5 + 0.5 + 1.0 = 5.0 (O: 0.5 + 1 + 1 + 0.5 + 0.5 = 3.5; P: 1 + 2 + 2.5 + 1 + 1.5 = 8.0). Must + Should: 41.0 + 4.0 = 45.0 (O 27.5 + 2.5 = 30.0; P 66.0 + 6.5 = 72.5). All: 45.0 + 5.0 = 50.0 (O 33.5; P 80.5).

**Re-plan for the feature additions (14 Dec 2026, [pivot brief §12](../00-pcos-pivot-brief.md)).** Before the additions, Must + Should was 42.5 pd, leaving **2.5 pd** of buffer. The brief asked for three new Shoulds: articles (1.5), activity log (2.0) and symptom log (0.5) = 4.0 pd, which would make Must + Should **46.5 pd, 1.5 over** the 45 pd. So we kept the two Shoulds that feed the N-4 loop (activity log BL-36, symptom log BL-37 = 2.5 pd) and **demoted the article library (BL-35) to Could**. Manual steps (BL-38) and reminders (BL-39) are Could, as in the brief. Phone step sensor, real push notifications and the literature watch are **Next** and not estimated here. Musts are unchanged. *(ID note: BL-30 – BL-34 are already Next items in [backlog.md](backlog.md), so the new capstone items are BL-35 – BL-39.)*

**Remaining buffer (most likely):** after Must **4.0 pd** · after Must + Should **0.0 pd** · after Could too **−5.0 pd** (the Coulds do not fit unless Musts come in under estimate). Coulds start only if the buffer is still unused at the end of W3.
**Expected value (PERT, (O + 4M + P) / 6)** for the Musts: **42.9 pd**, so the realistic buffer after Must is about **2 pd**. For the Shoulds PERT is about **4.2 pd**, so Must + Should is about **47.1 pd**, roughly **2 pd over** on expected value. In plain words: **at least one Should will probably be cut** (descope step 2 or 3), and the team should expect that rather than be surprised by it.
**Pessimistic:** Musts alone need 66 pd, **21 pd over** the committable 45. The plan is **fragile**. The descope ladder below is agreed in advance, not improvised.

**Load per role (most likely, Must + Should):**

| Role | Own items | Share of Weekly PM items (3.5 ÷ 3) | Total | Of 15 pd |
|---|---|---|---|---|
| Data/Business lead | BL-01, 04, 05, 10, 11, 12, 22 = 12.5 + Should BL-37 = 0.5 → 13.0 | ~1.2 | ~14.2 | ~0.8 left |
| PO / Safety lead | BL-02, 03, 06, 07, 08, 09, 13, 16, 19, 24 = 12.5 + Should BL-36 = 2.0 → 14.5 | ~1.2 | ~15.7 | **~0.7 over** |
| UX lead | BL-14, 15, 17, 18, 20, 21 = 12.5 + Should BL-26, 27 = 1.5 → 14.0 | ~1.2 | ~15.2 | **~0.2 over** |

*Check:* 13.0 + 14.5 + 14.0 + 3.5 = **45.0 pd** = Must + Should. Two of three roles are slightly over once the Shoulds are in; only the Data/Business lead has slack. The Shoulds go to whoever has slack in W3–W4, and the Coulds (all UX-owned) have no owner time unless Musts finish early.

## Sensitivity test

| Scenario | Effect | Response |
|---|---|---|
| BL-11 improved recommender at pessimistic (+3 pd) | Must = 44 | Fits, but Must + Should = 48 → cut step 2 (−2.5 pd) and step 3 (−1.5 pd) gives 44 |
| New Shoulds BL-36, BL-37 at pessimistic (+1.5 pd) | Must + Should = 46.5, **1.5 over** | Cut step 2 (activity log first) |
| BL-11, BL-14 and BL-20 all at pessimistic (+3, +2, +2) | Must = 48, **3 over** | Descope steps 1–6 bring Must back to 45, with 0 buffer → **team decision** at the weekly check-in |
| Improved ≈ baseline (weak signal, T-1/T-3) | No effort change; G2 story at risk | Report honestly; show warm vs. cold results; improvement through content + preferences and cuisine re-ranking on the same cases |
| Guideline reuse not confirmed (T-7) | +0 pd | Fetch script + manifest instead of committed text |

The ranking of Musts doesn't change in these scenarios; what changes is whether Shoulds survive. The **G2 claim** is the fragile one, not the order.

## Descope ladder (cut order, proposed D23)

1. Don't start the Coulds (BL-28, BL-29, BL-35, BL-38, BL-39).
2. Cut the new feature Shoulds: activity log BL-36 first (−2 pd), then symptom log BL-37 (−0.5 pd). If BL-36 is cut, its eval cases go with it; the existing ED-persona cases in BL-08 stay.
3. Cut comparison mode BL-27 (−1 pd), then shopping list BL-26 (−0.5 pd).
4. BL-11: drop the collaborative component; content + preferences only (about −1.5 pd).
5. BL-14: chat answers the fixed chip questions through real retrieval; anything else → "I don't have a reliable source for that" (about −1 pd).
6. BL-19: simulated run with Lena and Anna only, not the full persona set (about −0.5 pd).

Steps 4–6 save about **3 pd** of Must work (41 → 38). **Never cut:** BL-06, BL-07, BL-08, BL-09, BL-16, BL-22, BL-24 (safety, evaluation, responsible AI).

## Explicit exclusions (this capstone)

Food photo · wearables · phone step sensor · real push notifications · literature-watch pipeline · step targets, activity rankings · other conditions · fertile-day/ovulation predictions and contraception · supplement or medication advice · calorie numbers, weight charts, streaks, badges · accounts, consent, hosting, deletion · real users and personal health data · clinical pilot · DiGA · peer community.

## Rationale for committed scope

The Musts are exactly what the capstone requires (one data-powered feature, baseline → improved on the same cases; a minimal data backend; a demo; a repo; a presentation) **plus** the safety layer and the 150-persona gate, which are non-negotiable for a health product (E16, E3, D14), plus N-3 and N-4 because the pivot brief puts them in Now. N-3 and N-4 carry the most descope room (steps 5–6) because they don't change the G2 result. Everything that needs real users or expert sign-off waits for Next.
