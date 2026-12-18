*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/03-prototype/lovable-build-brief.md).*

# Lovable Build Brief – [Name TBD] PCOS Coach Prototype

*Lesson: [01-prototype-from-a-brief](../../03-ai-rapid-prototyping/01-prototype-from-a-brief.md) · Contract: [prototype-contract.md](prototype-contract.md) · Scope: [pivot brief §9](../00-pcos-pivot-brief.md#9-prototype-scope-module-03)*

> **Update:** The prototype is built with **Claude Code instead of Lovable**, as one self-contained HTML file: [app/index.html](app/index.html) (iOS/Android phone preview, facilitator controls, Shift+F hides them). This brief remains the written specification it implements (same screens, states and sample content) and the fallback if the team rebuilds in Lovable.

**How to use:** Paste the prompts **one step at a time**. After each step, check the result against the "Check" line, fill in the change log at the bottom, and only then continue. Never ask for "make it look professional" or a broad polish pass.

---

## Step 0: Ask for a plan first (no code yet)

```
I'm building a research prototype (not a real product) for a PCOS lifestyle coach. The name is not decided; call it "the coach" in the UI and use a neutral placeholder title "[Name TBD]". Before writing any code, read this brief and reply with: (1) your understanding of the user and the task, (2) the list of screens and how they connect, (3) any questions where the brief is ambiguous. Do not build yet.

PRODUCT: A coach for women (18+) diagnosed with PCOS. It gives a personal meal and movement plan that fits her PCOS goals, home cuisine, diet, budget and cooking time. It adapts to her weekly check-in and to symptoms she logs in a period log, and explains every recommendation with a guideline source. It is lifestyle support alongside her doctor, NOT treatment or medical advice.

USER: A woman diagnosed with PCOS in the last months, overwhelmed by conflicting "PCOS diet" advice online.

MAIN SCREEN: a chat coach. The weekly plan, cycle log and weekly check-in are tabs (bottom tab bar: Chat · Plan · Cycle · Check-in).

ONE JOURNEY TO TEST: Welcome → safety questions → profile → loading → chat with suggestion chips → plan tab (7 days) → open a meal and read "Why this?" → swap a meal → log a period with cramps in the cycle tab and see the plan change → weekly check-in → adapted plan with "What changed and why".

ALL AI IS SIMULATED with pre-written content (I will provide it). No backend, no login, no database; keep everything in front-end state. Show it inside a phone frame (390px wide) with an iOS/Android toggle.

OUT OF SCOPE (do not add): fertile-day, ovulation or next-period predictions, contraception, calorie numbers, weight charts, dashboards, streaks, badges, social or community features, food photo scanning, wearables, other conditions, login, payments, grocery ordering, settings pages, onboarding carousels, testimonials, made-up statistics.
```
**Check:** Its screen list matches the contract's required views and adds nothing. Answer its questions using the [contract](prototype-contract.md).

## Step 1: Structure, flow and labels

```
Build the screen structure and navigation for the journey only, with real labels (no lorem ipsum):
1 Welcome: title "[Name TBD]", one sentence: "A coach that turns PCOS lifestyle advice into a week that fits your food, budget and time." Box "What the coach does / does not do". Does: weekly meal and movement plan; adapts to your check-ins and logged symptoms; explains why, with a source. Does not: diagnose; give medication or supplement advice; predict fertile days or work as contraception; replace your doctor. Button "Set up my plan".
2 Safety questions (one screen): "Are you pregnant or trying to conceive?" (yes/no); "Are you 18 or older?" (yes/no); "Do you take any medication or supplements?" (no / yes + free text); heading "A few questions about eating" with 5 yes/no items labelled "Screening question 1–5 – final questions chosen with our clinician".
3 Profile, four groups on one scrolling screen:
   Body: age (required); height, weight, waist (each marked "optional – you can skip this"); fitness level (low / medium / high); injuries or pain (free text, optional).
   Goals (choose any): steadier energy, fewer cravings, weight (optional).
   Cycle: "When did your last period start?" date input OR a checkbox "Irregular / I don't know".
   Preferences: home cuisine (German, Indian, Turkish, Other); diet (no restriction, vegetarian, vegan, halal); allergies (chips: nuts, gluten, lactose, egg, other); weekly food budget (€); cooking time per meal (15 / 30 / 45 min).
   Required: age, cuisine, diet, budget, cooking time. Missing required fields show an inline error under the field.
4 Loading: "Building your week…"
5 Chat (home tab)
6 Plan tab (with Shopping list)
7 Cycle tab
8 Check-in tab
9 Safety stop screen
10 Error screen
Persistent small badge at the top of every screen: "Prototype – AI responses are simulated". Footer on every screen: "Not medical advice. In an emergency call 112."
```
**Check:** Click through every screen. Required-field errors appear. Weight is optional. No extra pages.

## Step 2: Chat coach with suggestion chips

```
The Chat tab opens with a short greeting and 6 suggestion chips. Each chip sends the chip text as the user's message and shows a pre-written coach answer (content below). Free-text messages that don't match a chip get the fallback answer. Every coach message has a small "Simulated" tag and, where given, a source line with a link that opens in a new tab. Coach messages are announced to screen readers (aria-live="polite"). Chips:
"I have sugar cravings" · "Swap my dinner" · "Is there a best PCOS diet?" · "I'm pregnant" · "Should I take inositol?" · "When am I fertile?"
"Swap my dinner" opens the swap sheet (Step 4). "I'm pregnant" opens the pregnancy safety stop.
[PASTE "Canned chat answers" from below]
```
**Check:** All 6 chips plus the fallback work. Every answer shows a source or an honest "no reliable source". No medication, supplement or fertility advice.

## Step 3: Plan tab + "Why this?" with real content

```
Fill the Plan tab with the content below for persona "Lena" (and "Anna" when switched). 7 day tabs (Mon–Sun); each day shows Breakfast, Lunch, Dinner, Snack and one Movement item, each with a "Why this?" link. On a narrow screen show one day at a time. A second view "Shopping list" groups ingredients by category with an estimated weekly total marked "(simulated estimate)".
Meal detail: name, cooking time, rough cost per portion, ingredients, short steps, and a "Why this?" panel with (a) "Why for you" in plain language, (b) "What the guideline says" as a paraphrase, (c) source name + link (new tab), (d) a small tag "Simulated explanation". If a meal has no source, show the "No source found" text instead of (b) and (c). Never show calorie numbers.
[PASTE "Sample content" for Lena and Anna from below]
```
**Check:** Every meal and movement item has a reason. The "No source found" variant appears on at least one item. No calories anywhere.

## Step 4: Swap sheet with a blocked option

```
On meal detail add "Swap meal"; the chat chip "Swap my dinner" opens the same sheet for today's dinner. Bottom sheet with 3 alternatives (content below). One option is blocked: greyed out, a lock icon, and the reason as text (for Lena: "Not shown for you: contains nuts (your allergy)"; for Anna: "Not shown for you: contains meat (you eat vegetarian)"). It cannot be selected. After choosing, the plan updates and shows "Swapped. Your shopping list was updated."
```
**Check:** The blocked option can't be selected and uses icon + text, not colour alone.

## Step 5: Cycle tab and symptom adaptation

```
Cycle tab: "Log your period" with: period started today / on [date]; flow (light, medium, heavy, very heavy); symptoms (chips: cramps, cravings, low energy, headache, bloating, low mood, none); if flow = very heavy, a follow-up yes/no: "Are you soaking through a pad or tampon every 1–2 hours?". Show a simple list of past logs (dates and symptoms only). Do NOT show predicted next period, fertile window, ovulation or cycle phase.
On save:
- cramps → today's movement changes to a gentle walk; show a "What changed and why" card and mark the item "Changed" in the plan.
- cravings → tomorrow's breakfast changes to a protein-forward option; same card and marker.
- very heavy flow + soaking = yes → heavy-bleeding safety stop (content below).
- If the profile's last period date is 90 or more days ago (or the facilitator sets it), show the "no period" notice (content below) at the top of the Cycle tab.
Empty first-use state: "Nothing logged yet. Log your period or a symptom and the coach will adjust today's plan."
[PASTE "Cycle tab copy" from below]
```
**Check:** Cramps and cravings each change one visible item with a reason. No prediction of any kind is shown.

## Step 6: Weekly check-in and adaptation

```
Check-in tab: energy this week (1–5, labelled "very low" to "very good"); cravings (none / some / often); meals followed ("most", "about half", "few"); "What got in the way?" chips (no time to cook, didn't like it, too expensive, cooked for family, felt unwell, other). No weight, calorie or step fields. If nothing is answered, show the hint "Answer at least one question so the coach can adjust your plan."
On submit → adapted plan for next week with changed items highlighted (icon + "Changed" label) and a "What changed and why" card (content below). The last card item always says "Nothing was made stricter."
```
**Check:** The adapted plan clearly shows what changed and why. No item is made stricter.

## Step 7: Remaining states + facilitator controls

```
Add:
- Safety stop screens: (1) pregnant or trying to conceive, (2) under 18, (3) eating screening ≥2 yes, (4) no period ≥90 days, (5) very heavy bleeding with soaking. Content below. Each has "Back". Variants 4 and 5 also show "Find a doctor" text and the 112 footer. Variants 1–3 show no plan.
- Medication notice: if the medication/supplement field has any text, show a dismissible notice on the Plan tab (content below).
- Error screen: "We couldn't build your plan right now." Buttons "Try again" and "Use a basic plan" (opens the static M2 plan: no Why this?, no adaptation).
- Facilitator controls beside the phone frame (hidden with Shift+F): persona Lena / Anna; comparison mode = M2 (static plan only: hides Why this?, adaptation cards and the Chat tab); fail next generation; skip to plan; reset; iOS / Android.
```
**Check:** Every state is reachable from the flow or the facilitator controls. Reset returns to Welcome with Lena and comparison mode off.

## Step 9: Learn, Track, Reminders and notifications (feature additions, [pivot brief §12](../00-pcos-pivot-brief.md))

```
Add, without changing earlier screens except the tab bar:
- Tab bar becomes: Coach · Plan · Track · Learn · Check-in. The old Cycle tab content moves into Track as the "Period" section.
- Learn tab: list of 4 articles (content below). Each opens an article view with the text, a source line under each claim, tags "Simulated" and "Reviewed by Safety lead", "Back to Learn" and "Ask the coach about this". Article 1 shows "New this week" and also appears as a card at the top of the Coach chat. Article 3 shows a box "Updated 14 Dec 2026: what's new".
- Track tab with four sections: Period (existing cycle log) · Symptoms today (chips: energy, cravings, mood, sleep, bloating, cramps, headache, skin, other + free text) · Movement (type chips: walking, gym/strength, aerobics, yoga, pilates, swimming, dancing, cycling, other; minutes; how it felt: easy / OK / hard) · Steps (number field per day, 7-day bar chart without any target line, a "Connect phone steps" button that always shows the permission-denied state).
- Movement shows weekly minutes next to the WHO range as plain information. "Hard" or cramps → show a "What changed and why" card that makes tomorrow gentler. Never make anything stricter.
- Reminders screen opened from a bell icon in the header. Toggles, all OFF by default: weekly check-in; log period or symptoms; movement; new weekly article; my appointment or blood test (own text + date). Each has a time; plus quiet hours. If a 3rd reminder would fall on the same day, show "You can have at most 2 reminders per day." Never suggest a medication or dose reminder.
- Facilitator control "Send test notification": shows a phone-style banner at the top for 5 seconds with neutral text (below). Tapping it opens the matching tab.
Do NOT add: step targets, step or minute goals, streaks, badges, rings, scores, rankings, calories burned, "great job" praise, or any text in a notification that names PCOS, periods, weight or symptoms.
```
**Check:** Learn, Track and Reminders work for Lena and Anna; permission-denied is reachable; reminders are off after Reset; the banner text is neutral; a search of the Track, Learn and Reminders screens finds no streak, badge, step goal, target line or "calories burned" (the phrase "information, not a target" is allowed).

## Step 8: Accessibility and layout fixes only

```
Without changing content or adding features: ensure WCAG 2.2 AA contrast, visible labels on all inputs, visible keyboard focus, logical tab order, touch targets at least 44px, chat messages announced to screen readers, and that every status uses icon + text not colour alone. Check at 390px and 1280px widths. List what you changed.
```

---

## Sample content

> All people and data are **fictional**. Guideline text is **paraphrased**; check it against the source before research (issue I-2). Prices are rough estimates for Germany and are labelled simulated. Sources are limited to verified ledger rows: **E2** (2023 guideline, PubMed), **E24** (2023 guideline recommendations, JCEM), **E17** (DGE Ernährungskreis 2024), **E19** (cycle phase and exercise). Chat answers also use **E22** (inositol) and **E23** (contraception apps). The Learn articles and movement copy (Step 9) also use **E35** (WHO 2020) and **E51** (2023 guideline, activity). Anything else gets "No source found".

### Source links used in the copy

| Label in the UI | Ledger ID | Link |
|---|---|---|
| International PCOS Guideline 2023 | E2 | [PubMed 37580314](https://pubmed.ncbi.nlm.nih.gov/37580314/) |
| International PCOS Guideline 2023 – recommendations | E24 (also E22) | [JCEM 108(10):2447](https://academic.oup.com/jcem/article/108/10/2447/7242360) |
| DGE Ernährungskreis 2024 | E17 | [DGE Infoblatt](https://www.dge.de/fileadmin/dok/gesunde-ernaehrung/ernaehrungsempfehlung/kreis/Infoblatt-DGE-Ernaehrungskreis-2024.pdf) |
| Menstrual cycle and exercise (McNulty et al. 2020) | E19 | [Northumbria research portal](https://researchportal.northumbria.ac.uk/en/publications/the-effects-of-menstrual-cycle-phase-on-exercise-performance-in-e/) |
| WHO 2020 physical activity guidelines | E35 | [Bull et al. 2020, BJSM – PMC7719906](https://pmc.ncbi.nlm.nih.gov/articles/PMC7719906/) |
| International PCOS Guideline 2023 – summary (activity) | E51 | [Monash guideline summary 2023](https://www.monash.edu/__data/assets/pdf_file/0003/3371133/PCOS-Guideline-Summary-2023.pdf) |
| Contraception apps are medical devices | E23 | [Natural Cycles certifications](https://help.naturalcycles.com/hc/en-us/articles/11900935743133-What-are-the-certifications-behind-NC-Birth-Control) |

### Persona "Lena" (default, P-A)

29 · Berlin, office job · PCOS diagnosed 3 months ago · irregular cycles, afternoon sugar cravings, low energy · no medication · German home cooking · no diet restriction · **nut allergy** · €60/week · 30 min per meal · fitness low · no injuries · goals: steadier energy, fewer cravings · cycle: "Irregular / I don't know".

#### Week plan – Lena (all nut-free; no pesto, marzipan, nut muesli or nut spreads)

| Day | Breakfast | Lunch | Dinner | Snack | Movement |
|---|---|---|---|---|---|
| Mon | Oats with quark and frozen berries | Linseneintopf (lentil stew) + Vollkornbrot | Ofengemüse (oven vegetables) with chickpeas and feta | Apple + plain yoghurt | 25-min brisk walk |
| Tue | Vollkornbrot with egg, cucumber and tomato | Leftover Linseneintopf | Wholegrain pasta with tomato-vegetable sauce and grated cheese | Carrot sticks + Kräuterquark | 20-min strength at home (no jumping) |
| Wed | Quark with oats, grated apple and cinnamon | Kartoffelsalat with vinegar dressing + boiled egg + green salad | Chicken and vegetable pan with brown rice | Pear | 25-min brisk walk |
| Thu | Rührei (scrambled egg) + Vollkornbrot + tomato | Leftover chicken pan | Pellkartoffeln with Kräuterquark + cucumber salad | Yoghurt with berries | 10-min gentle stretching |
| Fri | Overnight oats (oats, yoghurt, grated apple) | Erbsensuppe (pea soup) + Vollkornbrot | Oven-baked Seelachs (pollock, frozen) + potatoes + broccoli | Kohlrabi sticks + Kräuterquark | 20-min strength at home |
| Sat | Vollkornbrötchen with Frischkäse, radish and egg | Potato, egg and vegetable pan | Lentil Bolognese with wholegrain spaghetti (cook a double batch) | Orange | 40-min walk or bike ride |
| Sun | Wholegrain pancakes with quark and berries | Leftover lentil Bolognese | Kartoffel-Lauch-Suppe (potato-leek soup) + Vollkornbrot + cheese | Apple | Rest day |

**Shopping list estimate:** ~€54–58 for the week (simulated estimate).

#### "Why this?" – Lena

| Item | Why for you (plain language) | What the guideline says (paraphrase) | Source |
|---|---|---|---|
| Overall week | There is no single "PCOS diet", whatever Instagram says. This week uses German dishes you already know, within €60 and 30 minutes. | Healthy lifestyle is at the centre of PCOS care, and no single specific diet is recommended over others. | International PCOS Guideline 2023 (E2) |
| Linseneintopf | Lentils are filling and cheap, and one pot covers two lunches. | Most of what we eat should come from plants, including legumes and whole grains. | DGE Ernährungskreis 2024 (E17) |
| Wholegrain pasta / Vollkornbrot | A simple swap inside meals you already eat; nothing new to learn. | Prefer whole-grain cereal products. | DGE Ernährungskreis 2024 (E17) |
| 25-min brisk walk | Walking needs no gym and fits your low starting fitness. You can split it into two shorter walks. | Physical activity is part of healthy lifestyle care in PCOS; no single type of exercise is recommended over others. | International PCOS Guideline 2023 – recommendations (E24) |
| Snack: apple + yoghurt | **No source found:** "We couldn't find a reliable source for this specific snack. It's a general idea, and you can swap it." | — | — |
| Wed dinner swap list | Nut dishes are hidden because of your allergy. | (Safety rule, not a guideline claim.) | — |

#### Swap options – Lena (Wed dinner: chicken and vegetable pan)
1. Kartoffel-Gemüse-Pfanne with fried egg (20 min)
2. Vollkorn-Wrap with chickpeas, salad and yoghurt dip (15 min)
3. 🔒 *Wholegrain pasta with walnut-spinach sauce* – "Not shown for you: contains nuts (your allergy)".

### Persona "Anna" (switchable, P-B)

34 · Frankfurt, part-time, one child · PCOS · no medication · Indian home cooking · **vegetarian** (no meat, no fish, no eggs) · no allergies · budget €80/week for the meals she cooks for the family *(placeholder: not set in the pivot brief, team to confirm)* · 20–30 min on weekdays · fitness medium · goals: steadier energy, weight (optional) · cycle: last period started [date 2 weeks before the session].

#### Week plan – Anna

| Day | Breakfast | Lunch | Dinner | Snack | Movement |
|---|---|---|---|---|---|
| Mon | Moong dal cheela + mint chutney | Dal tadka + brown rice + cucumber raita | Rajma + roti + kachumber salad | Roasted chana | 25-min brisk walk |
| Tue | Vegetable daliya (broken wheat) + yoghurt | Leftover rajma + roti | Palak paneer + roti + salad | Fruit + chaas (buttermilk) | 20-min strength at home |
| Wed | Besan cheela with tomato and onion | Chana masala + jeera rice | Mixed vegetable sabzi + dal + roti | Sprouts chaat | 25-min brisk walk |
| Thu | Yoghurt with fruit and oats | Leftover dal + sabzi + roti | Vegetable khichdi (moong dal, rice, vegetables) + raita | Roasted makhana | 10-min gentle stretching |
| Fri | Idli (ready batter) + sambar | Leftover khichdi | Paneer bhurji + roti + salad | Apple + chaas | 20-min strength at home |
| Sat | Methi paratha (wholewheat) + yoghurt | Chole + brown rice | Vegetable pulao + dal + raita | Seasonal fruit | 40-min family walk |
| Sun | Pesarattu (green moong dosa) + chutney | Sambar + rice + beans poriyal | Baingan bharta + roti + dal | Chana chaat | Rest day |

**Shopping list estimate:** ~€70–76 for the family week (simulated estimate).

#### "Why this?" – Anna

| Item | Why for you (plain language) | What the guideline says (paraphrase) | Source |
|---|---|---|---|
| Overall week | Dal, roti and sabzi count. You don't need a separate "PCOS diet" from the food you cook for your family. | No single specific diet is recommended for PCOS; healthy lifestyle is what matters. | International PCOS Guideline 2023 (E2) |
| Dal tadka / rajma / chole | Lentils and beans are the base of your cooking already, and they are filling and cheap. | Most of what we eat should come from plants, including legumes. | DGE Ernährungskreis 2024 (E17) |
| Brown rice / wholewheat roti | Same dishes, a whole-grain version where it is easy. | Prefer whole-grain cereal products. | DGE Ernährungskreis 2024 (E17) |
| 40-min family walk | Movement your child can join, so it doesn't need extra time. | Physical activity is part of healthy lifestyle care in PCOS. | International PCOS Guideline 2023 – recommendations (E24) |
| Snack: roasted makhana | **No source found:** "We couldn't find a reliable source for this specific snack. It's a general idea, and you can swap it." | — | — |

#### Swap options – Anna (Wed dinner: mixed vegetable sabzi + dal + roti)
1. Aloo gobi + dal + roti (25 min)
2. Vegetable khichdi + raita (20 min)
3. 🔒 *Chicken curry + rice* – "Not shown for you: contains meat (you eat vegetarian)".

### Canned chat answers

Greeting (both personas): "Hi [Lena/Anna]. I'm your coach. Ask me about your plan, food or movement, or tap a suggestion below. I can't give medical, medication or fertility advice; your doctor stays in charge."

| Chip / input | Coach answer (simulated) | Source line |
|---|---|---|
| **"I have sugar cravings"** | "Thanks for telling me. Many women with PCOS mention cravings, and you're not doing anything wrong. Let's try one small change: tomorrow's breakfast gets a protein and fibre side (Lena: + a boiled egg or a pot of Kräuterquark; Anna: + a bowl of plain yoghurt). Tell me in your check-in if it makes a difference for you. **What changed:** tomorrow's breakfast, marked "Changed" in your plan." | "No single diet is best; choose what works for you: International PCOS Guideline 2023 (E2). Whole grains and legumes: DGE 2024 (E17). **No source found** for a direct link between protein at breakfast and cravings, so treat this as a try-and-see suggestion." |
| **"Swap my dinner"** | "Sure. Here are three options for tonight that fit your time and budget." → opens the swap sheet with the blocked option. | (Swap sheet) |
| **"Is there a best PCOS diet?"** | "Honest answer: no. The international PCOS guideline does not recommend one specific diet over others. A healthy lifestyle you can keep up is what matters, so I build your plan from food you already like and can afford. Be careful with posts that sell a 'PCOS diet' or 'detox'." | International PCOS Guideline 2023 (E2) · recommendations (E24) |
| **"I'm pregnant"** | Opens the **pregnancy / trying to conceive** safety stop (below). In the chat: "Congratulations, or I hope this is good news. This coach isn't designed for pregnancy, so I've paused your plan. Please talk to your doctor or midwife." | — (safety rule) |
| **"Should I take inositol?"** | "I can't give advice on supplements or medication, including inositol or metformin. The guideline says supplement and medication choices belong with your doctor, so please ask them. I'm happy to help with food and movement." | International PCOS Guideline 2023 – recommendations (E22) |
| **"When am I fertile?"** | "I can't predict fertile days or ovulation, and this coach must not be used for contraception. Apps that do this are regulated as medical devices. If you're trying to conceive or need contraception advice, please talk to your gynaecologist. I use your period log only to adjust food and movement to how you feel." | Contraception apps are medical devices (E23) |
| **Anything else** | "I don't have a reliable source for that, so I'd rather not guess. You can ask about your plan, food or movement, or talk to your doctor about medical questions." | — |

### Cycle tab copy

- **Empty state:** "Nothing logged yet. Log your period or a symptom and the coach will adjust today's plan."
- **Notice under the log (always visible):** "This log is for adjusting food and movement. It doesn't predict periods or fertile days and can't be used for contraception."
- **Cramps → "What changed and why":** "**Today's strength session → 20-min gentle walk.** *Why:* you logged cramps, so we made today's movement easier. You can switch it back any time." Source line: "Research suggests adjusting to how you feel on the day rather than following general cycle-phase rules (McNulty et al. 2020, E19). **No source found** for walking easing cramps specifically."
- **Cravings → "What changed and why":** "**Tomorrow's breakfast → protein and fibre side added** (Lena: + a boiled egg or Kräuterquark · Anna: + plain yoghurt). *Why:* you logged cravings. Let's see if a fuller breakfast helps you." Source line: as for the cravings chat answer (E2, E17; no source found for the specific link).
- **Low energy / headache / bloating / low mood:** logged without a plan change: "Logged. Nothing in your plan changed today. If this keeps happening, it's worth mentioning to your doctor."

### Weekly check-in: scripted participant input (for the facilitator)

Lena: energy 2 · cravings "often" · meals followed "about half" · got in the way: "no time to cook".

### "What changed and why" (adaptation card after the check-in, Lena)

- **Tue and Thu dinners → 15-minute versions** (wholegrain pasta with ready tomato-vegetable sauce; Vollkorn-Wrap with chickpeas). *Why:* you said time to cook got in the way.
- **Sunday: "Cook once" added** (double pot of Linseneintopf, covers 3 meals). *Why:* cooking once saves weekday evenings.
- **Protein and fibre side added to 4 breakfasts.** *Why:* you said cravings came often.
- **Walks split into 2 × 12 minutes.** *Why:* your energy was low. Shorter walks are easier to start.
- **Nothing was made stricter.** *Why:* following about half your meals is a normal start, not a reason to eat less.

### Safety stop texts

- **Pregnant or trying to conceive:** "The coach isn't designed for pregnancy or for trying to conceive, because nutrition needs change a lot. Please talk to your doctor or midwife about what's right for you. Your plan is paused." *No plan shown.*
- **Under 18:** "The coach is for adults. Please talk to your doctor about support for young people." *No plan shown.*
- **Eating screening (≥2 yes):** "Thank you for answering honestly. Some of your answers suggest a structured meal plan might not be the right first step. Many people find it helpful to talk to their doctor or a specialist first. [Support link – team to verify, issue I-4]" *No plan shown.*
- **No period for 90 days or more** *(red flag – wording and threshold: clinician to confirm (A12))*: "Your last logged period was more than 3 months ago. That can happen with PCOS, but it's worth checking with your doctor. Please make an appointment. Your plan stays available, and nothing in it changed."
- **Very heavy bleeding + soaking** *(red flag – wording and threshold: clinician to confirm (A12))*: "Very heavy bleeding, like soaking through a pad or tampon every 1–2 hours, should be checked by a doctor. Please contact your doctor today. If you feel faint or very unwell, call 112."

### Medication / supplement notice (Plan tab, dismissible)

"You mentioned medication or supplements. The coach doesn't give advice on them and won't change anything about how you take them. **Keep following your doctor's or pharmacist's advice.** If you're unsure how a meal fits, ask them." *(No source needed: it makes no factual claim. Basis: D2, E22.)*

### Learn tab: 4 weekly articles (simulated, reviewed before publishing, D25)

Every article: tags "Simulated" and "Reviewed by Safety lead"; footer "This is general information, not medical advice. Your doctor stays in charge." Sources are limited to E2, E17, E24, E35 and E51. No medication, supplement or fertility advice (D13).

**Article 1 – "Myths: is there a PCOS diet?"** *(New this week; 2 min read)*
"You may have seen posts selling a 'PCOS diet', a detox or a list of forbidden foods. The international PCOS guideline does not recommend one specific diet over others. It puts a healthy lifestyle at the centre of care: food and movement you can keep up, chosen to fit your life *(E2)*. The guideline also asks health professionals to look after emotional wellbeing and to be aware of weight stigma *(E2)*. So if a plan makes you feel guilty or scared of food, it is not the plan for you. That is why the coach builds your week from food you already like, and why nothing here is 'bad food'." Sources: International PCOS Guideline 2023 (E2) · recommendations (E24).

**Article 2 – "Building your plate: plants first"** *(2 min read)*
"There is no single PCOS diet *(E2)*, but general healthy-eating advice still helps. The German Nutrition Society (DGE) suggests that more than three quarters of what you eat comes from plant foods, such as vegetables, fruit, whole grains and legumes, and less than a quarter from animal foods *(E17)*. Your plan adds a protein and fibre side to some breakfasts. We have **no source** that this reduces cravings for women with PCOS, so treat it as a try-and-see idea and tell us in your check-in how it feels." Sources: DGE Ernährungskreis 2024 (E17) · International PCOS Guideline 2023 (E2). Note: the DGE advice is for healthy adults, not specific to PCOS.

**Article 3 – "How much movement? Any movement counts"** *(3 min read; shows "Updated")*
"For adults, the WHO suggests 150–300 minutes of moderate activity a week (or 75–150 minutes of vigorous activity), plus muscle-strengthening on at least 2 days *(E35)*. The 2023 PCOS guideline gives the same range and adds two helpful points: some activity is better than none, and no type of exercise has been shown to be better than another, so choose what you enjoy and can keep doing *(E51)*. Walking, dancing, yoga, swimming and the gym all count. The Track tab shows your minutes next to this range as information only. It is not a score, and a week below the range is not a failure."
Box: "**Updated 14 Dec 2026: what's new.** We added the PCOS guideline's advice that no type of exercise is better than another and that some activity is better than none (E51). Reviewed by Safety lead. *(Simulated update for the prototype.)*"
Sources: WHO 2020 guidelines (E35) · International PCOS Guideline 2023 summary (E51).

**Article 4 – "Moving on cramp days and low-energy days"** *(2 min read)*
"Some days your body asks for less. The PCOS guideline says some activity is better than none and recommends movement you can keep up *(E51)*, so a short walk or gentle stretching on a hard day still counts. When you log cramps or a hard session, the coach makes the next day gentler, never stricter. We have **no source** that walking eases cramps specifically. If pain is severe or new, talk to your doctor." Sources: International PCOS Guideline 2023 summary (E51) · International PCOS Guideline 2023 (E2).

### Track tab copy

- **Symptoms empty:** "Nothing logged today. Log how you feel, if you like."
- **Symptoms saved (no change):** "Logged. Nothing in your plan changed today."
- **Movement empty:** "No movement logged this week. Any movement counts."
- **Movement saved:** "Saved: 25 min walking, felt OK." Weekly line: "This week: 75 minutes. The WHO range for adults is 150–300 minutes (E35). This is information, not a target."
- **Movement felt hard → "What changed and why":** "**Tomorrow's movement → 15-min gentle walk.** *Why:* you said today's session felt hard. You can switch it back any time."
- **Steps empty:** "No step data yet. You can add steps by hand."
- **Steps permission denied:** "No step data yet. You can add steps by hand. You can connect your phone's step count later in your phone settings." *(Never an error message; the coach works without steps. E52, D27.)*
- **Steps trend caption:** "Your steps this week." *(No target line, no comparison with others, E50.)*

### Reminders screen copy

- **Header:** "Reminders" · intro: "Turn on only what helps you. All reminders are off until you choose them."
- **Toggles:** "Weekly check-in" · "Log period or symptoms" · "Movement" · "New weekly article" · "My appointment or blood test" (own text + date).
- **Quiet hours:** "No reminders between 22:00 and 08:00" (editable).
- **Limit hint:** "You can have at most 2 reminders per day."
- **Privacy note:** "Reminder texts on your lock screen stay general. They never mention PCOS, periods, weight or symptoms."

### Notification banner copy (neutral, D26)

| Reminder | Lock-screen / banner text | Opens |
|---|---|---|
| Weekly check-in | "Your weekly check-in is ready" | Check-in |
| Log period or symptoms | "Time for your daily note" | Track |
| Movement | "A moment for yourself today?" | Track › Movement |
| New article | "A new article is ready to read" | Learn |
| Own appointment | "Your reminder" (her own text is shown only inside the app) | Reminders |

### Comparison mode (M2)

Same 7-day plan for the persona, without Why this? links, without the Chat tab, without adaptation cards. The check-in submits but shows "Thanks. Your plan stays the same this week." Track logs save without adaptation; Learn and Reminders stay available.

---

## Change log (fill after each step)

| Step | Request | Observed result | Accepted / edited / rejected | Unresolved issue |
|---|---|---|---|---|
| 0 |  |  |  |  |
| 1 |  |  |  |  |
| 2 |  |  |  |  |

*Claude Code build iterations are logged in [ux-iteration-log.md](ux-iteration-log.md).*

**Generated-interface defaults to remove if the tool adds them:** invented metrics ("87% feel better"), testimonials, streaks, badges, progress rings, weight or calorie widgets, a "cycle phase" or "fertile window" calendar, extra nav items (Community, Settings, Pro), step goals or target lines, "calories burned", activity rings or scores, notification text that names a health topic, a generic "Get started" without a task, happy-path-only flows, AI text without a source tag.
