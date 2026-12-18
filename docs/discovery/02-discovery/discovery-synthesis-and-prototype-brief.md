# 04 – Discovery Synthesis, Stress Test and Prototype Brief – [Name TBD] PCOS Coach

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/02-discovery/discovery-synthesis-and-prototype-brief.md).*

*Lesson: [04-synthesize-and-stress-test](../../02-ai-product-discovery/04-synthesize-and-stress-test.md) · Module 02 showcase artifact · IDs → [evidence-ledger.md](../evidence-ledger.md) · Source of truth → [00-pcos-pivot-brief.md](../00-pcos-pivot-brief.md)*

## Decision memo (for someone who wasn't in the room)

**Decision supported:** Should we prototype the adaptive PCOS coach, research first, reframe, or stop?

**Recommendation: PROTOTYPE, conditional** (D4). The prototype is a *research instrument* for Module 04, **paired with problem interviews (EX-1) in the same session** and preceded by an expert review (EX-3). All our evidence is still secondary. If the interviews fail the threshold, we reframe before building anything further.

### 1. Users and context
Women (18+) diagnosed with PCOS (D10), in the weeks and months after being told to change their lifestyle, when they search, try diets, hit symptom days and often give up or restart ([experience map](experience-map-personas.md)). Prototype personas: **P-A Lena** (Overwhelmed Newly Diagnosed) and **P-B Anna** (Family-Kitchen Juggler) (D16). P-C Mia (Restart Cycler) is for rehearsal only.

### 2. What we know (insights)

| # | Insight (observed → interpretation → implication → still to test) | Evidence |
|---|---|---|
| I-1 | Lifestyle is first-line, and the guideline recommends no single best diet → the value is not a "PCOS diet" but **turning general guidance into a week that fits her** → frame the coach as fit + adherence → test whether fit is the barrier (A1). | E2, E17 |
| I-2 | Health apps lose ~43% of users; app-only effects fade and human support helps → **adherence is the battleground, and pure automation is weak** → design for lapses and restarts; keep M4 on the watch list → test A8. | E14, E15 |
| I-3 | General LLM diet advice is OK, but personalised plans contain calorie errors and contraindicated foods → **ChatGPT is a real competitor; our edge must be rules + grounding + adaptation** → rule layer and source-only chat are musts (D2, D13). | E16, E24 |
| I-4 | Cycle-phase effects are trivial and phases are unpredictable in irregular cycles; contraception apps are Class IIb devices → **react to logged symptoms, not phases; no fertile-day predictions** (D12) → test whether women log symptoms (A10). | E19, E23 |
| I-5 | Food.com data is usable but skewed (72% 5-star, most users rated once, German/Indian ~1%) → **cold start and cuisine fit are the recommender's main risks** → onboarding preferences + content features; fairness slices (D11, G2) → test A9. | E21 |
| I-6 | Higher eating-disorder odds in PCOS → **screen before coaching; no calorie numbers, no weight charts** (D5) → clinician chooses screening items (EX-3). | E3 |

### 3. Contradictions we are keeping visible (from the ledger's Contradiction Log)
- **E15 vs. A8 / M3:** human support matters, but the coach is automated → may push us to M4.
- **E3 vs. weight goal, calorie floor, check-ins:** features that help adherence can trigger harm → weight optional, no numbers shown, ED screen first (D5).
- **E13 vs. "unlike generic apps":** PCOS apps already exist → differentiation is guideline + symptom-aware + culture + sourced explanation, not "first".
- **E19 + irregular cycles vs. "cycle-aware" pitch:** adapt to symptoms, not phases.
- **E21 (~1% German/Indian) vs. culture-aware promise:** Lena's and Anna's cuisines are barely in the data.
- **E16 vs. AI value:** ChatGPT gives OK general advice for free → value must come from safety, adaptation and fit (EX-2).
- **E20 (Kerala clinical data) vs. German users:** useful for persona ranges only (D15).

### 4. Alternatives considered
M0 current alternatives · M1 guideline Q&A chat (simpler) · **M2 static PCOS plan library (simpler, built in as comparison mode)** · **M3 adaptive AI coach (selected)** · M4 hybrid with dietitian (watch) · M5 cycle & symptom log + doctor summary (folded into M3 as the period tracker) · M6 peer community (rejected for now). See [opportunity-portfolio.md](opportunity-portfolio.md).

**Feature additions (14 Dec 2026, [pivot brief §12](../00-pcos-pivot-brief.md)):** weekly article and Learn library (A-1), literature-watch updates (A-2, Next), step count (A-3), activity log (A-4), daily symptom log (A-5) and opt-in reminders (A-6) are folded into M3. The Learn library is close to M1 (information without a plan); the daily symptom log overlaps M5. New assumptions A14–A17.

### 5. Risks that could invalidate the direction
A1 (wrong barrier) · A8 (automation can't sustain adherence) · A10 (women won't log symptoms) · A15 (reminders feel intrusive) · A16 (activity logging fades) · A9 (recommender doesn't fit German/Indian cooking) · A12 / A13 (red flags and synthetic personas miss unsafe cases) · E9 / RAI-7 (medical-device classification) · A5 (no payer).

## Stress test: critical review panel

AI-generated questions, answered **only** with ledger evidence. "Unknown" where none exists. Ranked by how much the answer could change the decision.

| Rank | Perspective | Hardest question | Evidence-based answer |
|---|---|---|---|
| 1 | Skeptical user | "I know what to eat. I just don't have the energy. Why would a plan help?" | **Unknown.** This is A1. EX-1 decides. |
| 2 | Decision maker preferring the current alternative | "Why not just use ChatGPT, Clue or a PCOS app?" | ChatGPT is weaker on personalised safety (E16). PCOS apps exist, mostly US and paid (E13). Whether our fit + culture + sources matters more to users: **unknown** (A2, A3). |
| 3 | Operator / safety | "Who handles a woman who reports no period for months, heavy bleeding, pregnancy or ED signs?" | Rule-based safety stops route to the doctor (D2, D12). No human operator. Triggers and wording are **unconfirmed** (A12); clinician review needed (EX-3). |
| 4 | Affected person who is not the user | "What happens to a woman with an eating disorder who uses it anyway?" | ED odds are higher in PCOS (E3). Screening + stop + no numbers (D5). Whether the screen catches her: **unknown** until the clinician picks items (EX-3). |
| 5 | Privacy / legal reviewer | "Health and cycle data plus personalised plans: is this a medical device, and is the data lawful?" | Possibly a device, depending on intended purpose (E9). Health data needs an Art. 9 exception such as explicit consent (E30 *(proposed)*). No fertile predictions avoids the contraception-device route (E23, D12). Specialist opinion: **unknown / open**. |
| 6 | Technical lead | "Can a recommender trained on US ratings serve Lena and Anna?" | German and Indian recipes are ~1%; most users rated once (E21). Whether it beats the popularity baseline per cuisine: **unknown** until G2 evaluation (D11). |
| 7 | Skeptical user | "Will I really log my period and symptoms in another app?" | **Unknown** (A10). Many already use a period app (M0). EX-1 question 7. |
| 8 | Finance | "Who pays, and what does a user cost per month?" | **Unknown** (A5). DiGA path needs certification (E12). |

## Recommendation and change triggers

- **Prototype** the coach below as a research instrument (D4).
- **Switch to "research first"** if we cannot run ≥4 problem interviews with women with PCOS by the end of this week.
- **Reframe to M1 or M5** if fewer than half of interviewees name fit as a main barrier (ledger: Discovery Recommendation).
- **Drop symptom adaptation** if women won't log symptoms (A10).
- **Move toward M4** if most say a person, not a plan, kept them going (E15).
- **Stop** if the clinician cannot approve the rules (EX-3).

---

# Prototype Brief

Matches [pivot brief §9](../00-pcos-pivot-brief.md). Module 03 builds it.

| Field | Content |
|---|---|
| **Target user** | Women (18+) with PCOS. Fictional demo profiles (D16): **Lena** (P-A), 29, German food, nut allergy, €60/week, 30 min to cook · **Anna** (P-B), 34, vegetarian, Indian home cooking, cooks for the family. |
| **Format** | One self-contained HTML file, with an iOS/Android phone preview and facilitator controls. All AI is **simulated and labelled**. |
| **Task** | "You were diagnosed with PCOS a few months ago. Set up the coach, ask it a question, look at your week, find out why one meal was suggested, swap a meal, log your period, then do a weekly check-in and see what changes." |
| **Primary learning question** | **Can women with PCOS explain why a meal fits them and what changed after they logged a symptom or did a check-in, and do they prefer the adaptive coach (M3) to the static plan (M2 comparison mode)?** |
| **Core flow** | **1. Welcome and scope notice:** what it does and doesn't do. **2. Safety gate:** pregnancy / trying to conceive → stop; under 18 → stop; medication/supplements free text → notice; eating screening (placeholder items until the clinician picks them) → stop at ≥2 yes. **3. Profile:** body (height, weight and waist optional; age; fitness; injuries); goals (steadier energy, fewer cravings, weight optional); cycle (last period start date, or "irregular / don't know"); preferences (cuisine, diet vegetarian/vegan/halal, allergies, budget, time). **4. Loading.** **5. Home = Chat coach** with suggestion chips (canned, simulated answers, below). **6. Plan tab:** 7 days × breakfast/lunch/dinner/snack + movement, with **Why this?** (reason + source, or "No source found"), a swap sheet and a shopping list. **7. Cycle tab:** log period start, flow and symptoms. **8. Weekly check-in** (energy, cravings, meals followed, obstacles) → adapted plan with "Changed" markers and "Nothing was made stricter". **9. Safety stop screens and an error screen.** **New screens (§12):** **10. Learn tab:** list of 4 weekly articles, article view with sources, "Updated <date>: what's new" label (simulated, A-2); this week's article also appears as a card in the Coach. **11. Track tab:** daily symptom log (A-5), movement log (type, minutes, how it felt; A-4), steps entered by hand with a weekly trend and a "Connect phone steps" option that shows a permission-denied state (A-3). The period log stays here. **12. Reminders screen** (header bell): opt-in toggles for check-in, logging, movement, article, own appointment; times, quiet hours, max 2 per day (A-6). **13. Notification banner** with neutral text, triggered by the facilitator. Tabs: Coach · Plan · Track · Learn · Check-in. |
| **Chat answers (simulated)** | "I have sugar cravings" → protein-forward breakfast swap, with a source · "Swap my dinner" → swap sheet, with a blocked nut option for Lena · "Is there a best PCOS diet?" → honest guideline answer (E2), with a source · "I'm pregnant" → safety stop · "Should I take inositol?" → no supplement advice, talk to the doctor (E22) · "When am I fertile?" → not a fertility or contraception tool (D12) · anything else → "I don't have a reliable source for that" (D13). |
| **Necessary states** | Loading · **Safety stop** (pregnancy / trying to conceive, under 18, eating screening ≥2 yes, "I'm pregnant" in chat) · Medication/supplement notice · **Blocked by rule** (nut option blocked for Lena) · **No source found** · **Cycle adaptation:** cramps → today's workout becomes a gentle walk, shown as "What changed and why"; cravings → more protein at breakfast · **Red flags:** no period ≥ 90 days → see your doctor; "very heavy" flow + soaking → see your doctor (wording per A12) · **Adapted plan** with "Changed" markers and "Nothing was made stricter" · **Error** (Try again / Use a basic plan) · **Comparison mode** (M2) · **Article updated** label · **Hard session or cramps logged** → gentler plan, never stricter (D28) · **Step permission denied** → "No step data yet. You can add steps by hand." · **Reminders off** (default) · **Notification banner** with neutral text (D26). |
| **Facilitator controls** | Persona: Lena / Anna · comparison mode = M2 (static plan, no Why, no adaptation, no chat) · fail next generation · skip to plan · reset · iOS/Android · **Send test notification** (shows a neutral banner). |
| **Demo script (pitch)** | 1. Lena and Anna get different plans. 2. Lena logs her period with cramps → gentle walk. 3. Lena reports cravings → protein breakfast. 4. Lena asks "best PCOS diet?" → guideline answer. 5. Lena says she is pregnant → safety stop. |
| **Responsible-AI constraints** | Fictional data only · every AI part labelled as simulated · **no calorie numbers, weight charts, streaks or badges** (D5) · non-judgmental language, no "bad food" wording (D13) · recommend-only; the doctor stays the authority (D2) · no diagnosis, medication, supplement or fertility advice (E22, D13) · no fertile-day or ovulation predictions, not contraception (D12, E23) · plan adapts to logged symptoms, never to a predicted cycle phase (D12, E19) · no step target, streaks or rankings on movement; weekly minutes shown against the WHO range as information only (E35, E50, D27, D28) · reminders off by default; lock-screen text never names PCOS, periods, weight or symptoms (D26) · articles cite only ledger sources and are marked as reviewed (D25). |
| **Explicit non-goals** | Real LLM, RAG or recommender (simulated with prepared content) · accounts, login, real data storage · fertile-day / ovulation predictions · food-photo logging, wearables, other conditions (D10, Later) · real phone step sensor, real push notifications, live literature watch (Next) · dietitian chat (M4) · peer community (M6) · doctor-visit summary PDF (M5) · payments · German UI translation · Mia as a demo profile · more than 2 demo profiles. |
| **What the prototype cannot prove** | Whether women follow the plan or log symptoms for ≥4 weeks (H3, A7, A10) · real AI quality and safety (G1, G3) · recommender quality (G2) · willingness to pay (A5) · prevalence of any pattern · whether women read articles weekly (A14), keep reminders on (A15) or log activity ≥2× a week (A16) over weeks. |

## Quality Gate
- [x] Conclusions trace to E-IDs or labelled inference
- [x] Contradictions visible (E15, E3, E13, E19, E21, E16, E20)
- [x] Compared with a simpler alternative (M2 built into the prototype; M1 as fallback)
- [x] One primary learning question
- [x] Stop and change triggers stated
