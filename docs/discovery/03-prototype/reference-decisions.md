*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/03-prototype/reference-decisions.md).*

# Reference-Decision Record – [Name TBD] PCOS Coach Prototype

*Lesson: [02-prototype-from-a-reference](../../03-ai-rapid-prototyping/02-prototype-from-a-reference.md) · Contract: [prototype-contract.md](prototype-contract.md) · Evidence IDs: [evidence-ledger.md](../evidence-ledger.md)*

**Rule:** We do **not** upload screenshots of other companies' apps (Clue, Flo, PCOS apps from E13, ChatGPT, meal-planner apps) to any AI tool. They are proprietary, and their identity must not be copied. We use (a) our own team sketches and (b) widely used interaction **patterns**, described in words. Observations below come from public store listings and general familiarity with the app categories; they are not claims about any one product's design rationale. Product content, name and look are original.

## References used

| # | Reference | Type | Permission / source | Uploaded to AI tool? |
|---|---|---|---|---|
| REF-1 | Team paper sketch: chat home + bottom tabs (Chat · Plan · Cycle · Check-in) | Team sketch | Own work | Yes, photo with no personal data [TEAM TO DO] |
| REF-2 | **Chat-app pattern:** message bubbles, suggestion chips above the composer, typing indicator | Generic pattern (messaging apps, chat assistants) | Pattern description only | No; described in text |
| REF-3 | **Period-log pattern (Clue/Flo style):** log period start, flow level and symptom chips; history list | Generic pattern, common in period apps | Pattern description only | No |
| REF-4 | **Meal-plan pattern:** day tabs × meal slots, swap sheet, shopping list | Generic pattern, common in meal-planning apps | Pattern description only | No |
| REF-5 | **Citation card:** claim + source link, like footnotes on health-information sites | Generic pattern | Pattern description only | No |
| REF-6 | Claude Code's first generated build ([ux-iteration-log.md](ux-iteration-log.md)) | AI-generated concept | Own output | — |

## Analysis prompt for REF-1 (team sketch), before rebuilding

```
Analyse this sketch as a reference. Identify information hierarchy, navigation, primary actions, interaction states, and likely accessibility or usability concerns. Do not rebuild it yet. Distinguish direct observations from interpretation and ask about missing product context.
```

## Decisions

| Reference | Retain | Change | Reject | Reason |
|---|---|---|---|---|
| **REF-2 Chat apps** | Chat as the home screen; suggestion chips so users know what to ask; free text allowed | Every coach message carries a "Simulated" tag and a source line, or "I don't have a reliable source for that"; chips steer to the 6 tested questions | Open-ended "ask me anything" promise; human-like persona with a face and name; typing animation that suggests a live person; confident answers without sources | D13: answers only from the corpus with a source. A general chat raises expectations of medical answers (A11) and LLM diet advice degrades for personal cases (E16). |
| **REF-3 Period logs (Clue/Flo style)** | Quick log: start date, flow level, symptom chips; simple history list of what she logged | Logging changes **today's plan** with a visible "What changed and why" card; red-flag follow-up for very heavy flow; a permanent note "doesn't predict periods or fertile days" | **Fertile-window or ovulation predictions, cycle-phase calendar, "next period in X days" countdown, pregnancy-chance indicator,** conception or contraception modes, phase-based workout rules | D12. Contraception apps are Class IIb medical devices (E23). Cycle-phase effects on exercise are trivial and phases are hard to predict with irregular PCOS cycles (E19). Users may expect predictions from these apps: we disclose instead of hiding (contradiction E19 vs. pitch). |
| **REF-4 Meal-plan apps** | Day tabs; meals in a fixed order; swap in one tap; shopping list grouped by category | One day at a time on a 390 px screen; the blocked option stays visible **with its reason** instead of being hidden; cost shown as a rough weekly estimate | Calorie and macro totals, weight-goal progress bars, "on track / off track" colours, infinite shuffle | D5 / E3: no calorie numbers, weight focus or judgement. Showing the block makes the safety rule visible (H2 trust). Infinite shuffle tests nothing. |
| **REF-5 Citation card** | Claim + source + link | Split into "Why for you" (personal) → "What the guideline says" (paraphrase) → source; honest "No source found" variant | Long abstracts, jargon, "studies show" without a link | H2 is about comprehension: personal reason first, evidence second. Only verified ledger sources (E2, E17, E19, E24) are cited. |
| Typical health / wellness app conventions (not one app) | Encouraging progress feedback in words ("Nothing was made stricter") | — | Streaks, badges, weight charts, before/after imagery, red "you failed" states, "cheat day" or "clean eating" wording | Gamified and weight-focused feedback is risky given higher eating-disorder odds in PCOS (E3); out of contract. |
| REF-1 Team sketch | [TEAM TO FILL after analysis] |  |  |  |
| REF-6 First Claude Code build | [TEAM TO FILL from the iteration log] |  |  | e.g. reject any added cycle-phase widget or progress ring |

## Compare and iterate (after the revised version)

| Question | Finding | Change required |
|---|---|---|
| What became clearer? | [TEAM] |  |
| What important structure was lost? |  |  |
| What was copied without justification? | Check especially: does the Cycle tab look like a prediction calendar? |  |
| Which state or interaction is still missing? |  |  |
| What remains untestable? | Long-term logging and adherence (H3); real chat and recommender quality (G2, G3) | Out of prototype scope (contract) |

## Quality review

- [x] Source and permission recorded · [x] No confidential or personal data uploaded
- [x] Retained patterns support the target user's task · [x] Content and identity original
- [ ] Accessibility and failure states reassessed in the built version [UX lead, after Step 8]
- [x] Material changes explained
