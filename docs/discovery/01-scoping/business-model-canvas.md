*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/01-scoping/business-model-canvas.md).*

# 02 – Draft Business Model Canvas – [Name TBD] PCOS Coach

*Lesson: [02-draft-business-model](../../01-ai-product-scoping/02-draft-business-model.md) · Template: [business-model-canvas.md](../../templates/business-model-canvas.md) · Source of truth: [pivot brief §11](../00-pcos-pivot-brief.md)*

Tags: **[Ev]** evidence · **[Inf]** inference · **[As]** assumption · **[Dec]** decision.
This canvas is a map of hypotheses, not a proven business.

## Four lenses: where is it fragile?

| Lens | Current state | Fragility |
|---|---|---|
| Desirability | Common condition (E1), lifestyle is first-line (E2), but the real barrier is unknown (A1) and PCOS apps already exist (E13) | **High** |
| Viability | Freemium for users, partners named, but no payer evidence (A5) | **High** |
| Feasibility | Public data (E21, E24) and one condition make rules + recommender + RAG buildable; cold start and ~1% German/Indian recipes (E21) | Medium |
| Responsibility | Health and cycle data (E25, proposed), ED risk (E3), supplements (E22), fertility (E23), medical-device question (E9) | Medium–High, manageable with scope cuts |

## Canvas

| Canvas block | Current hypothesis | Support or source | Confidence |
|---|---|---|---|
| **Customer segments** | *User:* women 18+ in Germany diagnosed with PCOS (D10), told to change their lifestyle. *Possible buyers (separate!):* the user (freemium upgrade); health insurers (prevention programmes); employers (women's health benefits); long-term insurers via DiGA. *Channel partner:* gynaecology practices. *Affected non-users:* family members who eat the same meals (Anna); the gynaecologist. | E1 [Ev] for size; buyers A5 [As] | Low for buyers |
| **Value propositions** | "A personal meal and movement plan that fits your PCOS goals, home cuisine, diet, budget and time. It adapts every week to your check-ins and logged symptoms and explains every recommendation with a guideline source. Lifestyle support alongside your doctor, not treatment." Outcome: she keeps a lifestyle change long enough to feel steadier energy and fewer cravings. *Added 14 Dec ([pivot brief §12](../00-pcos-pivot-brief.md)):* a short weekly article that explains the "why" with sources and is kept up to date with new studies; simple logs for movement, steps and daily symptoms; reminders she chooses. | Lifestyle first, no single best diet (E2) [Ev]; fit and source preference A1–A3 [As]; articles read A14 [As]; reminders accepted A15 [As] | Low |
| **Channels** | Gynaecology practices hand it over after diagnosis; PCOS communities; app stores; insurer and employer benefit portals; later DiGA prescription. | [As] All untested | Low |
| **Customer relationships** | Self-service chat + weekly loop (plan → check-in + symptom and activity log → adapt → explain); weekly article; opt-in reminders with neutral text, at most 2 per day (D26); safety stops route to the doctor; no streaks, badges or rankings (D28). | [Dec] D2, D12, D13, D26, D28 | Medium |
| **Revenue or value capture** | *Free tier:* chat coach + basic plan + period log [As]. *Premium:* adaptive weekly plan, swaps, shopping list; price [TEAM TO FILL, untested]. *B2B:* insurer prevention programme or employer licence [As]. *Long-term:* insurer-paid DiGA, which needs medical-device certification and study evidence (E9, E12). | A5 [As] | Low |
| **Key activities** | Maintain the PCOS rule set with a clinician; curate the RAG corpus (E24, E17); recipe and nutrient pipeline; recommender training and **evaluation** (150 personas, fairness slices, D14); **editorial work: write and human-review a weekly article and, from Next, a monthly literature watch where AI drafts and a reviewer approves every update** (D25, A17); safety monitoring; user support. | [Inf]; D25 | Medium |
| **Key resources** | PCOS rule layer; guideline corpus (E24, E1, E17); Food.com ratings (E21) + USDA/Open Food Facts nutrients; LLM provider; clinician/dietitian advisor; 3-person team. | E21, E24 [Ev] | Medium |
| **Key partners** | Clinician/dietitian advisor [TEAM TO CONFIRM]; LLM + EU hosting provider; data sources (Food.com, USDA, OFF); later gynaecology practices, insurers, employers, patient groups. | [As] | Low–Medium |
| **Cost structure** | LLM + embedding calls for chat, weekly plan and check-in; data cleaning and added German/Indian recipes; **clinical review time**, now including **editorial review of articles and literature-watch updates** (D25, A17); evaluation runs after every rule/model/prompt change; GDPR-compliant EU hosting for Art. 9 data; security; regulatory assessment (E9); support. | [Inf] | Medium |

## Making AI economics visible

| Cost driver | Why it matters for the coach |
|---|---|
| Per-user LLM calls | Chat is the home screen, so calls scale with usage, not just with one plan per week [Inf]. Use retrieval + a smaller model for chat; ranking is done by the recommender, not the LLM. |
| Evaluation | Every rule, prompt or model change re-runs the same 150-persona safety set, the grounding questions (G3) and the fairness slices (G2). |
| Human review | Clinician time is the scarcest resource. Keep the rule set small and reviewable. Articles add a recurring cost: every article and every literature-watch update needs a reviewer before publishing (D25). A monthly cadence is assumed to be sustainable (A17), not tested. |
| Data | German and Indian recipes are ~1% of Food.com (E21). Adding curated recipes with nutrients is a real cost (pivot brief §10, Next). |
| Cost of wrong output | A nut recipe for Lena, a supplement suggestion (E22) or a diet-style message to someone with an eating disorder (E3) costs trust and can cause harm. That is why safety rules sit *outside* the LLM (D2). |
| Hosting/compliance | Health and cycle data → EU hosting, encryption, DPA and no-training terms with the LLM provider; may rule out some providers. |

## Value Chain Check

| Actor | Gives | Receives | Why they participate | Evidence or assumption |
|---|---|---|---|---|
| Woman with PCOS | Profile, symptom log, weekly check-ins, time | Fitting plan, sourced answers, adaptation | Wants steadier energy, fewer cravings, a plan she can keep | A1 [As] |
| Gynaecologist / practice | Diagnosis, recommendation of the app | Patient with lifestyle support between visits | Little time for lifestyle coaching | E11 [As] |
| Dietitian | Rule review, content | Scalable support between sessions (M4 option) | — | [As] |
| Insurer (prevention) / employer | Payment | Prevention outcomes; women's health benefit | Prevention economics, employer attractiveness | A5 [As] |
| Family (e.g. Anna's household) | Eats the meals | Recipes the household accepts | — | [As] |

## Current Alternative

- **How the problem is handled today:** gynaecologist's leaflet or verbal advice; Google, Instagram/TikTok "PCOS diets"; ChatGPT (E16); period apps without coaching (Clue, Flo); PCOS apps, mostly US-focused with paid tiers (E13); a dietitian if available (M0). *[To verify in interviews.]*
- **Why people tolerate that alternative:** free, familiar, already installed. *[As]*
- **Evidence of willingness to change or pay:** none yet. **Key interview question (Q6).**

## Assumption Register (top 5 to validate)

| # | Assumption | Impact if wrong | Uncertainty | How to investigate |
|---|---|---|---|---|
| 1 | A1: The barrier is the lack of a fitting, adaptive plan (not motivation, money or time) | Critical: the mechanism is wrong | High | Recent-behaviour interviews (Q1) |
| 2 | A10: Women will log period and symptoms regularly | High: no data for adaptation; competes with Clue/Flo | High | Past tracking behaviour (Q2); prototype |
| 3 | A9: Food.com ratings predict what women in Germany will enjoy | High: plans don't look like their food | High | Cold-start + cuisine fairness slices (G2); food-choice questions |
| 4 | A5: Someone pays (user, insurer, employer, practice) | High for the business, low for the capstone | High | Payer questions (Q6); desk research on prevention budgets and DiGA (E12) |
| 5 | A3: A "why + source" explanation increases trust and action | Medium: RAG is less valuable | Medium | Prototype with vs. without explanation (M2 mode) |

## Contradictions and Decisions

| Tension or contradiction | Why it matters | Current decision | Revisit when |
|---|---|---|---|
| Insurer payment (DiGA) needs medical-device status (E9, E12), but a wellness intended purpose avoids it | Business model vs. regulatory burden | Capstone = "lifestyle support alongside your doctor", no diagnostic, treatment or fertility claims [Dec] | Before any real launch (L-5) |
| Users expect fertile-day predictions from period apps; a contraception app is a Class IIb device (E23) | Expectation vs. regulation | No fertile-day or ovulation predictions (D12) | Only with regulatory advice |
| Personalisation needs symptom and cycle data, but minimisation is safer | Privacy vs. value | Collect only what a rule or adaptation actually uses (see [RAI review](responsible-ai-review.md)) | After rule set is final |
| A weight goal helps some users, but can trigger disordered eating (E3) | Harm vs. outcome | Weight optional; calorie floor internal only, never shown (D5) | After clinician review |
| Freemium free tier vs. LLM cost per chat | Viability | Free tier limits to be set [TEAM TO FILL] | After cost estimate |

## AI review prompt used

> "Review this Business Model Canvas as a skeptical product and operations partner…" (see the lesson). Result logged in [ai-collaboration-log.md](../ai-collaboration-log.md).
