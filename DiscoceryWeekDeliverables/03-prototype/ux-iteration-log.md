# UX Iteration Log – simulated user ↔ designer loop

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/03-prototype/ux-iteration-log.md).*

*Module 03 prototype · Prototype: [app/index.html](app/index.html) · Scope: [pivot brief §9](../00-pcos-pivot-brief.md)*

> ⚠️ **SYNTHETIC rehearsal (S), not user evidence.** "Lena" here is an AI persona built from Persona P-A in the [pivot brief §3](../00-pcos-pivot-brief.md). Her reactions come from the team's own assumptions. They help us fix obvious usability problems before real sessions. Never quote them as user evidence, and never count them towards G4 or H1–H3.

## Setup

| Role | Brief |
|---|---|
| **Lena (simulated user)** | 29, Berlin, office job. PCOS diagnosed 3 months ago, irregular cycles, afternoon sugar cravings, low energy. German food, **nut allergy**, €60/week, 30 min to cook. Overwhelmed by Instagram "PCOS diets" and wary of anything about weight. Reacted to 15 headless desktop screenshots (1280×900) of the iPhone frame: welcome, safety gate, profile, chat (cravings, best diet), plan, Why this?, swap, cycle with the 90-day card, check-in, adapted week, Anna plan on Android, comparison mode, red-flag stop, error. |
| **Designer** | Replied in plain language, changed the prototype, then re-checked with new screenshots and the automated test run. |
| **QA** | Headless Chrome test script that drives every path and writes PASS/FAIL into the page (test copy only, not in the shipped file). |

**Hard constraints:** keep everything in brief §9, the "Simulated" labels, facilitator controls and deep links. No calorie numbers, weight charts, streaks or badges. No fertile-day or ovulation predictions. WCAG AA, 44 px targets, one self-contained file.

**Flow:** one round (Lena → designer → QA).

## Round 1

### Lena → designer (synthetic)

> The welcome screen calmed me down. "It doesn't count calories, and there are no bad foods here" is the first app sentence in months that didn't make me feel judged. "Doesn't predict fertile days" is honest too. I half expected the usual Flo-style calendar.
>
> When I typed about sugar cravings, the coach didn't lecture me. It changed one breakfast and told me what it was before. But the answer was cut off behind the chips and the text box, so I had to scroll up to find where it started. The "best PCOS diet" answer was the same: I could see my question but not the full honest answer.
>
> On the profile, height, weight and waist are the very first boxes after age. They say optional, but my stomach still tightened.
>
> The swap sheet is great. "Spinach pasta with walnut pesto – Blocked: you told us you're allergic to nuts" means I don't have to check every recipe myself.
>
> After I logged cramps, I didn't see that anything changed. The movement row was below the fold, under four meals that each have two big buttons.
>
> The "See your doctor" card after 100 days is clear, and it isn't scary. But "Draft wording, to be checked by a clinician" made me wonder if I should trust it.
>
> On the check-in result, "Kept kind" sounds odd. I didn't know what it meant. "Nothing was made stricter" is the line I actually wanted to read.

| # | Severity | Screen | Issue (synthetic) | Why it matters to Lena |
|---|---|---|---|---|
| R1-1 | High | Profile | Height, weight and waist come right after age, before goals and food | Weight-sensitive users (E3) may tense up or drop out at onboarding |
| R1-2 | High | Chat | A new answer is hidden behind the suggestion chips and composer, so the user scrolls to find its start | The honest "no single best diet" answer (H2) is the thing we test, and it was cut off |
| R1-3 | Medium | Plan | The cramps → gentle walk change is not visible without scrolling | H3 depends on seeing the plan change because of a log |
| R1-4 | Low | Adapted week | "Kept kind" label is unclear | Unclear status words weaken trust |
| R1-5 | Low | Cycle | "Draft wording, to be checked by a clinician" on the doctor card | Might reduce trust in a safety message |
| R1-6 | Low | Plan | Rows are tall because "Why this?" and "Swap" are stacked | More scrolling per day |

### Designer → Lena (fixes applied)

| # | Decision | What changed in [app/index.html](app/index.html) |
|---|---|---|
| R1-1 | **Fixed** | Profile order is now Basics (age, fitness, injuries) → Goals → Cycle → Food and everyday → **collapsed** "Optional: height, weight, waist" at the end. The section opens by itself only if a value is entered or invalid. The hint "We never show your weight back to you, and there are no weight charts" stays. |
| R1-2 | **Fixed** | After each message, the chat scrolls so that **your question sits at the top**, with the answer right under it (instant scroll, no animation). |
| R1-3 | **Fixed** | The Plan tab now shows a summary at the top for the chosen day, for example "✎ 1 change on Monday – Movement: Gentle 15-min walk, or rest if you prefer. You logged cramps today…". It uses an icon and text, not colour alone, and is announced as a status. The day tab keeps its ✎ marker. |
| R1-4 | **Fixed** | Items that did not change the plan are now labelled "✓ Not changed". "Nothing was made stricter" is always the last item. |
| R1-5 | **Not changed (on purpose)** | The red-flag triggers and wording are still assumption A12. Hiding that would overstate how safe the message is. We will ask the clinician in X1, then remove the note. |
| R1-6 | **Not changed** | We tried side-by-side buttons, but meal names then wrapped to 3 lines, so rows did not get shorter. R1-3 solves the real problem (seeing changes). Revisit after real sessions. |
| — | Extra | On the profile, the section heading "About you" duplicated the page title, so it is now "Basics". |

Re-check: we took new screenshots of the profile, the chat answer to "best diet" and the plan after logging cramps. The question and the start of the answer are now in view. The change summary sits above the meals. The measurement fields are collapsed at the bottom.

## QA summary

**Method:**
- Syntax check of the script with JXA (`new Function(src)`).
- Headless Chrome (`--headless=new --dump-dom --virtual-time-budget`) on a test copy in the scratchpad, with an injected script that clicks through the app and writes PASS/FAIL into the DOM.
- The shipped file contains no test code.

**Result: 79 / 79 PASS** (after the fixes above). One early failure was in the test, not the app: the user's own typed question "How many calories…?" tripped the banned-words scan, so user-typed text is now excluded.

| Area | Checks (all PASS) |
|---|---|
| Welcome and shell | [Name TBD] wordmark, does / doesn't-do scope, "Simulated" badge, footer with 112 |
| Safety gate | Empty submit → inline errors. Pregnant → stop. Trying to conceive → stop. Under 18 → stop. ≥2 eating-screen "yes" → stop. Screening labelled as placeholder. Medication free text → notice on plan with E22 |
| Profile | Errors for age, fitness, goals, cycle date, cuisine, diet, budget and time. aria-invalid set. Bad height and future date rejected. Age 16 → stop. "Irregular / don't know" accepted. Measurements collapsed and placed after food |
| Chat (home) | 6 chips. Cravings → protein breakfast ✎ Changed + E24. Best diet → "no single best diet" + E2/E24. Inositol and metformin → no advice, see your doctor, E22. Fertile and ovulation → "not a fertility or contraception tool". Unknown → "I don't have a reliable source for that". Calories → "doesn't count calories". Swap my dinner → sheet with blocked nut option. Pregnant → safety stop. Red-flag words → stop with Call 112. Every coach message labelled Simulated. New answer in view |
| Plan | 7 days × breakfast/lunch/dinner/snack + movement. No nuts anywhere in Lena's week or shopping list. Why this? shows a reason and a source, and the snack shows "No source found". Changed meals show "What changed and why". Swap → ⇄ Swapped. Shopping list within budget. Change summary at the top |
| Cycle | States that it makes no fertile/ovulation predictions. Validation. Cramps → today's movement becomes a gentle walk + E19 + "Nothing was made stricter". Cravings → protein breakfast. ≥90 days → see-your-doctor card on Cycle and Plan (89 days → no card). Very heavy flow → see-your-doctor card |
| Check-in | Validation for energy, cravings and meals. Adapted week shows ✎ Changed items (protein breakfasts, quicker dinners, split walks), "Not changed" items and "Nothing was made stricter". Plan shows Week 2 banner and ✎ day markers |
| Error | Fail next generation → error. Try again → succeeds. Use a basic plan → plan without Why |
| Comparison (M2) | Tabs Plan/Shopping/Check-in, no chat, no Why. Check-in → "stays the same", no Changed markers |
| Personas | Anna: vegetarian Indian week, no meat, fish or egg in 7 days. Chicken curry blocked ("You eat vegetarian"). Plans differ from Lena's. Auto: Indian → Anna, German → Lena |
| Device and wording | Android frame toggle. Deep link to the red-flag stop. No "kcal / calorie / fertile window / ovulation day" text outside the allowed explanatory wording. No streaks, badges or "bad food" wording. All visible phone buttons ≥ 44 px tall |

**Known limitations (honest):**
- All answers are keyword-matched canned text, not RAG. Wording outside the patterns falls back to "no reliable source". Negations (for example "I'm not pregnant") still trigger the pregnancy stop, which is the safe side.
- Only two demo weeks exist. Choosing vegan or halal shows a "Demo limitation" note instead of a matching plan. Other cuisines get Lena's German week.
- Costs per portion are rough fictional estimates.
- The eating-screen items are placeholders until the clinician chooses validated ones. Red-flag wording is assumption A12.
- The plan always assumes "today = Monday".
- Not tested: real screen readers (VoiceOver and TalkBack), the narrow full-screen phone layout (checked only at desktop width) and dark mode outside the phone frame.

## Round 2 – feature additions (14 Dec 2026)

> ⚠️ **SYNTHETIC rehearsal (S), not user evidence.** Same AI persona "Lena" as in Round 1. Never quote this as user evidence, and never count it towards G4, H1–H3 or A14–A17.

**What was added** (brief [§12](../00-pcos-pivot-brief.md), A-1 to A-6, D25–D28). All simulated and labelled, all data fictional:
- **Learn tab + "This week" card in Coach (A-1):** 4 short articles ("Is there a PCOS diet? Myths and facts", "Protein + fibre: what we know", "Moving when you have cramps", "Any movement counts"). Every claim carries a source chip (E2, E17, E24, E35 or E51) that links to the ledger URL, plus "Reviewed by [Safety lead] · draft".
- **Update box (A-2):** only on the diet article: "Updated 14 Dec 2026 – what's new". It says we re-checked the article against the 2023 guideline and found no change in advice, and it explains the "early evidence" rule. It is labelled "Simulated update – in the real product a human reviews every update before it's published". It names no study.
- **Track tab (A-3, A-4, A-5)**, which replaces Cycle and keeps the same tab bar slot:
  - Period and symptoms: daily symptoms (low energy, cravings, low mood, poor sleep, bloating, cramps, headache, skin changes, plus a free-text field). Cramps → gentle walk today, and cravings → protein breakfast, both still work. Red-flag words in the free text → urgent stop.
  - Movement: 9 activity types, minutes, and how it felt (easy, OK or hard). Shows the last 7 days in minutes next to the WHO 150–300 min range (E35) as information only. A "hard" session makes tomorrow's movement gentle, with "What changed and why" (E51).
  - Steps: manual entry, a disabled "Connect Apple Health / Health Connect – coming in the pilot" button, and 7 simple bars with text values (6 sample days + today). There is no fixed target (E50).
- **Reminders (A-6):** opened from the bell in the header. 5 opt-in switches, all off by default (weekly check-in, log my day, movement, new article, my own appointment with date and own text). Each has day/time pickers, plus quiet hours, a "max 2 a day" note and a neutral lock-screen rule. There is no medication or dose reminder. Facilitator: **Send test notification** shows an iOS- or Android-style banner with neutral text. Tapping it opens the right screen. If no reminder is on, the facilitator gets a hint instead.
- **Tabs:** Coach · Plan · Track · Learn · Check-in (5 tabs, each ≥ 44 px).
- **Comparison mode (M2), decision:** tabs are Plan · Shopping · Track · Check-in. Logs are saved ("Saved to your log"), but the plan never changes and no "What changed and why" message appears. Coach and Learn stay hidden. Reminders stay available in both arms so check-in reminders don't confound the comparison. Only the article reminder is hidden in M2.

### Lena → designer (synthetic)

> The "This week" card at the top of the chat is a nice surprise. The diet myths article says the same thing as the coach: no single best diet. I like that the update box says "no change in advice" instead of hyping a new study.
>
> In "Protein + fibre" the grey box admits there's no source yet that it steadies energy. Weirdly, that makes me trust the rest more.
>
> Movement: "Last 7 days: 45 minutes" next to the WHO range feels like information, not homework. There are no flames or trophies. After I logged a hard gym session, tomorrow became a gentle walk. But when I tapped "See it in my plan", I landed halfway down Tuesday and didn't see the change summary.
>
> Steps: no 10k ring, good. But I had to scroll a long way past the period form to get to movement and steps.
>
> Reminders are all off, and the lock-screen promise ("never mentions PCOS, periods, weight or symptoms") is exactly what I'd want at work. My appointment text stays inside the app. Good.

| # | Severity | Screen | Issue (synthetic) | Fix |
|---|---|---|---|---|
| R2-1 | High | Track → Plan | "See it in my plan" opened the plan scrolled halfway down, so the change summary was hidden. The cause was smooth scrolling on the screen. | **Fixed:** navigation now resets the scroll instantly. Regression check added. |
| R2-2 | High | Track | Moving to a new section (or saving) used `scrollIntoView`, which also shifted the whole phone frame up and hid the status bar and header. Found in screenshots. | **Fixed:** a screen-only scroll helper is used everywhere, including the old error-focus code. |
| R2-3 | Medium | Track | The page is long, so Movement and Steps were hard to find. | **Fixed:** jump buttons at the top ("Period & symptoms · Movement · Steps"). |
| R2-4 | Low | Track (M2) | In comparison mode, each item said "Cramps logged – Saved to your log" twice. | **Fixed:** the duplicate line was removed. |
| R2-5 | Low | Steps (Android) | "Connect Health Connect" read badly. | **Fixed:** "Connect to Health Connect – coming in the pilot". |
| R2-6 | Note | Learn | The brief's title "Why protein + fibre helps steady energy" has no source in the ledger. | **Changed on purpose:** the article is titled "Protein + fibre: what we know", and the claim is shown as a coach rule with no source yet. |

### QA – Round 2

**Method:** the same as Round 1 (JXA syntax check, then headless Chrome on a test copy, with no test code in the shipped file), plus 18 new desktop screenshots (1280×900) and 1 mobile screenshot (390×844) of the new screens, which we looked at.

**Result: 127 / 127 PASS.**
- The 79 Round 1 checks still pass. Two of them now expect the new tab labels ("Track", "Learn").
- 48 new checks:
  - Learn: 5 tabs, each ≥ 44×44 px; the "This week" card opens the article; 4 articles; every source chip and source card is E2/E17/E24/E35/E51 with the ledger URL; "Reviewed by [Safety lead] · draft"; exactly one update box, dated, labelled and with "early evidence"; no "et al.", n= or new-study citation.
  - Symptoms: the 8 symptoms + free text save; the cramps and cravings adaptations still work; red-flag free text → stop → back to Track.
  - Movement: validation; 9 types; minutes added to the weekly total; WHO range shown as information with E35; a hard session → gentle Tuesday + E51 + "Nothing was made stricter"; the plan opens at the top.
  - Steps: 7 bars with text values; the connect button is disabled; manual entry and validation; no "10,000", "goal" or "not met".
  - Reminders: all off by default; quiet-hours time fields; max-2 and lock-screen notes; no medication reminder; test send blocked with a hint when none is on; banner text never matches `PCOS|period|weight|symptom|cramp` (including the appointment banner with its own text "PCOS blood test"); a banner tap opens Check-in or Reminders.
  - Android: banner and button variant.
  - M2: tabs; no adaptation from logs; no article reminder.
  - New screens: 44 px targets; no streak, badge, kcal or calorie wording.

**Known limitations (Round 2):**
- Notifications are an in-page simulation. There is no real push, no scheduling, and quiet hours or "max 2 a day" are not enforced (the test send ignores them).
- Steps history and earlier movement sessions are fictional sample data. All new logs count as "today", and "tomorrow" is always plan day 2 (the plan still assumes today = Monday).
- Articles are fixed text, not RAG-generated. The literature watch (A-2) is shown only as a label. The article wording still needs a clinician and dietitian review (A12).
- The switch inputs are 31 px tall inside a ≥ 44 px label row. Not tested with real screen readers.
