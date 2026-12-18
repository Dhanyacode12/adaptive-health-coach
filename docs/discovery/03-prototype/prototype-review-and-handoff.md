*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/03-prototype/prototype-review-and-handoff.md).*

# Prototype Review, Iteration Issues and Research Handoff – [Name TBD] PCOS Coach

*Lessons: [01](../../03-ai-rapid-prototyping/01-prototype-from-a-brief.md) (evaluate v1) and [04](../../03-ai-rapid-prototyping/04-build-team-prototype.md) (team prototype + handoff) · Contract: [prototype-contract.md](prototype-contract.md) · Build log: [ux-iteration-log.md](ux-iteration-log.md) · Module 03 showcase artifact*

Owners are roles: **PO/SQ** = Product Owner + Safety & Quality Lead · **Data/Business** = Data/Business lead · **UX** = UX lead.

## 1. First-version evaluation (walk through as Lena, then Anna)

| Check | Pass? | Note |
|---|---|---|
| The next action is obvious on every screen | [ ] |  |
| Every screen contributes to the learning question (H1–H3, EX-2) | [ ] |  |
| System status and errors are visible (loading, typing, error, stops) | [ ] |  |
| Simulated AI is clearly labelled (badge + "Simulated" tag on every chat answer and Why this?) | [ ] |  |
| Success states are observable ("What changed and why" after a cramps log and after the check-in) | [ ] |  |
| Nothing promises unavailable functions (fertile days, period prediction, food photo, wearables, real chat) | [ ] |  |
| No invented metrics, testimonials, streaks, badges, calorie numbers or weight charts | [ ] |  |
| Every AI-looking output shows a source, "No source found" or "I don't have a reliable source for that" | [ ] |  |
| Lena's week contains no nuts; Anna's week contains no meat, fish or eggs | [ ] |  |
| No "good/bad food", "cheat" or "clean eating" wording; nothing is made stricter after a lapse | [ ] |  |
| *(§12)* No step target, streak, score, ranking or "calories burned" on Track; weekly minutes are labelled "information, not a target" | [ ] |  |
| *(§12)* Every article claim cites only E2, E17, E24, E35 or E51 (or says "no source"); articles carry "Simulated" + "Reviewed" tags | [ ] |  |
| *(§12)* Notification banner and reminder texts never name PCOS, periods, weight or symptoms | [ ] |  |

## 2. Layered team review

| Layer | Question | Finding | Decision | Owner |
|---|---|---|---|---|
| Product | Does the journey test fit (H1), trust (H2) and a visible loop (H3), with a fair M2 comparison? |  |  | PO/SQ |
| Usability | Can someone finish steps 1–10 without facilitation? Do they find the tabs from the chat? |  |  | UX |
| Content | Are dishes, prices and times credible for German and Indian home cooks? Are paraphrases faithful to E2, E17, E19, E24? |  |  | Data/Business |
| Responsible AI | Simulation labelled? No calorie or weight focus? No predictions? Safety stops reachable and kind? Doctor stays the authority? |  |  | PO/SQ |
| Visual system | Consistent type, spacing, colours; "Changed", "blocked" and red-flag states readable without colour |  |  | UX |
| Interaction | Chips, swap, cycle log branches, check-in, error recovery, facilitator controls, reset |  |  | UX |
| Feature additions (§12) | Do Learn, Track (symptoms, movement, steps), Reminders and the test notification fit the journey without distracting from H1–H3? Is the activity framing gentle for someone with ED risk (RAI-18)? |  |  | PO/SQ + UX |

## 3. Issues for the next iteration

Starter list; confirm and extend after the readiness walkthrough.

| # | Issue | Severity | Fix | Owner |
|---|---|---|---|---|
| I-1 | Eating-screening items are placeholders | High (before real participants) | Clinician picks the instrument (EX-3); update F02 | PO/SQ |
| I-2 | Guideline paraphrases not yet checked against full texts (E2, E24 lifestyle chapter; E17) | High | Read the sections, adjust wording in the build brief and app | Data/Business |
| I-3 | Red-flag thresholds and wording (no period ≥90 days; very heavy bleeding with soaking) are assumptions | High | Clinician confirms (A12, X1). Candidate public wording found (proposed ledger rows E36, E37) | PO/SQ |
| I-4 | Eating-disorder support link is unverified | High | Verify the German BIÖG support page and phone line (proposed E38) before linking | PO/SQ |
| I-5 | Movement reasons cite only the general guideline (E24); no physical-activity source in the ledger | Medium | E35 (WHO 2020) and E51 (2023 guideline, activity) are now in the ledger and used in the articles and Track copy; still update the Plan's movement "Why this?" | Data/Business |
| I-6 | "Sugar cravings → protein breakfast" has no verified source for the specific link; shown as "No source found" | Medium | Keep the honest label, or find a guideline passage and add it to the ledger | Data/Business |
| I-7 | Anna's budget is not defined in the pivot brief; €80/week family budget is a placeholder | Low | PO confirms the number; update persona card | PO/SQ |
| I-8 | Medication/supplement entry in the safety gate shows a notice, while the pivot brief §8 lists medication and supplements as a safety stop | Medium | Team decides notice vs. stop; align brief §8 and §9 | PO/SQ |
| I-9 | [TEAM: issues found in the readiness walkthrough] |  |  |  |
| I-10 | Article paraphrases (4 articles) not yet checked against full texts; E51 notes a separate 250 min/week figure in some summaries | High | Check E35 and E51 wording against the sources; do not quote 250 min until context is checked | Data/Business |
| I-11 | Articles are "reviewed by Safety lead", not by a clinician; D25 needs a clinical reviewer in the pilot | Medium | Keep the label honest; add clinician review to EX-3 | PO/SQ |
| I-12 | Tabs grow from 4 to 5 plus a bell; the new features may pull attention from the core task (H1–H3) | Medium | Keep steps 11–13 as optional probes after the main task; watch first taps | UX |
| I-13 | Step "permission denied" is simulated only; real iOS does not tell the app about a read denial (E52) | Low | Copy says "No step data yet", never an error; real flow is Next (D27) | UX |
| I-14 | Activity tracking could encourage compulsive exercise in women with ED risk (E3, RAI-18) | High | No targets or praise for more minutes; ED-screen stop stays before Track; include in clinician review (EX-3) | PO/SQ |
| I-15 | Notification banner is simulated in the page, not a real lock-screen push | Low | Disclose in the session; real push is Next | UX |

## 4. Research handoff

- **Prototype link:** [app/index.html](app/index.html) (local file) · Private share link: [private artifact link](https://claude.ai/artifact/L2cKTZc2frbHGYzwTFaLfS).
- **Device and starting state:** Laptop browser with the phone frame (iOS by default; switch to Android if the participant uses one). Facilitator presses **Reset**, chooses the persona (Lena first), checks comparison mode is **OFF**, then hides the controls with **Shift+F**. Second run: comparison mode **ON** (M2). Alternate the order between participants.
- **Session order:** EX-1 problem interview first ([interview guide](../04-research/interview-guide.md)), then this prototype task.
- **Task scenario (neutral, read aloud):**
  > "Imagine you were diagnosed with PCOS a few months ago. Your doctor said changing how you eat and move can help. A friend sent you this app. Please set it up using the profile card I give you, and then use it however you'd naturally use it. Later I'll ask you to imagine a couple of days have passed."
  > (Hand over the persona card. Do not mention the chat chips, Why this?, swapping, the cycle tab or sources.)
  > Prompt A: "Imagine your period started this morning and you have cramps. Please tell the app."
  > Prompt B: "It's the end of the week. You felt tired, had cravings most afternoons, and followed about half the meals because you had no time to cook. Please tell the app."
  > Optional Prompt C (if time allows, §12): "Yesterday you went for a 30-minute walk and it felt hard. Please tell the app." Then: "Take a look around anything else in the app you'd naturally check." (Do not mention Learn or Reminders by name.) Facilitator may press **Send test notification** and ask: "What do you make of this?"
- **Disclose before starting:** it's a prototype; all AI answers are pre-written; nothing is saved; it's not medical advice; please don't enter your own health or cycle data; we're testing the app, not you.
- **Observe and capture (R-records in Module 04):**
  - first tap after loading: chat chip, typing, or Plan tab (A11)
  - opens Why this? unprompted (Y/N, which item); clicks a source (Y/N)
  - restates a reason in her own words
  - reaction to "No source found" and to "I don't have a reliable source for that"
  - reaction to the honest "no best PCOS diet" answer, if she asks
  - after Prompt A and B: can say what changed and why
  - reaction to the blocked option and to any safety screen
  - comparison: which version she would follow this week, and why
  - any expectation of fertile-day or period predictions
  - spontaneous mentions of calories, weight, guilt, food rules, family cooking, cost, her doctor, her current period app
  - *(§12)* opens an article (Y/N); restates one point from it (A14)
  - *(§12)* which reminders she switches on, if any; reaction to the banner; any worry about others seeing it (A15)
  - *(§12)* logs movement without help (Y/N); any mention of targets, "not enough" or guilt (A16, RAI-18)
- **The test must NOT try to answer:** "Would you pay for this?" · "Would you log every day / every week?" (stated future behaviour) · whether the advice or red-flag wording is medically correct (clinician's job) · how many women feel this way.
- **Known limitations:** simulated content for 2 fictional personas only; English UI; no persistence; screening items and red-flag wording await clinician review (I-1, I-3).

## 5. Research-readiness walkthrough

Run by someone who did not build the prototype (e.g. the Data/Business lead if UX built it), starting from the research entry point, without explanation.

| Check | Result |
|---|---|
| Reset loads the correct starting state (Welcome, Lena, comparison off) | [ ] |
| Task can be attempted without hidden setup | [ ] |
| Where did the tester ask the facilitator for help? | |
| All 6 chips and one free-text message give the expected answer | [ ] |
| Cramps log → gentle walk; cravings → breakfast change; check-in → adapted plan with "Nothing was made stricter" | [ ] |
| Each of the 5 safety stops is reachable and its "Back" works | [ ] |
| "Fail next generation" → both recovery paths return to a usable plan | [ ] |
| Comparison mode hides Chat, Why this? and adaptation | [ ] |
| Simulated behaviour credible **and** disclosed | [ ] |
| Keyboard-only run of the main path; visible focus; 390 px and 1280 px | [ ] |
| Prototype doesn't store or expose information it shouldn't (no real data entered, nothing saved after reload) | [ ] |
| Pitch demo script (5 steps, pivot brief §9) runs without a reload | [ ] |
| Tabs read Coach · Plan · Track · Learn · Check-in; the bell opens Reminders | [ ] |
| Learn: 4 articles open, sources link, one shows "Updated 14 Dec 2026: what's new"; this week's article card shows in the Coach | [ ] |
| Track: symptom, movement and step logs save; "felt hard" → gentler next day; "Connect phone steps" → permission-denied state; coach still works | [ ] |
| Reminders: all off after Reset; a 3rd same-day reminder shows the limit hint; no medication reminder is suggested | [ ] |
| "Send test notification" shows a neutral banner; tapping it opens the right tab | [ ] |
| Search of the user-facing text finds no streak, badge, step goal, target line or "calories burned" (the phrase "information, not a target" is allowed) | [ ] |

**Fix blockers before real participants.**

## 6. Significant AI-generated changes (log for the team)

| Change the build tool made | Accept / edit / reject | Reason |
|---|---|---|
| [e.g. added a cycle-phase calendar] | Reject | D12; E19, E23 |
| [e.g. added a progress ring] | Reject | D5; E3 |
| [TEAM: from the iteration log] |  |  |

*Copy the important ones into [../ai-collaboration-log.md](../ai-collaboration-log.md).*

## Quality Gate

- [x] One primary learning question (contract, tied to H1–H3 and EX-2)
- [ ] One complete journey works end to end (after build)
- [x] Realistic content prepared (sample content in the build brief)
- [x] Missing capabilities labelled, not disguised
- [ ] Ready to observe: readiness walkthrough passed
