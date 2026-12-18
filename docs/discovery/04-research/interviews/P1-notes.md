# P1: interview notes (pilot)

**Date:** 2026-12-18 · **Consent:** verbal, recording: yes (transcript) · **Moderator:** Irem · **Prototype:** purple concept (pre-mvp-v2-purple)

**Sources:**
- The moderator's notes in the interview guide.
- The AI summary from the transcription tool (Tactiq).

The full transcript is not used here. Health details are left out on purpose, per the [research-assistant instructions](../research-assistant-instructions.md): weight, diagnosis tests, pregnancy, ages, cycle details. The observations are paraphrased; none are verbatim quotes.

## Records

| Record | Section | Observation | Interpretation (draft, team to check) | Sev. | Links to |
|---|---|---|---|---|---|
| R1 | 1 Diagnosis, 6 Doctor | At diagnosis and at her last gynaecologist visit, she got only general advice: less sugar, more movement, eat healthier. She was never given a concrete meal plan. | Supports the gap our concept is built on: "what do I actually eat?" is left to her. | n.a. | A1, H1 |
| R2 | 2 What she tried | Her food and movement habits come and go. They were easy to keep up when she had more free time, and hard once caregiving and family responsibilities grew. | The reason she stops is time and life fit, not missing information. | n.a. | H1 fit (time) |
| R3 | 2 Last attempt | Her last attempt was eating within a fixed time window. She felt better on it and kept it up for about a year. She stopped because the meal timing didn't fit around classes and picking up her child. | Another fit/time drop-out. It also confirms that fixed times are hard: matches R-OUT-06 (no fixed meal times). | n.a. | H1, R-OUT-06 |
| R4 | 4 Tracking | No tracking routine now. She used a period app years ago and stopped when her life changed. She tracks again only when she notices a change. | Tracking is event-driven, not a habit. Logging must be fine with long pauses. | n.a. | K4, K5 |
| R5 | 5 Sources | Google and her doctor first. Now also YouTube and Instagram, but she tries things herself rather than trusting the claims. She follows no PCOS creators. | She tests advice herself. "Try it and see" framing may fit her better than authority. | n.a. | PR-3, PR-13 |
| R6 | T1 First look | Expected the app to answer "Is this food allowed?", suggest meal plans, and recommend fibre-rich foods and vegetables. | Her first expectation is a food Q&A plus a plan. Fits chat (K2) + plan (K1). | n.a. | K1, K2 |
| R7 | 7 Tasks | Liked: "Why this meal?", the plan adapting to her period (e.g. iron-rich foods), logging movement with how hard it felt, telling the coach what she did and getting a suggestion back, and coaching being optional. | The adaptive loop and the "why" land in use. But she sorted K3 "Why this?" as Don't care, so the card wording may undersell it. | n.a. | K3, K6, EX-1 |
| R8 | 7 Tasks / 8 Trust | Doesn't trust the shopping list. Unsure it really fits the weekly budget. Quantities (e.g. chicken breast, frozen berries) look too small for a week, or like they're for a different number of people. | Budget and quantity must be visible and believable. Consider a household-size setting. | 3 (trust) | A2 budget, K1 |
| R9 | 8 Stop using | Would try it for about a week. Would stop if it gets boring or repeats the same suggestions. Wants new, quick recipes that fit her day, and an alternative when she doesn't feel like a meal. | Variety and quick recipes drive retention. The swap (T3) matters. | 2 | K6, retention |
| R10 | 8 Progress | Would keep using it if she sees results: more regular periods, weight change, and symptom trends (cravings, mood). Not just activity or mood counts. | **Tension with D5 / R-OUT-01 (no weight).** She wants outcome proof; we deliberately show no weight. Team decision: which outcomes we show (period regularity? symptom trends?) and how to explain why weight isn't shown. | 2 | D5, R-OUT-01, K5 |
| R11 | Suggestions | Too much text: "looks like reading a blog". Prefers icons, short bullets and collapsible text. | The purple concept is too text-heavy. Check the "why" texts and the cravings explainer. | 2 | Prototype UI |
| R12 | Suggestions | Wants a community to talk with other women with PCOS. | Matches K14 in her top 3. | n.a. | A19, K14 |

## Prototype tasks (section 7)

| Task | Outcome | Note |
|---|---|---|
| T1 First look | completed | Started in the chat and found it herself |
| T2 A question | completed | Found the chat herself and asked the coach to swap her meals to vegetarian for the week. The coach didn't swap them; it replied with general WHO guidelines (see R13) |
| T3 Meal change | completed | Found "Why this meal?" **unprompted** and the swap without help |
| T4 Period log | with help | Moderator pointed her to the Cycle tab |
| T5 Weekly check-in | completed | Found Progress herself, last of all ("oh, I didn't click on that") |
| T6 Movement | unknown | Not noted |

| Record | Section | Observation | Interpretation (draft, team to check) | Sev. | Links to |
|---|---|---|---|---|---|
| R13 | T2 | Asked the coach to swap her meals to vegetarian for the week. It didn't swap them; it answered with general WHO guidelines. | Her first real request was a **plan change through the chat**, not a fact question. The coach should have made the swap (the prototype's answers are pre-written). The real agent must do it, and say honestly what changed (G4, SB-040). | 2 | K2, K6, chat router |
| R14 | T4, T5 | Didn't find the Cycle tab alone; found Progress only at the end. | Cycle and Progress are less visible than chat and meals. | 2 | Prototype navigation |

## Card sort (section 8b)

| Column | Cards |
|---|---|
| I'd need this (6) | K6 plan adapts · K4 period tracker · **K2 chat** · **K14 community** · **K15 food photo tips** · K7 movement tracker |
| Nice to have (8) | K13 dietitian check-in · K12 doctor summary · K5 symptom tracker · K8 step counting · K10 updated articles · K11 reminders · K1 weekly meal plan · K9 weekly article |
| Don't care (2) | K3 "Why this?" with source · K17 fertile-day predictions |
| Would put me off (0) | none |

**Top 3:** K2 chat, K14 community, K15 food photo tips. **Blank cards:** none noted. Story or no-story: not noted.

## For the team

- **Community (K14, A19):** in her top 3 and mentioned again unprompted (R12). The team hasn't discussed it yet.
- **Weight as progress (R10):** the first real tension with our no-weight rule. Don't decide this from one participant; watch for it in P2–P10.
- **Why this? (R7 vs card sort):** she liked it in use but sorted the card as Don't care.
- **Not taken from the AI summary:** its "design implications" list is the tool's interpretation, not evidence. Two of its ideas conflict with our rules: eating-window suggestions (R-OUT-06) and weight in progress (D5).

## Open

- [x] Task outcomes noted (above). The EX-2 metrics row stays empty: EX-2 (comparison) is postponed.
- [x] Tactiq transcript and summary deleted (18 Dec)
- [x] Pilot note: no question was unclear or leading; the guide stays as it is for P2
- [x] Consent: P1 gave verbal consent at the start of the call, incl. the transcript (18 Dec)
