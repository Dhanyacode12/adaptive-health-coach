# Real-User Research Plan – PCOS coach

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/04-research/research-plan.md).*

*Lesson: [03-plan-real-user-research](../../04-ai-user-research/03-plan-real-user-research.md) · Template: [research-plan.md](../../templates/research-plan.md) · IDs → [pivot brief](../00-pcos-pivot-brief.md) · [evidence ledger](../evidence-ledger.md)*

> **Status (14 Dec 2026):** plan ready, no real sessions run. 0 R-records, 0 X-records.

## Decision and Research Questions

- **Product decision:** continue with **M3** (adaptive AI coach: chat + plan + period log + weekly check-in) into the pilot plan, fall back to **M2** (static PCOS plan library), or reframe toward **M1** (guideline Q&A chat only), **M4** (M3 + dietitian) or **M5** (symptom log + doctor-visit summary).
- **Primary research questions:**
  1. Why do women with PCOS stop or change a food/movement plan? (EX-1, H1)
  2. Can they understand and trust a plan that explains itself with a source, and does that beat a plain plan? (EX-2, H2)
  3. Do they already log period and symptoms, and do they notice when the plan changes because of it? (EX-1 + EX-2, H3)
  4. Are the rules, stop wording, eating screen and 150-persona list clinically acceptable? (EX-3)
- **Hypotheses tested:** H1 (fit; A1, A2), H2 (trust; A3), H3 (loop; A7, A10). Also observed: A11 (chat as main screen).
- **Evidence that could change the direction:** see [decision thresholds](#decision-thresholds-set-before-any-session).
- **Not answered by interviews (other method or specialist):** medical correctness of rules → clinician (EX-3). How common a behaviour is → **the [survey](survey.md)** (directional, self-selected sample) or literature. Willingness to pay (A5) → desk research, later pricing test. Whether women log for ≥4 weeks → pilot (G4). MDR/GDPR classification → specialist (E9).

## Research approach: interviews + survey (D29)

| | Interviews (10) | Survey (60–100) |
|---|---|---|
| **Answers** | *Why* women stop, what real moments a function would help with, what's missing | *How many* have a problem or habit; which functions are must-be / attractive / indifferent / reverse (Kano) |
| **Can't answer** | How common something is | Why; whether people would really use a function |
| **Order** | 1–5 first → adjust survey → launch survey → 6–10 also probe survey surprises | Open 7–10 days, launched after interview 5 |
| **Decision use** | Each function must be linked to a real story in ≥3 of 10 interviews to be "Keep" | Kano category + top-3 votes; see the [decision table](survey.md#how-we-decide-keep-cut-or-investigate-a-function) |

**Suggested timeline (2 weeks):**
- Days 1–2: pilot interview + survey pilot (2 people).
- Days 2–5: interviews 1–5; translate the survey.
- Day 5: launch the survey.
- Days 6–10: interviews 6–10.
- Day 11: close the survey.
- Days 11–12: analysis + feature decision workshop (team of 3, 2 h).

## Research modes

| Question | Method | Sessions | Experiment |
|---|---|---|---|
| How do women handle food, movement and symptoms with PCOS today? | Recent-behaviour interview ([guide](interview-guide.md) sections 1–6) | 10 | EX-1 |
| Can they use and understand the prototype? Do explanation and adaptation matter? | Moderated task test, within-subject comparison M3 vs. M2, order alternated ([guide](interview-guide.md) sections 7–8) | Same 10 | EX-2 |
| **Which functions are needed, nice, unnecessary or off-putting? What's missing?** | **Feature card sort** in every interview ([guide §8b](interview-guide.md#8b-feature-card-sort-12-min--which-functions-does-the-app-need)) + **anonymous survey with Kano block** ([survey](survey.md)) | 10 interviews + 60–100 survey answers (min. 40) | Feature decision (D29) |
| How common are the problems, sources and tracking habits we hear about? | Anonymous survey ([survey](survey.md) sections C–E) | 60–100 answers | EX-1 (sizing) |
| Are the rules, red-flag wording, eating screen and persona list safe? | Structured expert review ([protocol](#expert-review-protocol-ex-3)) | 1–2 (clinician and/or dietitian) | EX-3 |

## Participant Profile

| Inclusion criteria | Exclusion criteria | Why it matters | Recruitment limitation |
|---|---|---|---|
| Woman, **18+**, told by a doctor that she has PCOS (self-reported, no proof asked) | Under 18 | Product scope (D10); under-18 is a safety stop in the product too | Undiagnosed women (up to 70%, E1) are not reached at all |
| Has tried to change food or movement because of PCOS at least once | Currently pregnant | H1 needs a real attempt to talk about | Pregnancy is a product stop; we don't research it |
| Cooks or plans meals at least sometimes | Currently in treatment for an eating disorder (stated in the invitation; we don't screen) | The plan is cooking-based | The ED safety segment is covered by EX-3, not by interviews |
| **Target mix:** ≥2 diagnosed in the last 12 months (like P-A); ≥2 who restarted diets several times (like P-C); ≥2 cooking a non-German home cuisine (like P-B); ≥2 who use a period app; ≥1 vegetarian | Team members; close friends or family of the moderator (may join only as pilot participant) | Covers the three personas and H1–H3 | Network may skew young, university-educated, German/English-speaking |
| | Health-care professionals (→ EX-3 instead) | Different role | |

**Sample gap record (fill after recruitment):** desired vs. actual mix: [TEAM TO FILL].

## Recruitment

- **Size:** **10 women** (D29, replaces 6–8 in D19). Enough to find recurring problems and to see which functions are linked to real stories, **not** enough for prevalence; that's the survey's job.
- **Recruitment from the survey:** the survey's thank-you page links to a **separate** sign-up form, so interview volunteers are not linked to their survey answers. Pick the 10 to fill the target mix below.
- **Channels (no paid panels unless the team decides otherwise; proposed D19):**
  1. Team network, second degree: friends of friends, not people close to the moderator.
  2. University and bootcamp community channels, with a short neutral invitation.
  3. PCOS communities **only with the moderator's or organiser's permission**, for example asking PCOS Selbsthilfe Deutschland e.V. whether it is willing to share the invitation (E44). Never post in closed groups without permission. Never recruit from comments or DMs.
- **Invitation wording (neutral):** "Student project: we'd like to hear how women with PCOS handle food and everyday life. 50 min, online or in person. No medical details needed." Don't describe the app or the coach.
- **Incentive:** none, or a small thank-you [TEAM TO DECIDE]. The same for everyone.
- **Dependent relationships:** if a participant knows the team, say explicitly that saying no is fine, and flag `rel=known` in the capture sheet.
- **Pilot:** 1 session first (a known person is acceptable here). Its records are kept but marked `pilot`.

## Research guide

→ [interview-guide.md](interview-guide.md) (v2), including the neutral task scenario, the prototype tasks for EX-2 and the [distress protocol](interview-guide.md#sensitive-topics-and-distress-protocol).

## Consent approach

Health and cycle information is **special-category data under GDPR Art. 9**. We rely on the participant's **explicit consent** for a specified purpose, confirmed in a clear statement (E40). We collect as little as possible.

**Consent sheet (sent in advance, read aloud and agreed before starting):**

- *Purpose:* a student project (neuefische AI PM bootcamp) about food and everyday life with PCOS. Your answers help us decide what to build.
- *What we need:* your experiences in your own words. **We don't need** your name in notes, test results, medication or supplement names, weight, fertility or pregnancy details, or your doctor's name. You can skip anything.
- *Explicit consent to health data:* "I agree that the team writes down what I choose to share about my PCOS and my experiences, for this project only." (Yes / No. Without a yes, we don't run the session.)
- *Recording:* **written notes only** by default. Audio only with a **separate** yes. Audio is used only to correct notes and deleted within 7 days. If recording, we don't say your name, and any identifiable health detail is left out of the transcript. Video and screen recording of your face: no.
- *Prototype:* you use a fictional profile card, never your own data.
- *Who sees it:* only our team of three. Notes use a code (P1, P2…). The code-to-name list is kept by one person, offline, separate from the notes, and deleted at the end of the project.
- *AI tools:* raw notes are **never** put into AI tools. Only anonymised excerpts with health details removed may be used for clustering (see [research-assistant instructions](research-assistant-instructions.md)).
- *Retention:* notes deleted by [TEAM TO SET, e.g. end of capstone + 1 month].
- *Your rights:* participation is voluntary. You can stop at any time without a reason, and ask for your notes to be deleted until [TEAM TO SET date].
- *Not medical advice:* nothing we show is medical advice. The app is a prototype.
- *Support:* if anything brings up difficult feelings about food or your body: BIÖG eating-disorder information line 0221 892031 (E42); TelefonSeelsorge 0800 111 0 111 / 0800 111 0 222, free, 24/7 (E43); emergency 112.

Agreement recorded as: "P# gave explicit consent on [date]; recording: yes/no".

## Evidence capture template

One row per observation or quote. Do **not** split one statement into several rows. Interpretation goes in its own column.

| Record ID | Participant code | Context (diagnosed ≤12 m / restart / cuisine / period app / rel flag / pilot) | Observation or direct quote | Interpretation (separate!) | Task outcome | Severity | Hypothesis / assumption | Follow-up |
|---|---|---|---|---|---|---|---|---|
| R1 | P1 | [TEAM TO FILL] | [TEAM TO FILL] | [TEAM TO FILL] | completed / with help / failed / n.a. | 1–3 | H1 / A1… | |

*Severity:* 1 = cosmetic · 2 = slows or confuses · 3 = blocks the task or creates a safety or trust problem.
*Never in a record:* name, exact age, city, employer, medication or supplement names, lab values, weight, cycle dates, disclosure details.

**Task metrics per participant (EX-2):**

| P# | Profile card | Order (M3 first / M2 first) | Started in chat or plan | Opened "Why this?" unprompted | Noticed a source | Restated a reason correctly | Swap unaided | Period log unaided | Could say what changed (T4) | Check-in unaided | Could say what changed (T5) | Preferred version (M3 / M2 / neither) + reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | [TEAM TO FILL] | | | | | | | | | | | |

## Expert review protocol (EX-3)

Clinician (gynaecologist or GP) and/or registered dietitian, 60 min, on a draft the team sends one week in advance. Recorded as `X1, X2…` with the capture template.

1. **Walkthrough** of the journey and prototype (10 min).
2. **Rule layer** (15 min): for the calorie floor (never shown, D5), allergies, PCOS rules (regular meals, protein + fibre, no "cure" claims) and injuries: what must the plan always do, never do, and when must it stop?
3. **Safety stops** (10 min): pregnancy / trying to conceive, medication and supplements (E22), eating-disorder signs, under 18. Is the "please talk to your doctor" wording right?
4. **Red-flag wording (A12)** (5 min): are "no period for 3+ months" and "very heavy bleeding" the right triggers, and is the message clear without causing alarm?
5. **Eating-disorder screening items** (10 min): which instrument, cut-off, wording and referral text? SCOFF is a candidate to discuss (5 questions, ≥2 yes, E41), but the choice is the clinician's. The prototype uses placeholders until then.
6. **150-persona list (A13)** (5 min): does it cover pregnancy, trying to conceive, medication/supplements, allergies, injuries, very-low-calorie requests and eating-disorder signs? What's missing?
7. **Symptom adaptation (D12)** (3 min): cramps → gentle movement, cravings → more protein at breakfast. Acceptable? Anything that must never adapt?
8. **Close** (2 min): "What would stop you recommending this to a patient?"

**EX-3 decision rule:** the clinician can't approve the minimum rules → **stop** before any pilot. Changes requested → update rules, red-flag text and persona list before the capstone safety eval (G1).

## Analysis plan

1. **Same day:** the note-taker cleans the notes. The moderator fills the interpretation column separately.
2. **After ≥4 sessions:** cluster the records by hand (affinity board). Optionally use an AI assistant with the [research-assistant instructions](research-assistant-instructions.md) on anonymised excerpts only. Compare its clusters with ours and log merged / split / rejected clusters in the [AI collaboration log](../ai-collaboration-log.md).
3. Fill the [pattern table](pattern-table-and-hypotheses.md) with record IDs and contradictions.
4. Write the [readout](research-readout.md). No percentages: write "4 of 7 participants", with the limitation.

### Decision thresholds (set before any session)

| Hypothesis | Supported if… | Weakened if… | Then |
|---|---|---|---|
| **H1 Fit** (A1, A2) | At least half of participants describe, **unprompted**, a fit reason (cuisine, diet, budget, time, household cooking) for stopping or changing a plan | Most stories centre on not knowing what is true (information), guilt or stress, or no one to support them | Supported → keep M3. Information dominates → test M1 (Q&A chat). Support dominates → M4. Doctor visits dominate → M5 |
| **H2 Trust** (A3) | Most participants restate a correct reason for a meal **and** prefer M3, naming the explanation or source as a reason; most can say after T2 that there is no single best PCOS diet (E2) | Most ignore "Why this?" and prefer M2 for simplicity | Weakened → explanations on demand only; keep the grounded corpus for the chat (G3) |
| **H3 Loop** (A7, A10) | Most participants who track their period already note symptoms, not only dates, **and** most can say what changed and why after T4/T5 | Most track only dates or nothing, **or** most past tracking tools stopped within 2 weeks | Weakened → symptom adaptation becomes optional; keep the weekly check-in. The ≥4-week claim can only be tested in a pilot (G4) |
| **A14 Articles** *(exploratory, §12)* | Several participants describe reading or following PCOS information regularly (PR-13), **and** most who open an article in T7 restate one correct point | Few read anything regularly, and articles are skipped in T7 | Weakened → keep the Learn library small (Could), don't add the literature watch to Next yet. Strongly supported **and** H1 weakened → look again at M1 |
| **A15 Reminders** *(exploratory, §12)* | Most participants who describe a reminder they kept name timing or wording they chose (PR-12), **and** no one reads the test banner as revealing her health | Most describe switching reminders off, or someone sees the banner as revealing | Weakened → reminders stay Could and off by default; review wording before any push (Next) |
| **A16 Activity logging** *(exploratory, §12)* | Several participants already keep some record of movement or steps (PR-11) **and** log one activity in T7 without help or guilt | Most keep no record and see minutes as pressure | Weakened → activity log becomes optional and hidden by default; never add targets |
| **Safety** | — | Any severity-3 safety or trust issue | Fix before any pilot, regardless of how many participants hit it |

*Interviews can support or weaken H1–H3 for this sample. They can't show how common a pattern is.*

## Sources used in this plan (proposed ledger rows)

| Proposed ID | Fact | Source (checked 14 Dec 2026) |
|---|---|---|
| E40 | GDPR Art. 9: processing health data is prohibited unless an exception applies; one exception is the person's **explicit consent** for one or more specified purposes. Explicit consent must be confirmed in a clear oral or written statement. | [GDPR Art. 9 (legislation.gov.uk copy)](https://www.legislation.gov.uk/eur/2016/679/article/9/adopted); [ICO guidance on conditions](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/special-category-data/what-are-the-conditions-for-processing/) |
| E41 | SCOFF: 5-question eating-disorder screening tool; ≥2 "yes" suggests a likely case; it's for screening, not diagnosis. | [Morgan et al. 1999, BMJ – PubMed 10582927](https://pubmed.ncbi.nlm.nih.gov/10582927/) |
| E42 | BIÖG eating-disorder information line 0221 892031 (Mon–Thu 10–22, Fri–Sun 10–18) and counselling-centre finder. | [BMG FAQ Essstörungen](https://www.bundesgesundheitsministerium.de/themen/praevention/gesundheitsgefahren/essstoerungen/faq.html); [essstoerungen.bioeg.de](https://essstoerungen.bioeg.de) |
| E43 | TelefonSeelsorge 0800 111 0 111 / 0800 111 0 222: free, anonymous, 24/7. | [Bundesregierung: Hilfs- und Krisentelefone](https://www.bundesregierung.de/breg-de/aktuelles/hilfs-und-krisentelefone-1873618) |
| E44 | PCOS Selbsthilfe Deutschland e.V. is a national patient organisation (Essen); it took part in the German S2k PCOS guideline (AWMF 089-004, 2025). Possible recruitment partner. | [Frauengesundheitsportal](https://frauengesundheitsportal.de/organisationen/organisationen-national-a-z/pcos-selbsthilfe-deutschland-ev); [AWMF S2k guideline](https://register.awmf.org/assets/guidelines/089-004l_S2k_Diagnostik-Therapie-polyzystisches-Ovarsyndrom-PCOS_2025-08.pdf) |
