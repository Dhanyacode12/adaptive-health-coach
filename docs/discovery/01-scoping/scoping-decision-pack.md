*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/01-scoping/scoping-decision-pack.md).*

# Module 01 Showcase – Scoping Decision Pack: [Name TBD] PCOS Coach

*One page for the session showcase. Details: [product direction](product-direction.md) · [team charter](team-charter.md) · [business model](business-model-canvas.md) · [responsible-AI review](responsible-ai-review.md) · [discovery brief](discovery-brief.md) · [evidence ledger](../evidence-ledger.md) · [pivot brief](../00-pcos-pivot-brief.md)*

## The opportunity

PCOS affects an estimated 10–13% of women of reproductive age, and up to 70% are undiagnosed (E1). Lifestyle is the first recommended treatment, but there is no single best PCOS diet (E2), so women face conflicting advice. *That they give up because nothing fits their life is still assumption A1.*

**Problem statement (C1):** Women (18+) with PCOS struggle to turn "change your lifestyle" into daily meals and movement that fit their symptoms, culture and daily life, and give up within weeks.

**Who:** women 18+ in Germany with PCOS (D10). Demo profiles: Lena, 29, German food, nut allergy · Anna, 34, vegetarian, Indian food (D16).

## Why this, and not the alternatives

| Option | Verdict |
|---|---|
| **C1 Adaptive PCOS lifestyle coach** | **Selected** (61/80): highest learning value and AI rationale |
| C2 PCOS guideline Q&A | 54/80 → becomes the grounded chat (D13); fallback M1 |
| C0 Static dietitian plan + period app | 51/80 → **baseline**, built in as comparison mode (M2) |
| C3 Cycle & symptom companion for doctor visits | 50/80 → becomes the period tracker (D12); fallback M5 |

Only a much heavier Feasibility weight (6 instead of 2) would put C2 ahead. C1's lead depends on A1.

## Team

Team of 3: **Dhanya** (Product Owner + Safety & Quality Lead), [Data/Business lead – name TBD], [UX lead – name TBD]. Capacity: 60 person-days raw.

## Business logic (fragile points)

Freemium for women with PCOS. Partners: gynaecology practices, insurers (prevention), employers (women's health benefits). Long-term DiGA needs medical-device certification and study evidence (E9, E12). **No payer evidence yet (A5).** The biggest costs are clinician review and evaluation; chat as home screen makes LLM cost scale with use.

## The responsible-AI constraints that changed our scope

- AI only **recommends**; a **rule layer outside the LLM** blocks unsafe output (D2).
- **No fertile-day or ovulation predictions, no contraception** (D12, E23). Plan adapts to **logged symptoms**, not predicted phases (E19).
- **Chat answers only from sources**, otherwise "I don't have a reliable source for that"; no supplement or medication advice (D13, E22).
- **Weight optional, no calorie numbers**, eating screening first (D5, E3).
- **Kaggle PCOS data:** descriptive only, 177 of 541 PCOS-positive, never used to diagnose (D15, E20).
- Health and cycle data treated as GDPR Art. 9; MDR/AI Act flagged for specialist review (E9).
- **Decision: proceed with conditions** (clinician review, language test, provider terms).

## What discovery must answer

1. **Q1:** Why do women actually stop after diagnosis? Is it fit (A1), or information, motivation, time or money?
2. **Q2:** Do women already log symptoms, and would they keep doing it (A10)?
3. **Q3–Q6:** trust in sources, chat vs. plan, what they ask their gynaecologist, who pays.

**We stop or reframe if** <50% name fit as a main barrier (→ M1/M4), women won't log symptoms (→ drop symptom adaptation), doctor-visit prep is the main pull (→ M5), or the clinician can't approve safe rules (→ stop).

## Showcase checklist

- [x] Why now: common condition, lifestyle is first-line, no single diet, generic tools don't adapt (to be tested)
- [x] Problem understandable without the feature
- [x] Target group reachable [TEAM TO CONFIRM contacts]
- [x] Current alternative represented (C0 / M0 / M2)
- [x] Responsible-AI constraints changed scope (no predictions, grounded chat, no calorie numbers, rule layer)
- [x] Discovery ends in a real decision (prototype / research first / reframe / stop)
