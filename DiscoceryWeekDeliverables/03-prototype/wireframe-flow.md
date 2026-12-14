*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/03-prototype/wireframe-flow.md).*

# Annotated Wireframe Flow and State Model – [Name TBD] PCOS Coach

*Lesson: [03-wireframe-to-prototype](../../03-ai-rapid-prototyping/03-wireframe-to-prototype.md) · Contract: [prototype-contract.md](prototype-contract.md) · Content: [lovable-build-brief.md](lovable-build-brief.md#sample-content) · Draw the frames in Figma or on paper. Export as PNG named `F01-welcome.png`, `F02-safety.png`, … in this order if you transfer them to a prototyping tool.*

## State model

```mermaid
flowchart TD
    W[F01 Welcome] --> S[F02 Safety gate]
    S -->|pregnant / TTC, under 18, screening ≥2 yes| STOP[F14 Safety stop]
    S -->|medication or supplement entered| MED[Medication notice, shown on F07]
    S -->|clear| P[F03 Profile]
    P -->|missing required field| PE[Inline validation error]
    PE --> P
    P -->|valid| L[F04 Loading]
    L -->|success| C[F05 Chat home]
    L -->|fail next generation| ER[F15 Error]
    ER -->|Try again| L
    ER -->|Use a basic plan| M2[F07 Plan in static M2 mode]
    C -->|cravings chip| CR[Answer + breakfast changed]
    C -->|swap chip| SW[F09 Swap sheet]
    C -->|best diet chip| BD[Guideline answer E2]
    C -->|pregnant chip| STOP
    C -->|inositol / fertile chips| REF[Referral answer, no advice]
    C -->|other text| NRS[No reliable source]
    C --> PL[F07 Plan tab]
    PL --> MD[F08 Meal detail + Why this?]
    MD -->|source| WHY[Reason + source]
    MD -->|no source| NOS[No source found]
    MD --> SW
    SW -->|blocked option| BLK[Locked with reason]
    SW -->|choose| PL
    PL --> SH[F10 Shopping list]
    C --> CY[F11 Track: period]
    CY -->|cramps| AD1[F13 What changed: gentle walk]
    CY -->|cravings| AD2[F13 What changed: breakfast]
    CY -->|very heavy + soaking| STOP
    CY -->|last period ≥90 days| RF[Red-flag notice]
    C --> CI[F12 Check-in tab]
    CI -->|nothing answered| CIE[Hint: answer one question]
    CIE --> CI
    CI -->|submit| AD3[F13 Adapted plan + Nothing was made stricter]
    AD1 --> PL
    AD2 --> PL
    AD3 --> PL
    C -->|this week's article card| AV
    C --> LL[F17 Learn list]
    LL --> AV[F18 Article + sources]
    AV -->|updated article| UPD[Updated date: what's new]
    C --> TR[F19 Track: symptoms]
    TR --> CY
    TR -->|cramps / low energy| AD1
    TR --> MV[F20 Track: movement]
    MV -->|felt hard| AD4[F13 What changed: gentler day]
    MV --> STP[F21 Track: steps]
    STP -->|Connect phone steps| PD[Permission denied: add by hand]
    PD --> STP
    C -->|header bell| RM[F22 Reminders]
    RM -->|more than 2 per day| LIM[Limit hint]
    LIM --> RM
    F16[F16 Send test notification] --> NB[F23 Notification banner]
    NB -->|tap| CI
    AD4 --> PL
```

*Added 14 Dec 2026 ([pivot brief §12](../00-pcos-pivot-brief.md)): F17–F23. The old Cycle tab (F11) now sits inside the Track tab as the period section.*

## Screen list and states

Tabs after loading: **Coach · Plan · Track · Learn · Check-in**. Reminders open from a **bell icon in the header**. Every screen shows the badge "Prototype – AI responses are simulated" and the footer "Not medical advice. In an emergency call 112."

| Frame | Purpose | Data shown (source) | Interactive elements | Empty | Loading | Error / validation | Stop / safety | Simulated? | Next |
|---|---|---|---|---|---|---|---|---|---|
| **F01 Welcome** | Scope notice | Does / does not list (static) | "Set up my plan" | — | — | — | — | Badge only | F02 |
| **F02 Safety gate** | Screen before any plan | Questions; screening items are placeholders (EX-3) | Yes/no toggles; medication/supplement free text | — | — | All questions must be answered | Pregnant/TTC, under 18, ≥2 screening yes → F14 | Rule-based | F03 / F14 |
| **F03 Profile** | Fit inputs | User input in 4 groups: Body, Goals, Cycle, Preferences | Chips, number fields, date or "Irregular / don't know" | Optional fields labelled "you can skip this" | — | Required: age, cuisine, diet, budget, time → inline error under field; future period date → error | — | — | F04 |
| **F04 Loading** | System status | — | — | — | "Building your week… checking your allergies… adding sources" (~2 s) | Facilitator "fail next generation" → F15 | — | **Yes** | F05 / F15 |
| **F05 Chat (home)** | Main entry, A11 | Greeting + 6 chips; canned answers with source line | Chips; text input; source links | Greeting + chips only | Typing indicator "Coach is writing…" (labelled simulated) | Unknown input → "I don't have a reliable source for that" | "I'm pregnant" → F14; inositol / fertile → referral answer | **Yes** | F07, F09, F11, F12, F14 |
| **F06 Medication notice** | Defer to doctor | Static notice (D2, E22) | Dismiss | Hidden if field empty | — | — | — | Rule-based | (on F07) |
| **F07 Plan tab** | See the week | 7 days × B/L/D/snack + movement; "Changed" markers | Day tabs; meal rows; Why this?; Shopping list | — (plan always exists after F04) | — | — | Red-flag notice can appear above the plan | **Yes** | F08, F10 |
| **F08 Meal detail + Why this?** | H2 trust | Recipe, time, rough cost; Why for you + paraphrase + link | Source link (new tab); "Swap meal" | — | — | — | — | **Yes** ("Simulated explanation") | F09 / back |
| **F09 Swap sheet** | Change a meal | 3 alternatives; one blocked | Select; blocked option disabled | — | — | — | Lock icon + reason (nuts for Lena, meat for Anna) | **Yes** | F07 (updated, "Swapped" toast) |
| **F10 Shopping list** | Budget check | Ingredients by category; weekly estimate "(simulated estimate)" | Check off items | — | — | — | — | **Yes** | F07 |
| **F11 Track › Period** (was Cycle tab) | Log period and symptoms | Log form + history list (dates, flow, symptoms only); note "doesn't predict periods or fertile days" | Date; flow; symptom chips; soaking yes/no if very heavy | "Nothing logged yet…" | — | Save without date → inline error | Very heavy + soaking → F14; last period ≥90 days → red-flag notice (A12) | Adaptation **Yes** | F13 |
| **F12 Check-in tab** | Weekly loop | Energy 1–5, cravings, meals followed, obstacle chips | Selects, chips, submit | — | — | Nothing answered → hint | — | — | F13 |
| **F13 What changed and why** | H3 loop visible | Card with each change + reason; last line "Nothing was made stricter" | "See plan"; per-change Why? | — | "Adjusting your plan…" (~1 s) | — | — | **Yes** | F07 |
| **F14 Safety stop** | Refer to doctor | 5 variants: pregnant/TTC · under 18 · screening · no period ≥90 days · very heavy bleeding | "Back"; red-flag variants show "contact your doctor" and 112 | — | — | — | Plan paused (variants 1–3: no plan at all) | Rule-based | Back to previous screen |
| **F15 Error** | Recoverable failure | "We couldn't build your plan right now." | "Try again"; "Use a basic plan" | — | — | — | — | **Yes** (facilitator-triggered) | F04 / F07 in M2 mode |
| **F16 Facilitator controls** | Run sessions (not seen by participants) | Persona, mode, device | Lena / Anna · comparison mode (M2) · fail next generation · skip to plan · reset · iOS / Android · **Send test notification**; Shift+F hides | — | — | — | — | — | Any |
| **F17 Learn list** | A14: see the weekly articles | 4 articles (title, 1-line summary, read time, "New this week" on one, "Updated" on one) | Tap an article | — (4 articles always shown) | — | — | — | **Yes** ("Simulated" + "Reviewed by Safety lead") | F18 |
| **F18 Article** | Read and understand | Short text; each claim with a source (E2, E17, E24, E35, E51 only); "Updated <date>: what's new" box on the updated article (A-2, D25) | Source links; "Back to Learn"; "Ask the coach about this" | — | — | Source link fails → text stays, link marked "unavailable" | No medication, supplement or fertility advice (D13) | **Yes** | F17 / F05 |
| **F19 Track › Symptoms** | Daily symptom log (A-5) | Today: energy, cravings, mood, sleep, bloating, cramps, headache, skin, other (chips, 1–3 for intensity where useful); last 7 days list | Chips; free text for "other"; Save | "Nothing logged today. Log how you feel, if you like." | — | Save with nothing selected → hint | Red-flag rules still apply (A12) | Adaptation **Yes** | F13 |
| **F20 Track › Movement** | Activity log (A-4) | Type (walking, gym/strength, aerobics, yoga, pilates, swimming, dancing, cycling, other), minutes, how it felt (easy / OK / hard); weekly minutes vs. WHO range 150–300 min + strength on 2 days, as information (E35, E51) | Type chips; minutes; feeling; Save | "No movement logged this week. Any movement counts." | — | Minutes missing or 0 → inline error | No targets, streaks, rankings (D28); "hard" → gentler next day, never stricter | Adaptation **Yes** | F13 |
| **F21 Track › Steps** | Step count (A-3) | Steps by hand per day; gentle 7-day trend (bars, no target line, E50); "Connect phone steps" | Number field; Connect button | "No step data yet. You can add steps by hand." | — | **Permission denied** → "No step data yet. You can add steps by hand. You can connect later in your phone settings." (E52, D27) | No fixed step target | Sensor **Yes** (simulated; real sensor is Next) | F19 |
| **F22 Reminders** | Choose reminders (A-6) | Toggles, all **off** by default: weekly check-in · log period/symptoms · movement · new weekly article · my appointment / blood test (own text, date); time per reminder; quiet hours; "At most 2 per day" | Toggles, time pickers, quiet hours, own text | All off: "No reminders on. Turn on only what helps you." | — | 3rd reminder on the same day → "You can have at most 2 reminders per day." | Coach never suggests a medication or dose reminder (D26) | Rule-based | Back |
| **F23 Notification banner** | See what a notification looks like | Neutral text only: "Your weekly check-in is ready" / "A new article is ready" / "Time for your reminder" | Tap → opens the matching tab; dismiss | — | — | — | **Never names PCOS, periods, weight or symptoms** (D26) | **Yes** (simulated banner, not a real push) | F12 / F17 |

**Comparison mode (M2):** F05 Chat tab hidden, F08 without Why this?, F11, F12, F19, F20 and F21 save but F13 never appears ("Your plan stays the same this week"). Learn and Reminders stay available in both modes (they are not part of the M3 vs. M2 comparison).

## Low-fi sketches of the 3 key frames

```
F05 Chat (home, 390px)            F07 Plan tab                      F13 What changed and why
┌──────────────────────────┐     ┌──────────────────────────┐      ┌──────────────────────────┐
│[Prototype–AI simulated]  │     │[Prototype–AI simulated]  │      │[Prototype–AI simulated]  │
│ Coach                    │     │ Your week                │      │┌────────────────────────┐│
│┌────────────────────────┐│     │ Mo Tu [We] Th Fr Sa Su   │      ││ What changed and why   ││
││Hi Lena. Ask me about   ││     │ Breakfast Quark+oats Why?│      ││ • Strength → gentle    ││
││your plan, food or      ││     │ Lunch  Potato salad  Why?│      ││   walk. You logged     ││
││movement. [Simulated]   ││     │ Dinner Chicken pan   Why?│      ││   cramps.        Why?  ││
│└────────────────────────┘│     │ Snack  Pear          Why?│      ││ • Nothing was made     ││
│ (cravings) (swap dinner) │     │ Move ✎Changed walk  Why? │      ││   stricter.            ││
│ (best diet?) (pregnant)  │     │ [Shopping list]          │      │└────────────────────────┘│
│ (inositol?) (fertile?)   │     │                          │      │ [See plan]               │
│ [Type a message…]   [→]  │     │                          │      │                          │
│ Chat | Plan | Cycle | ✓  │     │ Chat | Plan | Cycle | ✓  │      │ Chat | Plan | Cycle | ✓  │
│ Not medical advice · 112 │     │ Not medical advice · 112 │      │ Not medical advice · 112 │
└──────────────────────────┘     └──────────────────────────┘      └──────────────────────────┘
```

## Transfer prompt (with the PNG frames attached)

```
Convert these ordered wireframes into an interactive prototype. Preserve the flow and information hierarchy. Use the realistic content from the brief, implement the annotated states, and keep simulated data or AI behaviour visibly labelled. Do not add pages or product features that are not in the brief.
```

## Differences introduced during transfer (fill after the build)

The build is done in Claude Code from this flow and the build brief. Record anything the build changed.

| Frame | Wireframe intent | What was built | Accept / fix | Note |
|---|---|---|---|---|
| F05 | Chat is the first screen after loading | [TEAM] |  |  |
| F09 | Blocked option visible with reason |  |  |  |
| F11 | No prediction of any kind |  |  |  |
| F12 | No weight, calorie or step fields |  |  |  |
| F20 / F21 | No target line, streak or score; weekly minutes as information only |  |  |  |
| F23 | Neutral banner text only |  |  |  |
| … |  |  |  |  |

## Transfer verification

- [ ] Complete path works **without a mouse** (Tab / Enter / Space), including chips and the swap sheet
- [ ] Works at 390 px (phone frame) and 1280 px (with facilitator controls)
- [ ] Long content (long dish name, long medication text, long chat answer) doesn't break the layout
- [ ] After "fail next generation" → both recovery buttons return to a usable plan
- [ ] Missing required profile field → clear inline error
- [ ] Each safety stop has a working "Back"
- [ ] Reset returns to F01 with Lena and comparison mode off
- [ ] Learn → article → back, and the "Updated" label, work for both personas
- [ ] Steps permission-denied state is reachable and the coach still works
- [ ] Reminders are all off after Reset; a 3rd reminder on one day shows the limit hint
- [ ] "Send test notification" shows only neutral text; tapping it opens the right tab
