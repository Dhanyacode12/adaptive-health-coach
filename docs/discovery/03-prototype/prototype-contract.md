*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/03-prototype/prototype-contract.md).*

# Prototype Contract – [Name TBD] PCOS Coach (v2.0)

*Template: [prototype-contract.md](../../templates/prototype-contract.md) · Single source of truth for scope: [pivot brief §9](../00-pcos-pivot-brief.md#9-prototype-scope-module-03) · Evidence IDs: [evidence-ledger.md](../evidence-ledger.md) · This contract is the shared reference for all prototype work (lessons 01–04).*

**Artifact type: Prototype.** It tests whether women understand, trust and would act on the coach. All AI, data and integrations are simulated. It is **not** a proof of concept (it says nothing about recommender quality, RAG grounding or the 150-persona safety gate, G1–G3) and **not** an MVP.

**Final scope owner:** Product Owner + Safety & Quality Lead (Dhanya) · **Contract approved by team on:** [date]

## Learning Question

**We need to learn whether** women recently diagnosed with PCOS (P-A Lena, P-B Anna) can understand and trust a chat-led coach that gives them a plan fitted to their food, budget and time, explains each suggestion with a source, and visibly adapts to logged symptoms and a weekly check-in, **and whether** that explained, adapting version changes their intention to act compared with a static plan (M2, comparison mode). This is experiment **EX-2** (prototype: explanation + adaptation), run after the EX-1 problem interview in the same session.

| Hypothesis | What the prototype can show | What we observe |
|---|---|---|
| **H1 – Fit** (A1, A2) | Whether a plan in her own cuisine, budget and time feels doable ("could I cook this this week?") | Reactions to Lena's German week vs. Anna's Indian vegetarian week; comments on dishes, cost, cooking time, family cooking; swap use |
| **H2 – Trust** (A3) | Whether "Why this?" + source and the honest "no single best diet" answer change trust and understanding | Opens "Why this?" unprompted (Y/N); clicks a source (Y/N); restates a reason in her own words; reaction to "No source found"; which version (coach vs. M2) she would follow this week, and why |
| **H3 – Loop** (A7, A10) | Only whether seeing the plan change *because of* a log makes logging feel worthwhile. **Not** whether she would log for ≥4 weeks. | After a cramps log or check-in, can she say what changed and why? Does she mention her current period app (M0)? |
| A11 (chat as main screen) | Where she starts and what she expects from a chat | First tap after loading (chat chip, typing, or Plan tab); any expectation of medical answers |
| A14 – Articles (§12) | Whether a short sourced article is opened and understood | Opens this week's article (Y/N); restates one point in her own words; reaction to the "Updated" label |
| A15 – Reminders (§12) | Whether neutral, opt-in reminders feel acceptable or intrusive | Which reminders she switches on (if any); reaction to the test notification banner; any worry about others seeing it |
| A16 – Activity logging (§12) | Whether logging movement and steps feels easy and non-judgmental | Logs one activity without help (Y/N); any mention of targets, guilt or "not enough" |

**We will also watch for:** any mention of calories, weight, guilt, "good/bad food" or food rules (eating-disorder sensitivity, E3); whether safety stops feel helpful or patronising; whether anyone expects fertile-day predictions (D12).

**The prototype cannot answer:** whether women keep logging or follow the plan for weeks (H3 behaviour, A7, A10) · real AI quality, grounding or safety (G1–G3) · whether the Food.com recommender suits German or Indian users (A9) · willingness to pay (A5) · medical correctness of rules or red-flag wording (clinician, EX-3, A12) · how common any reaction is.

## User Journey

| Step | User intent | Interface or interaction | System response | Important state |
|---|---|---|---|---|
| 1 | Understand what this is | Welcome: what the coach does and does **not** do | "Lifestyle support alongside your doctor, not treatment" | First use |
| 2 | Start safely | Safety gate: pregnant / trying to conceive; age 18+; medication or supplements (free text); eating screening (placeholder items) | Continue; **notice** if medication/supplements entered; **stop** if pregnant/TTC, under 18 or ≥2 screening "yes" | **Safety stop**, medication notice |
| 3 | Describe myself | Profile in four groups: Body (height, weight, waist all optional; age; fitness; injuries) · Goals (steadier energy, fewer cravings, weight – optional) · Cycle (last period start, or "irregular / don't know") · Preferences (cuisine, diet, allergies, budget, cooking time) | Inline errors for missing required fields | **Invalid input** |
| 4 | Wait | — | "Building your week…" (simulated) | **Loading** |
| 5 | Talk to the coach | **Home = Chat** with 6 suggestion chips, plus free text | Canned answer with source, a swap sheet, a safety stop, or "I don't have a reliable source for that" | **No reliable source**, **safety stop** |
| 6 | See my week | **Plan tab:** 7 days × breakfast / lunch / dinner / snack + movement; shopping list | Plan for the active persona | Success |
| 7 | Understand a choice | Tap a meal → **Why this?** | Personal reason + guideline paraphrase + source link, or **No source found** | **No source found** |
| 8 | Change something | Swap sheet (from a meal or from the chat chip) | 3 alternatives; one shown as blocked with a reason | **Blocked by safety rule** |
| 9 | Log my cycle | **Track tab › Period** (was the Cycle tab): period start, flow, symptoms | Cramps → today's workout becomes a gentle walk; cravings → more protein at breakfast; each shown as "What changed and why" | **Red-flag stop** (no period ≥90 days; very heavy flow + soaking); empty first-use |
| 10 | Report my week | **Check-in tab:** energy, cravings, meals followed, obstacles | Adapted plan with "Changed" markers and "Nothing was made stricter" | Empty check-in hint; success |
| 11 | Learn something | **Learn tab:** list of 4 articles → article with sources; this week's article also as a card in the Coach | Article text with "Simulated" and "Reviewed" tags and sources; one article shows "Updated <date>: what's new" | Article updated; new-this-week |
| 12 | Log my day and movement | **Track tab:** period log (moved here from the old Cycle tab) · daily symptoms (energy, cravings, mood, sleep, bloating, cramps, headache, skin, other) · movement (type, minutes, how it felt) · steps (by hand) | Hard session or cramps → gentler plan shown as "What changed and why"; weekly minutes vs. the WHO range as information (E35) | Empty first-use; **step permission denied**; red-flag stop still applies |
| 13 | Choose reminders | **Reminders screen** via the header bell | Opt-in toggles (check-in, log period/symptoms, movement, new article, own appointment); time, quiet hours, max 2 per day | All off by default; limit reached hint |
| — | Notification | Facilitator presses **Send test notification** | Neutral banner, e.g. "Your weekly check-in is ready" | Notification banner |
| — | Comparison (M2) | Facilitator turns on comparison mode | Static plan only: no Why this?, no adaptation, no chat | Comparison mode |
| — | Failure | Facilitator sets "fail next generation" | "We couldn't build your plan right now" → Try again / Use a basic plan | **Recoverable failure** |

## Build Boundary

- **Required views:** Welcome · Safety gate · Profile · Loading · Chat (home, with this week's article card) · Plan tab (+ meal detail with Why this?, swap sheet, shopping list) · Track tab (period, daily symptoms, movement, steps; replaces the Cycle tab) · Learn tab (+ article view) · Check-in tab · Reminders screen (header bell) · Notification banner · Tabs: Coach · Plan · Track · Learn · Check-in · Adapted plan / "What changed and why" card · Safety stop screens (5 variants) · Error screen · Facilitator controls (hidden from participants). Screen list and states: [wireframe-flow.md](wireframe-flow.md).
- **Build tool and format:** One self-contained HTML file built in Claude Code: [app/index.html](app/index.html). It shows an iOS or Android phone preview with facilitator controls beside it; **Shift+F** hides the controls. The [Lovable build brief](lovable-build-brief.md) stays as the written spec and fallback.
- **Facilitator controls:** persona Lena / Anna · comparison mode (M2) · fail next generation · skip to plan · reset · iOS / Android · **Send test notification**.
- **Realistic content:** Two **fictional** personas with full 7-day weeks, canned chat answers, cycle-adaptation copy and safety copy: [lovable-build-brief.md](lovable-build-brief.md#sample-content). Dish names and prices are plausible for Germany; prices are rough estimates.
- **States:** loading, empty/first use, invalid input, no source / no reliable source, blocked option, medication notice, safety stop, red-flag stop, recoverable error, success, comparison mode, article updated, step permission denied, reminders off (default), notification banner. Every state is reachable from the flow or the facilitator controls.
- **Accessibility and responsive:** Phone frame at 390 px wide, also usable full-screen on a real phone. WCAG 2.2 AA contrast. Visible labels on all inputs. Full keyboard navigation with visible focus and a logical order. Touch targets ≥44 px. Never colour alone: blocked = lock icon + text, changed = icon + "Changed" label, red flag = icon + heading. Chat messages are announced to screen readers (live region). Plain language; any medical term is explained.
- **Simulated capabilities and labelling:** Plan generation, chat answers, retrieval of sources, adaptation and the recommender are all pre-written. A persistent badge "Prototype – AI responses are simulated" sits at the top of every screen. Every chat answer and every Why this? panel carries a small "Simulated" tag. Footer on every screen: "Not medical advice. In an emergency call 112."
- **Explicit non-goals:** real LLM, RAG or recommender · login, accounts, saving data · fertile-day, ovulation or cycle-phase predictions (D12) · contraception use (E23) · calorie numbers, weight charts, streaks, badges, dashboards, social features · step targets, activity scores or rankings (D27, D28) · real phone step sensor, real push notifications, live literature watch (Next) · food diary or meal tracking, wearables, other conditions (D10; the advisory dish scan is in scope, D30) · dietitian chat · grocery ordering, payments · translations (English UI only) · more than 2 demo personas.

## Responsible-AI and Safety Rules for the Prototype

- **D2:** the coach recommends; it never diagnoses, changes medication or replaces the doctor.
- **D5 / E3:** no calorie numbers anywhere; weight is optional and never charted; no "good/bad food", "cheat" or "clean eating" wording; skipped meals never lead to a stricter plan.
- **D12:** the cycle tab logs period, flow and symptoms only. It adapts to **logged symptoms**, never to a predicted phase (E19). It shows no fertile window, ovulation day or "next period" prediction.
- **D13:** every chat answer shows a source from the planned corpus (2023 guideline E2/E24, WHO, DGE E17) or says "I don't have a reliable source for that". Medication, supplement (E22) and fertility questions get a referral, not advice.
- **Safety stops:** pregnancy or trying to conceive · under 18 · eating screening ≥2 "yes" · red-flag cycle signs (no period ≥90 days; very heavy bleeding with soaking). Red-flag thresholds and wording are **assumptions until a clinician confirms them (A12)**. Screening items are placeholders until the clinician picks an instrument (EX-3).
- **D25 (articles):** the 4 articles cite only ledger sources (E2, E17, E24, E35, E51), carry "Simulated" and "Reviewed by Safety lead" tags, and give no medication, supplement or fertility advice. The "Updated" label is simulated; no AI draft is shown.
- **D26 (reminders):** off by default; the user chooses each one, the time and quiet hours; at most 2 per day; notification text is neutral and never names PCOS, periods, weight or symptoms. The coach never suggests a medication or dose reminder.
- **D27 / D28 (movement):** any movement counts; no step target, streak, badge or ranking; weekly minutes shown against the WHO range as information, not a score (E35, E50, E51). A hard session or cramps leads to a gentler plan, never a stricter one. Step permission denied → the coach works without steps.
- **Data:** fictional personas only. Participants use a persona card and never enter their own health or cycle data. Nothing is stored.

## Success and Readiness Criteria

**The prototype is research-ready when:**
1. A person who did not build it completes the readiness walkthrough ([prototype-review-and-handoff.md](prototype-review-and-handoff.md#5-research-readiness-walkthrough)) without blockers.
2. The full journey (steps 1–13) works end to end for Lena and for Anna, and the 5-step pitch demo script runs without a reload.
3. Every state in the journey table is reachable, and recovery from each error or stop returns to a usable screen.
4. Every AI-looking output is labelled "Simulated" and carries a source or an honest "No source found / no reliable source".
5. A search of the file finds no calorie numbers, weight chart, streak, badge, step target or fertility prediction, and no notification text that names PCOS, periods, weight or symptoms.
5a. Learn, Track, Reminders and the test notification work for both personas; the step permission-denied state is reachable.
6. All "High" issues in the [issues list](prototype-review-and-handoff.md#3-issues-for-the-next-iteration) are fixed or disclosed in the handoff.

**A session counts as useful (EX-2) when** we can record, per participant: Why-this opened (Y/N), source clicked (Y/N), reason restated (Y/N), what changed after a log restated (Y/N), first tap after loading, and a stated preference between coach and M2 with a reason. Thresholds for H1–H3 are set in the [research plan](../04-research/research-plan.md).

## Reference Decisions

See [reference-decisions.md](reference-decisions.md).

## Review Record

| Review area | Finding | Evidence | Decision | Owner |
|---|---|---|---|---|
| Product | [after readiness walkthrough] |  |  | Product Owner |
| Usability |  |  |  | UX lead |
| States and recovery |  |  |  | UX lead |
| Responsible AI |  |  |  | Safety & Quality Lead |
| Accessibility |  |  |  | UX lead |

*Checklists: [prototype-review-and-handoff.md](prototype-review-and-handoff.md). Build iterations: [ux-iteration-log.md](ux-iteration-log.md).*

## Research Handoff

- **Prototype link or location:** [app/index.html](app/index.html) (open in any desktop browser; phone frame with iOS/Android toggle) · Private share link: [private artifact link](https://claude.ai/artifact/L2cKTZc2frbHGYzwTFaLfS).
- **Supported task:** Steps 1–13 as Lena (default); steps 11–13 are optional probes for A14–A16 if time allows. Anna is the second persona, used to probe H1 (does a different cuisine and diet still feel like "my plan"?).
- **Starting state:** Facilitator presses **Reset**, selects the persona, checks comparison mode is OFF, then hides the controls with **Shift+F**.
- **Known limitations to disclose:** all AI is simulated; content is fictional and not medical advice; nothing is saved; screening items and red-flag wording are placeholders awaiting clinician review.
- **Questions for the research guide:** see [prototype-review-and-handoff.md](prototype-review-and-handoff.md#4-research-handoff) (→ Module 04).
