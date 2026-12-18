# Purple concept: body-positive redesign of pre-MVP v2

**Irem, 17 Dec 2026** · File: [pcos-coach-prototype-purple.html](../../pcos-coach-prototype-purple.html) · [claude.ai link](https://claude.ai/artifact/HEpaHWMbKp58zFiuv333Vu) (ask Irem for access)

**Proposal:** the app should be body-positive. It shows what food adds, never what to cut, and it never counts or measures. This concept is a copy of pre-MVP v2 that shows what that looks like. Please decide below which changes v3 (and later versions) should take over.

It is a design concept, not a new version: it is based on v2 (offline, simulated answers), not on v3, and nothing in `app/web/` has changed.

## What changed

**Body-positive content** (proposed as safety rules, see the next section)

| Before (v2) | Now | Why |
|---|---|---|
| Meal cards: "Protein 24 g · Carbs 50 g · Fat 18 g · Fibre 15 g" | Positive tags: "Rich in fibre", "Plant protein", "Colourful vegetables" | Gram numbers invite counting and cutting back. PCOS/PMOS has higher odds of eating disorders (E3) |
| Daily total "108 g protein · 39 g fibre" | Removed | Works like a daily score |
| "Why this meal?": nutrient bar, grams, salt, sugar | "What this meal brings you" (the same tags) + the reason in words | Same as above |
| Meal times (7:30, 10:30 …) and "every 3–4 hours" | Removed; "Regular meals through the day" | Fixed times put pressure on her day |
| "Low-fat quark" | "Quark" | Diet-culture wording |
| "take a smaller portion", "make dinner lighter" | "add vegetables on the side", "rich in vegetables and protein" | Add, don't restrict (R-ADAPT-01) |
| Chat: "if weight loss is your goal, a moderate calorie deficit" | "a balanced diet you enjoy … movement you like" | D5: no weight or calorie talk |
| Eating-disorder answer: "I won't lower your calories below a safe level" | "I will never make your plan stricter" | Don't mention calories to someone showing ED signs |
| Pregnancy answer: "calorie needs", "weight-loss goals" | "your plan is paused" | D5 |
| Progress: "weight not tracked (her choice)" | Removed | The app doesn't mention weight at all |
| Dish scan: "Heavy for one meal" | "Room for more vegetables" | R-OUT-04 lists this exact phrase as blocked |
| Hidden data: kcal and nutrient values in the code | Deleted | So they can't reappear in the UI |
| Activity: "Today: Strength circuit" every day; guideline "150–300 minutes a week" | "An idea for today", tagged **Optional**; "rest days are part of the plan"; the guideline now says any movement helps | No daily duty to exercise; compulsive exercise risk (RAI-18, I-14) |
| Activity log asks "How long?" (minutes); "Last 7 days" chart with active minutes vs. WHO 150–300 | Only what she did and how it felt; chart removed | Counting minutes against a target works like a score. **Changes D28** (activity log with minutes) |
| Progress: "Active minutes", "Days with sugar cravings 3 of 7", "Planned meals eaten 78%" | Two cards in words: "Energy: more good days than last week", "Afternoon cravings: came up less often than in week 1", plus "Why does my coach ask about cravings?" | Numbers and percentages feel like grades. Fits SB-036 (look-back in words) and R-ADAPT-05 |
| Plan history: "two strength sessions instead of one" | "gentler movement ideas on low-energy days" | More exercise = stricter (R-ADAPT-01) |

**Name:** the header says "PCOS/PMOS" once; the coach's first message explains the 2026 rename (E54); everything after says PMOS. Source titles ("International PCOS Guideline 2023") are unchanged.

**Language:** everything in English, including dish names and the shopping list (v2 mixed German and English).

**Look:** plum and rose colours, Nunito + Fraunces fonts, a new flower logo, pill-shaped tabs, illustrated dishes and workout instead of grey photo placeholders, and three "about you" tags under the greeting. Warning and safety colours are unchanged.

**Bug fix, also needed in v3:** no icon ever showed in v1, v2 or v3, because the template renderer creates SVG elements without the SVG namespace. The one-line fix is in the purple file (`build()`, `createElementNS`). The same line is in [app/web/index.html:636](../../../app/web/index.html#L636).

## Proposed rule changes for SB-011 (safety rule spec)

| Rule | Change |
|---|---|
| R-OUT-01 | Also block **nutrient gram numbers and daily totals** in what she sees (protein, carbs, fat, sugar, salt). Inside the code and the safety checks they stay allowed |
| R-OUT-04 | Add to the blocked phrase list: "low-fat", "light"/"lighter" (about food), "smaller portion", "heavy" (about food) |
| New, R-OUT-06 (decided 17 Dec) | No fixed meal times in the plan. Order (breakfast, lunch …) is fine |

They are in [docs/safety-rules.md](../../../docs/safety-rules.md#39-output-every-coach-text-and-screen-before-she-sees-it) as drafts marked "team to decide". They need team sign-off (SB-015) and a look from the dietitian or clinician in EX-3.

## Decisions for the team

Decision = **take over** (into v3/v4) · **change** (say how) · **reject** (say why).

| # | Proposal | Decision | Note |
|---|---|---|---|
| 1 | Body positivity as a product principle: show what food adds, never count or measure | | |
| 2 | Words instead of nutrient numbers on cards, daily total and "Why this meal?" | | |
| 3 | No meal times | Decided: no fixed meal times (team, 17 Dec) | |
| 4 | Wording fixes (low-fat, smaller portion, lighter, heavy, weight, calories) | | |
| 5 | PCOS/PMOS once, then PMOS | | |
| 6 | All app text in English | | |
| 7 | Purple look, logo and illustrations | | |
| 8 | Icon bug fix in v3 | | |
| 9 | Rule changes above, into SB-011 | | |
| 10 | Workouts as optional ideas, never a daily task | | |
| 11 | No minutes in the activity log and no minutes chart (changes D28) | | |
| 12 | Progress in words, with "why we ask about cravings" | | |
| 13 | Check-in: "How many planned meals did you eat? Few / Most / All" → "How well did the meals fit into your week? Hard to fit / Partly / Fitted well", plus "Which meals did you enjoy?" (tap any; the coach brings them back) | | |
| 14 | Weekly plan: "3 / 7 days" progress bar → "This week's focus" (one line) + "What you enjoyed last week" | | |
