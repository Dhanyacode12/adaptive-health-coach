# Survey – Living with PCOS/PMOS: food, movement and everyday life (~7 min)

*v2, 15 Dec 2026 (SB-006, issue #6) · Decision D29 · German participant text: [survey-de.md](survey-de.md) · Works together with the [interview guide v3](interview-guide.md) · IDs → [pivot brief](../00-pcos-pivot-brief.md) · [evidence ledger](../evidence-ledger.md)*

> **What changed from v1 (14 Dec):** v1 took 12–15 minutes on a phone (17 functions × 2 Kano questions + ~25 other questions), which costs answers. v2 keeps only the questions we use in the analysis. Its Kano check covers 8 functions, the ones the MVP and roadmap decisions depend on. Deeper "why" questions stay in the interviews.
> **Ethics pass:** calorie counting, weight and body measures are removed completely, wording is neutral, and support contacts are on every page (see [Ethics check](#ethics-check-what-we-did-and-why)).
> **Cut:** C5, C6, E4, E5, E6, G1, G2, Kano K7–K10, K12–K14, K16, K17. IDs are unchanged, so v1 notes still line up. The interview card sort keeps the wider function list (without calorie counting).

**Job of this survey:** two parts.
1. **How common are the problems?** Why plans were dropped, where women get information, what they already track (sections D–E).
2. **Which functions matter?** Sort 8 functions into *needed / adds value / delights / doesn't matter / puts people off*, using a Kano block (section F).

The interviews explain *why*; the survey shows *how many*. Neither decides alone; see [How we decide](#how-we-decide-keep-cut-or-investigate-a-function).

**Who takes part:** people aged 18+ diagnosed with PCOS/PMOS. Screening is on diagnosis and age, not on gender.

**Target:** 60–100 complete answers. The minimum for directional results is 40. Results are **directional, not representative**, because the sample is self-selected through communities.

**Name:** PMOS (polyendocrine metabolic ovarian syndrome) is the new name for PCOS, announced in 2026 (E54), but many women still only know "PCOS". So the welcome text says **PCOS/PMOS** once, explains the new name, and says that the survey uses **PMOS** from then on.

---

## Before you launch: setup checklist

- [ ] **Tool: [Tally](https://tally.so/)** (decided 15 Dec 2026). Company in Belgium, form data stored in Europe, free, conditional logic included ([Tally and GDPR](https://tally.so/help/gdpr)). SoSci Survey was tried and dropped: too complex to build in the time we have. Avoid US tools (Google Forms, Typeform) for health data.
- [ ] **Language: English only for the first launch.** The German text is ready in [survey-de.md](survey-de.md) with the same IDs; if we add it later, duplicate the Tally form, translate it, and share both links ("Deutsch: … / English: …").
- [ ] **Anonymous:** switch off IP logging, cookies and e-mail collection. **No** questions for name, e-mail, birthday or postcode.
- [ ] **Interview sign-up is a separate form.** The thank-you page links to a second form that asks only for a first name or alias and a contact address. This keeps survey answers anonymous.
- [ ] **Consent screen** (section A) is mandatory. "No" ends the survey.
- [ ] **Screen-outs:** under 18, no PCOS/PMOS diagnosis, or pregnant now → a polite end page with a thank-you and the support contacts.
- [ ] **Support contacts on every page:** a small footer link, "Need support? →", that opens the contacts from section H, in both languages.
- [ ] **Deletion:** the consent text says answers are deleted when the project ends. GDPR asks us to say how long data is kept, or the rule for it, so we give the rule instead of a date. Team: delete the survey data and all exports by [TEAM TO SET internal date] and tick it off here.
- [ ] **Outside review (if possible):** ask PCOS Selbsthilfe Deutschland e.V. (E44) or a dietitian to look over the questions before launch.
- [ ] **Pilot with women with PCOS/PMOS:**
  - 2 people complete it on a phone, in their language, and say aloud what's unclear.
  - Ask each of them: "Did anything feel judging or upsetting?"
  - Fix the wording, then launch.
- [ ] **Distribution:**
  - Only with permission from group admins or organisers, e.g. ask PCOS Selbsthilfe Deutschland e.V. (E44).
  - University and bootcamp channels, and team networks (second degree).
  - **No** cold DMs.
- [ ] **Open for 7–10 days.** Close it earlier only if you have 100 answers.
- [ ] **Never paste raw answers into an AI tool.** Only aggregated tables, or open-text answers with health details removed ([research-assistant instructions](research-assistant-instructions.md)).

**Rules used for every question (team only, not shown to participants):**
- Ask about **past behaviour** before opinions.
- No "would you pay" questions.
- **No questions, answer options or examples about weight, BMI, body measurements or calories.** No questions about lab values, medication, fertility or eating-disorder history.
- Every question can be skipped, except consent and screening. Sensitive questions also offer "Prefer not to say".

## Ethics check: what we did and why

PCOS/PMOS is linked to a higher risk of disordered eating (E3), and many women have been judged about food and their bodies. The survey must not add to that, and it must be shaped by women with PCOS/PMOS, not only designed *for* them.

| Risk | What we did |
|---|---|
| Triggering calorie or weight thinking | No calorie counting (v1 had it as a Kano item, K16), no weight, no BMI, no body measures anywhere, not even in examples. We never show calorie numbers in the product either (D5). |
| Shame or blame | Neutral wording: "It didn't help the way I hoped" instead of "I didn't see results"; no "healthy/unhealthy", "bad food", "discipline", "cure". Specific diets are not named. |
| Distress while answering | Content note on the welcome page; every question can be skipped; "Prefer not to say" on sensitive questions; support contacts on every page. |
| Building *for* women, not *with* them | The welcome text says how answers shape what we build. The pilot is done by women with PCOS/PMOS. Outside review by a patient organisation or dietitian, if possible. |
| Privacy | Anonymous, EU-hosted, separate interview sign-up, deletion date, no personal health information about team members in the text. |

---

## A. Welcome and consent

> **Hi! We're a team of three in the neuefische AI Product Management bootcamp, and this survey is part of our final (capstone) project.** We're designing an app idea for women and everyone with PCOS/PMOS. It supports everyday life with food and movement, alongside your doctor, not instead of them. We're building it together with people with PCOS/PMOS: their stories in interviews and this survey decide what we build, and what we leave out.
>
> *PMOS (polyendocrine metabolic ovarian syndrome) is the new name for PCOS since 2026, because the condition affects hormones and metabolism in the whole body, and many people with it have no ovarian cysts. In this survey, we simply say PMOS.*
>
> - This anonymous survey takes about 7 minutes.
> - We **don't** ask for your name or medical details such as test results, medication or fertility.
> - Some questions are about food and eating habits. You can skip any question or stop at any time.
> - This is a non-commercial student project. Your answers are used only for this project and are deleted when the project ends.
> - This is not medical advice. If anything here brings up difficult feelings, the "Need support?" link at the bottom of every page has contacts.

**A1.** I am 18 or older, I agree to take part, and I agree that my answers about my PMOS and my everyday life are used for this project. *(Explicit consent under GDPR Art. 9, E25)*
- Yes, I agree → continue
- No → end page

## B. Screening

**B1.** How old are you?
- Under 18 → end page · 18–24 · 25–29 · 30–34 · 35–39 · 40–44 · 45+

**B2.** Has a doctor told you that you have PMOS?
- Yes
- I suspect it but have no diagnosis → end page: "Thank you! This survey is for people with a diagnosis. If you think you might have PMOS, a gynaecologist or GP can help."
- No → end page

**B3.** Are you pregnant at the moment?
- No · Prefer not to say → continue
- Yes → end page: "Thank you! Our idea is not designed for pregnancy, so we won't ask you more."

## C. About you and your PMOS

**C1.** How long ago were you diagnosed?
- Less than 6 months · 6–12 months · 1–3 years · More than 3 years

**C2.** Where do you live?
- Germany · Austria · Switzerland · Other EU country · Other

**C3.** What food do you mostly cook or eat at home? *(up to 2)*
- German · Eastern European · Southern European / Mediterranean (e.g. Italian, Greek) · Turkish · Arabic · North African · West African · Indian / South Asian · East Asian · Other: ___

**C4.** How do you eat? *(multiple)*
- No restrictions · Vegetarian · Pescetarian · Vegan · Halal · Kosher · Gluten-free · Lactose-free · Allergy or intolerance (no details needed) · Other: ___ · Prefer not to say

## D. What you've tried

**D1.** Since your diagnosis, have you tried to change how you eat or move because of PMOS?
- Yes, several times · Yes, once · No → skip to E · Prefer not to say → skip to E

**D2.** What did you try? *(multiple)*
- A plan from a doctor or dietitian · A diet from social media · An app · A book or website · A plan from ChatGPT or another AI · More exercise or a sports programme · Leaving out certain foods (e.g. sugar, dairy, gluten) · Other: ___

**D3.** Think of the **last** change you tried. How long did you keep it up?
- Less than 2 weeks · 2–4 weeks · 1–3 months · More than 3 months · I'm still doing it

**D4.** If you stopped or changed it, what were the main reasons? *(up to 3)*
- Took too much time
- Too expensive
- Didn't fit my food, culture or family meals
- Too strict, or felt like a punishment
- It didn't help the way I hoped
- Confusing or conflicting advice
- Life got busy, or stress
- I felt bad about myself or guilty
- Physical symptoms (tiredness, pain, cravings)
- No one to support me or check in with me
- Other: ___
- Prefer not to say

**D5.** What helped you **most** to keep going, if anything? *(open text, optional)*

## E. Information and tracking

**E1.** In the last 3 months, where did you look for information about PMOS and food or movement? *(multiple)*
- Doctor / gynaecologist · Dietitian · Instagram · TikTok · YouTube · Google / websites · ChatGPT or another AI chat · A PMOS app · A period app · Friends / family · Online groups or forums · Books · I didn't look

**E2.** How much do you trust what you find online about PMOS and food?
- Not at all · A little · Somewhat · Mostly · Fully

**E3.** Which of these do you **currently** track on your phone? *(multiple)*
- Period dates · Symptoms (e.g. cramps, mood, energy) · Steps · Workouts or sport · Food · Sleep · Nothing · Prefer not to say

**E7.** At your last doctor or gynaecologist visit, did food or movement come up?
- Yes, and I got practical advice · Yes, but only general advice · No · I haven't had a visit since my diagnosis · Prefer not to say

## F. Which functions matter? (Kano block)

> **Instructions shown to participants:** "Below are 8 possible functions of an app for people with PMOS. For each one, we ask two short questions: how you'd feel if the app **had** it, and how you'd feel if it **didn't**. There are no right answers. Go with your first feeling."

Each function gets two questions with the same five answers:

- **Functional:** "If the app **has** [function], how do you feel?"
- **Dysfunctional:** "If the app does **not** have [function], how do you feel?"
- **Answers:** *I'd like it* · *I expect it* · *I don't mind* · *I can live with it* · *I'd dislike it*

| # | Function (wording shown to participants) | Links to |
|---|---|---|
| K1 | A weekly meal plan made for you: your cuisine, diet, budget and cooking time | M3, N-2 |
| K2 | A chat where you can ask questions about PMOS, food and movement | D13, M1 |
| K3 | A short explanation with a trusted source for each suggestion ("Why this?") | H2, A3 |
| K4 | A period tracker (dates and flow) | D12 |
| K5 | A daily symptom tracker (energy, cravings, mood, sleep, cramps…) | A-5 |
| K6 | Your meal and movement plan adapts to your symptoms and to how your week went | H3, N-4 |
| K11 | Reminders and notifications (e.g. for your weekly check-in) | A-6, A15 |
| K15 | A food scanner: take a photo of your meal and get friendly tips, e.g. what's already good about it, what you could add next time and why that helps with PMOS | L-1, prototype "Food scanner" |

*Tally can't randomise page order, so all participants see the 8 functions in the same order. Mention this possible order effect in the write-up.*

**F2.** Of these functions, which **3** would matter most to you? *(choose up to 3)*

**F3.** Is there anything you'd **need** from an app like this that isn't on the list? *(open text)*

**F4.** Is there anything that would make you **not** use an app like this? *(open text)*

## H. Thank you (and the "Need support?" page)

> **Thank you!** Your answers help us decide what to build, and what *not* to build.
>
> **Want to tell us more?** We're looking for people with PMOS for an online conversation of 40–60 minutes. → [Link to separate sign-up form]. It is not connected to your answers here.
>
> **If anything brought up difficult feelings about food or your body:**
> - BIÖG eating-disorder information line 0221 892031 (Mon–Thu 10–22, Fri–Sun 10–18) · essstoerungen.bioeg.de (E42)
> - TelefonSeelsorge 0800 111 0 111 or 0800 111 0 222, free, anonymous, 24/7 (E43)
> - In an emergency: 112

---

## Analysis plan

**1. Kano categories.** Classify each answer pair with the standard Kano table. Rows are the functional answer ("has it"), columns the dysfunctional answer ("doesn't have it").

| Has it ↓ / Doesn't have it → | Like | Expect | Don't mind | Live with | Dislike |
|---|---|---|---|---|---|
| **Like** | Q | A | A | A | O |
| **Expect** | R | I | I | I | M |
| **Don't mind** | R | I | I | I | M |
| **Live with** | R | I | I | I | M |
| **Dislike** | R | R | R | R | Q |

**M** = must-be (expected; missing it disappoints) · **O** = one-dimensional (more is better) · **A** = attractive (delights, not expected) · **I** = indifferent · **R** = reverse (puts people off) · **Q** = questionable (contradictory answer, excluded).

**2. Per function, report:**
- the most frequent category;
- the % of each category;
- **better** = (A + O) / (A + O + M + I);
- **worse** = −(O + M) / (A + O + M + I).

Plot the 8 functions on a better/worse chart.

**3. Segments** (only if a segment has ≥ 15 answers):
- diagnosed < 12 months vs. longer (P-A);
- non-German home cuisine (P-B);
- tried ≥ 2 changes (P-C);
- tracks period dates (E3).

**4. Open text (D5, F3, F4):** code into themes with the interview themes (same codebook). Remove any health details before any AI-assisted clustering.

**5. How common are the problems:** report D4 (reasons for stopping), E1 (sources), E3 (tracking) and E7 (doctor advice) as % of respondents, always with *n*.

## How we decide: keep, cut or investigate a function

Each function gets one verdict. It must be backed by **both** sources, or marked "investigate".

| Survey (Kano) | Interviews | Verdict |
|---|---|---|
| M, O or A, and in many top-3 picks (F2) | Linked to a real problem in **≥ 3 of 10** interviews | **Keep** (in the MVP if capacity allows) |
| M, O or A | Rarely or never linked to a real problem | **Investigate**: liked in theory, maybe not used. Watch behaviour in the pilot. |
| I (indifferent) | No real problem behind it | **Cut or move to Later** |
| R (reverse) ≥ 25% | Negative stories (guilt, pressure, privacy) | **Cut**, or redesign and re-test (e.g. notifications) |
| Split by segment (e.g. A for P-B, I for others) | Segment-specific stories | **Keep as optional / settings**, not default |
| Not on the list but in F3 + ≥ 3 interviews | — | **New candidate:** add to the board as "to validate" |

Functions not in the survey (activity tracker, steps, articles, doctor summary, dietitian, community, fertility predictions) are judged on the interview card sort alone and stay "investigate" until there is more evidence.

**Pre-registered expectations** (written down before any data, so we can't fool ourselves):
- K3 "Why this?" → M or O (H2).
- K11 notifications → split (A15).
- K15 food scanner → the survey decides whether there is "strong user pull", the first condition for moving it from Later into the plan (L-1, A6).
- [TEAM: add your own expectations for K1, K2, K4, K5 and K6 before launch.]

**Write-up:** results go into the [pattern table](pattern-table-and-hypotheses.md) (with *n*) and the [research readout](research-readout.md). Feature changes go into the [MVP feature list](../05-roadmap/mvp-feature-list.md) and onto the [GitHub board](https://github.com/users/Dhanyacode12/projects/8), each with its survey and interview evidence.
