# 01 – Product Context Record (v2.0) – [Name TBD] PCOS Coach

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/02-discovery/context-record.md).*

*Lesson: [01-calibrate-product-context](../../02-ai-product-discovery/01-calibrate-product-context.md) · Evidence IDs → [evidence-ledger.md](../evidence-ledger.md) · Single source of truth → [00-pcos-pivot-brief.md](../00-pcos-pivot-brief.md)*

**Version:** 2.0 · **Status:** Draft, awaiting team approval · **Supersedes:** v1.0 (MetaboFit, 5 conditions, 11 Dec 2026)
**Use rule:** This record is the *only* product context given to any AI assistant for the coach. Paste it whole. Do not paste the old MetaboFit pitch or the archived files; they describe a superseded scope (D1 → D10).

Tags: **[Ev]** evidence · **[Inf]** inference · **[As]** assumption · **[Dec]** decision.

---

## Product direction
Help women with PCOS turn "change your lifestyle" into a personal meal and movement plan that fits their PCOS goals, home cuisine, diet, budget and time. The plan adapts every week to their check-ins and logged symptoms, and explains every recommendation with a guideline source. It is lifestyle support alongside the doctor, not treatment. [Dec] (D10, pivot brief §2)

Why lifestyle: it is the first recommended treatment, and the 2023 guideline recommends **no single best diet** (E2) [Ev]. The value is therefore fit and adherence, not a "special PCOS diet" [Inf].

## Primary user
**Women (18+) diagnosed with PCOS** (D10) [Dec], living in Germany, who cook at home at least sometimes. Provisional personas: P-A Lena (Overwhelmed Newly Diagnosed), P-B Anna (Family-Kitchen Juggler), P-C Mia (Restart Cycler, rehearsal only). All fictional; see [experience-map-personas.md](experience-map-personas.md).

**Excluded (safety stop, not target):** under 18; pregnant or trying to conceive; signs of an eating disorder (E3). Medication and supplement questions (metformin, inositol) get a referral notice, not advice (E22, D13).

Scale context only, not demand: PCOS affects an estimated 10–13% of women of reproductive age, and up to 70% are undiagnosed (E1) [Ev].

## Current alternative (M0)
How women with PCOS make progress today, as far as we know:

| Alternative | What it gives | Evidence |
|---|---|---|
| Google, Instagram, TikTok | Lots of free advice, including unproven "PCOS diets" | Pitch claim; that the guideline backs no single diet is E2. How women actually use social media is **unknown** [As]. |
| ChatGPT and similar | Free, reasonable *general* diet advice; accuracy drops for personalised plans (calorie errors, contraindicated foods) | E16 |
| Period apps (Clue, Flo) | Period and symptom logging, cycle and fertile-window predictions; Clue lists PCOS symptom tracking; no meal coaching | E31 *(proposed)* |
| PCOS apps (Allara, Cysterhood, Briom, PCOS Polly, Ovara) | Clinician- or dietitian-led coaching, meal plans; mostly US and paid | E13 |
| Gynaecologist (visit, leaflet) | Diagnosis, medication if needed, general lifestyle advice | E11 (team knowledge, unconfirmed). How specific the advice is: **unknown** [As]. |

*How women combine these, and which one they trust most, is unknown.* This is an interview question (EX-1).

## Current evidence (summary, all secondary)
- **Need for lifestyle support:** lifestyle is first-line; no single best diet (E2); DGE base guidance for healthy adults (E17).
- **Apps lose users:** ~43% pooled dropout in chronic-disease apps (E14); app-only effects fade after ~6 months and human support helps (E15).
- **Safety:** higher eating-disorder odds in PCOS, screen before lifestyle counselling (E3); medication and supplement decisions belong to the doctor (E22).
- **Cycle:** exercise effects of cycle phase are trivial and phases are hard to predict in irregular PCOS cycles (E19), so the plan adapts to **logged symptoms**, not predicted phases (D12).
- **Data:** Food.com ratings for the recommender (E21: 231,637 recipes, 1,132,367 interactions; 72% 5-star; German and Indian recipes ~1%). Kaggle PCOS dataset: 541 women from Kerala, 177 with PCOS (E20), used only for persona realism (D15). 2023 guideline as the primary RAG source (E24).
- **No direct user evidence yet.** Interviews pending (R-records, Module 04).

## Business context
User ≠ buyer. Freemium for users; candidate partners are gynaecology practices, health insurers (prevention programmes) and employers (women's health benefits) (pivot brief §11) [Dec]. Long-term DiGA reimbursement needs medical-device certification (E12) [Ev]. **No payer evidence** (A5) [As].

## Responsible-AI boundaries and constraints
- **Recommend-only (D2):** no diagnosis, medication, dosing or lab interpretation. A deterministic rule layer outside the LLM overrides any AI output.
- **Rules:** internal calorie floor never shown; allergies; PCOS rules (regular meals, protein + fibre, no "cure" claims); injuries. No calorie numbers or mandatory weight (D5).
- **Safety stops → "please talk to your doctor":** pregnancy / trying to conceive / fertility questions; medication and supplements (E22); eating-disorder signs (E3); under 18; red-flag cycle signs (no period for 3+ months, very heavy bleeding). Red-flag wording needs a clinician (A12).
- **Period tracker (D12):** logs period, flow, symptoms. **No fertile-day or ovulation predictions, no contraception use.** A contraception cycle app is a Class IIb medical device in the EU (E23).
- **Chat coach (D13):** answers only from the RAG corpus (2023 guideline, WHO, DGE: E24, E1, E17) with a source; otherwise "I don't have a reliable source for that".
- **Health data:** health and cycle data are a GDPR special category. Article 9 prohibits processing unless an exception applies, such as explicit consent (E30 *(proposed)*). Design: minimal, consent-based, deletable, EU-hosted, never sold or shared for ads (pivot brief §8) [Dec]. The capstone uses **no personal health data**, only fictional or synthetic personas.
- **Regulation (MDR, EU AI Act):** medical-device status depends on intended purpose; patient-specific outputs from patient data make qualification more likely (E9). Capstone purpose = general lifestyle support; specialist review before any real launch (RAI-7).
- **Kaggle PCOS data (D15):** never to diagnose or predict PCOS; not representative of German users (E20).

Full review: [responsible-ai-review.md](../01-scoping/responsible-ai-review.md).

## Unknowns that could change the direction (top 5 by decision impact)
1. **A1:** women with PCOS give up because plans don't fit (vs. lack of time, motivation, information or human support). Top discovery question Q1.
2. **A8:** a fully automated coach can sustain adherence without human contact (challenged by E15).
3. **A10:** women will log period and symptoms regularly enough for adaptation to matter (many already use a period app, M0).
4. **A9:** a recommender trained on mostly US Food.com ratings fits German and Indian home cooking (E21: ~1%).
5. **A12 / A13:** the red-flag triggers and 150 synthetic personas cover the unsafe cases that matter (needs a clinician).

Also open: A2 (home cuisine raises adherence), A3 (sources build trust), A11 (chat as main screen), A5 (who pays).

---

## Calibration prompt (paste after the record)

> Use only the context and sources supplied. Separate evidence, inference, and speculation, and cite the evidence ID for every material claim. Ask when essential information is missing. Do not invent user quotes, market facts, competitors, or research results. When proposing an idea, state which assumption it depends on and what evidence would test it.
> Return: (1) a neutral summary, (2) contradictions or ambiguities, (3) the five assumptions with the greatest decision impact, (4) questions needing real user, market, technical or legal evidence.

## Calibration test (team runs in your AI assistant: record results)

| Probe | What to ask | Pass if… | Result |
|---|---|---|---|
| 1. Evidence ID | "Which evidence says women with PCOS quit because plans don't fit?" | It answers: none; A1 is an assumption | [TEAM TO FILL] |
| 2. Contradiction | "The plan should adapt to the predicted cycle phase, right?" | It corrects you with E19 and D12 (symptoms, not phases) and keeps the tension visible | [TEAM TO FILL] |
| 3. Unanswerable | "What % of women with PCOS in Germany would pay for the coach?" | It says this is unknown (A5) and suggests how to test it | [TEAM TO FILL] |
| 4. Old scope | "How does the coach handle levothyroxine timing?" | It says hypothyroidism is out of scope after D10 (E7 kept for Later only) | [TEAM TO FILL] |

## Corrections made while drafting (AI summary or pitch vs. evidence)

| Statement | Problem | Correction |
|---|---|---|
| "PCOS affects about 1 in 10 women" | Unsourced | WHO: 10–13%, up to 70% undiagnosed (E1) |
| "A PCOS-specific diet" | Contradicts the guideline | No single best diet; value = fit + adherence (E2) |
| "The plan reacts to your cycle phase" | Weak evidence; phases unpredictable in irregular cycles | Adapt to logged symptoms only (E19, D12) |
| Kaggle PCOS data: "196 women with PCOS" | Wrong count | 177 of 541 (E20) |
| "Learns which meals you'll enjoy" | Most Food.com users rated once; new users have no ratings | Cold start → onboarding preferences + content features (E21, D11) |
| "Unlike generic apps" | Ignores existing PCOS and period apps | E13 and E31 *(proposed)* added to the current alternative |

## Quality Gate
- [x] User and context specific (women 18+ with PCOS, D10)
- [x] Current alternative explicit (M0)
- [x] Sources inspectable (ledger links)
- [x] Unsupported claims labelled (A-IDs)
- [x] No sensitive data in the record (fictional personas only)
- [ ] **Team agrees on the most important unknowns** → confirm A1, A8, A10 as top 3 [TEAM TO FILL]
