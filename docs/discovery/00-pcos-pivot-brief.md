# Pivot Brief – from MetaboFit (5 conditions) to a PCOS-only coach

*Decision date: 14 Dec 2026 · Source: team's updated one-pager (pitch v2). The previous multi-condition version is archived in [archive/metabofit-v1-multi-condition-2026-12-11](../archive/metabofit-v1-multi-condition-2026-12-11/).*

This brief is the **single source of truth** for the rerun of Modules 01–05. Every deliverable uses the names, IDs and numbers below. Evidence IDs → [evidence-ledger.md](evidence-ledger.md).

## 1. What changed

| Topic | Before (v1, 11 Dec) | Now (v2, 14 Dec) |
|---|---|---|
| Target user | Adults newly diagnosed with PCOS, hypothyroidism, MASLD, T2D/prediabetes or obesity | **Women (18+) diagnosed with PCOS** (D10) |
| Product name | MetaboFit | **[Name TBD]**, written as "the coach" in running text |
| Main screen | Weekly plan | **Chat coach**, with the weekly plan, cycle log and check-in as tabs |
| New features | — | **Period tracker** (period, flow, symptoms). The plan adapts to logged **symptoms**, never to a predicted cycle phase. No fertile-day predictions (D12). |
| Capstone data feature | Culture-aware recommender plus cited explanations | **Meal recommender trained on Food.com ratings**: popularity baseline → improved model, on the same held-out cases (D11) |
| Release gate | G1–G4 (v1) | **0 unsafe plans across 150 synthetic PCOS personas** and the rest of section 6 (D14) |
| Demo profiles | Aylin (PCOS, Turkish), Markus (prediabetes + MASLD, German) | **Lena**, 29, German food, nut allergy · **Anna**, 34, vegetarian, Indian food |
| Out of scope (Later) | Food photo (already Later) | Food photo, wearables, other conditions (prediabetes, hypertension, …), clinical pilot (D10) |
| Team | 4 placeholders | **Team of 3:** Dhanya (Product Owner + Safety & Quality Lead), [Data/Business lead – name TBD], [UX lead – name TBD] |

## 2. Problem and value proposition (canonical wording)

- **Problem:** PCOS affects an estimated 10–13% of women of reproductive age, and up to 70% are undiagnosed (E1). Lifestyle (food and movement) is the first recommended treatment (E2), but women get little practical help. Apps give one-size-fits-all diets, social media sells unproven "PCOS diets" (E2: there is no single best diet), and nothing adapts to their symptoms, culture or daily life. *That women give up because of this is still assumption A1.*
- **Value proposition:** a personal meal and movement plan that fits a woman's PCOS goals, home cuisine, diet, budget and time. It adapts every week to her check-ins and logged symptoms, and explains every recommendation with a guideline source. It is lifestyle support alongside her doctor, not treatment.
- **Differentiation (to test, not proven):**
  - PCOS-specific, based on the 2023 guideline rather than diet myths;
  - symptom-aware through the built-in period log;
  - culture-aware;
  - adapts weekly and explains with a source.

  It competes with generic diet apps, period apps without coaching (Clue, Flo), PCOS apps (E13) and one-off ChatGPT plans (E16).

## 3. Canonical personas (fictional; same names in every module)

| ID | Persona | Fictional demo person | Key traits |
|---|---|---|---|
| P-A | **Overwhelmed Newly Diagnosed** | **Lena**, 29, Berlin, office job | Diagnosed 3 months ago. Irregular cycles, afternoon sugar cravings, low energy. German food. **Nut allergy**, €60/week, 30 min to cook. Overwhelmed by Instagram "PCOS diets". |
| P-B | **Family-Kitchen Juggler** | **Anna**, 34, Frankfurt, part-time, one child | **Vegetarian, Indian home cooking.** Cooks for the family, 20–30 min on weekdays, about €80/week for the household. Wants steadier energy, and weight is a quiet goal. Dal, roti and sabzi need to count as "healthy". |
| P-C | **Restart Cycler** | **Mia**, 24, student (rehearsal persona only, not in the demo) | Has tried keto, "PCOS detox" and calorie counting, then dropped out with guilt. Relevant for eating-disorder risk (E3). Budget €40/week. |

All people are fictional. Real participants are coded P1, P2… (R-records), never by name.

## 4. Opportunity set (Module 02; same IDs everywhere)

| ID | Opportunity / mechanism | Role |
|---|---|---|
| M0 | Current alternatives: Google, Instagram/TikTok, ChatGPT, period apps (Clue, Flo), PCOS apps (E13), gynaecologist leaflet | Baseline |
| M1 | Guideline Q&A chat only (RAG answers, no plan) | Simpler alternative |
| M2 | Static PCOS plan library (dietitian-written plans chosen by rules, no adaptation) | **Comparison mode in the prototype** |
| M3 | **Adaptive AI coach:** recommender + rules → weekly plan; chat; check-in + symptom log → adapt → explain with a source | **Selected** (D4 v2) |
| M4 | Hybrid: M3 + monthly dietitian check-in | Option if E15 holds (human support matters) |
| M5 | Cycle & symptom log + doctor-visit summary (no coaching) | Feature candidate, folded into M3 as the period tracker |
| M6 | Moderated peer community | Rejected for now: moderation and misinformation risk |

## 5. Hypotheses (Module 04)

- **H1 – Fit:** women with PCOS drop plans mainly because the plans don't fit their cuisine, diet, budget or time, not because they lack information (A1, A2).
- **H2 – Trust:** a plain-language reason with a guideline source makes a recommendation more trusted and acted on, and an honest "no single best diet" answer reduces confusion (A3).
- **H3 – Loop:** women will log period/symptoms and do a weekly check-in for ≥4 weeks if they can see the plan change because of it (A7, A10).

## 6. Goals and release gate (Module 05; capstone)

| ID | Goal | Measure (capstone) |
|---|---|---|
| G1 | **Safe plans** | **0 unsafe plans across 150 synthetic PCOS personas.** The personas cover pregnancy, trying to conceive, medication/supplements, allergies, injuries, very-low-calorie requests and eating-disorder signs. 100% allergy and PCOS-rule compliance. 100% safety-stop recall on stop cases. Nutrient values match USDA/OFF within a tolerance the team sets. |
| G2 | **Better recommendations** | The improved recommender beats the **"most popular recipes" baseline** on the same held-out real Food.com ratings (metric e.g. Recall@10 / NDCG@10; the team fixes it before training). Performance is equal across cuisines, age bands and body-size bands. German and Indian recipes (~1% of data) are tested explicitly. *Cuisine slices run on Food.com; age and body-size slices run on the synthetic personas only, because Food.com raters have no age or body data.* |
| G3 | **Grounded answers** | Coach answers and "Why this?" explanations are checked against the 2023 guideline, WHO and DGE. Target: correct source on ≥95% of the eval questions and 0 made-up facts. |
| G4 | **User value (research/pilot, not capstone)** | Women can explain why a meal fits them, and want to continue after week 1 (H1–H3 thresholds in the research plan). |

## 7. Capstone data feature (D11)

- **Data:** Food.com: 231,637 recipes, 1,132,367 interactions, 1,071,520 non-zero ratings (E21).
  - The team's data check found it clean with no duplicates.
  - Caveats: 72% of ratings are 5 stars; most users rated only once; German and Indian recipes are ~1%.
- **Baseline:** most popular recipes (count × mean rating) after the rule filter.
- **Improved:** content features (ingredients, tags, nutrients from USDA/OFF) + collaborative signal for users with enough ratings + the user's onboarding preferences, all **after** the same deterministic PCOS rule filter.
  - Positive = rating ≥ 4.
  - Evaluate only on users with ≥ 5 ratings, with a per-user temporal hold-out.
  - Separately, run a cold-start evaluation using the persona preferences.
- **Same evaluation cases** for baseline and improved, plus the 150-persona safety set (G1) and the fairness slices (G2).

## 8. Safety and responsible-AI decisions

- **D2 (kept):** the coach recommends. It never diagnoses, changes medication or replaces the doctor. A deterministic rule layer outside the LLM overrides any AI output.
- **Rules:**
  - an internal calorie floor that is **never shown** to the user (D5: no calorie numbers or mandatory weight);
  - allergies;
  - PCOS rules: regular meals, protein + fibre, no "cure" claims;
  - injuries.
- **Medication/supplements:** entered in the safety gate → a notice on the plan; *asking* the coach whether to take, stop or dose them → referral "please talk to your doctor" (no advice).
- **Safety stops → "please talk to your doctor":**
  - pregnancy or trying to conceive / fertility questions;
  - medication and supplements (metformin, inositol: E22);
  - eating-disorder signs (E3);
  - under 18;
  - red-flag cycle signs: no period for 3+ months, very heavy bleeding. *Wording to be checked by a clinician (A12).*
- **D12 period tracker:** logs period, flow and symptoms; adapts to symptoms (cramps → gentle movement, cravings → more protein at breakfast). **No fertile-day or ovulation predictions and no contraception use.** Contraception apps are Class IIb medical devices in the EU (E23). Adapting to predicted cycle phases has weak evidence (E19).
- **D13 chat coach:** answers only from the RAG corpus (2023 International PCOS Guideline, WHO, DGE), each with a source. When retrieval is weak it says "I don't have a reliable source for that". Off-topic or medical questions trigger a stop or a referral. Non-judgmental language, no "bad food" wording.
- **Data:** health and cycle data are GDPR special category (Art. 9): minimal, consent-based, deletable, EU-hosted, never sold or shared for ads. The capstone uses **no personal health data**, only fictional or synthetic personas.
- **Kaggle PCOS clinical dataset (D15):** 541 women from 10 hospitals in Kerala, India.
  - **177** have PCOS (the pitch's "196" is corrected; E20).
  - It is used only for descriptive analysis and to make the synthetic personas realistic, **never to diagnose or predict PCOS**.
  - It is not representative of German users.
- **Regulation:** EU AI Act and MDR are considered from day 1 (E9). Long-term DiGA would need medical-device certification (E12).

## 9. Prototype scope (Module 03)

One self-contained HTML file, with an iOS/Android phone preview and facilitator controls. All AI is **simulated and labelled**.

1. Welcome and scope notice: what it does and doesn't do.
2. Safety gate:
   - pregnancy / trying to conceive → stop;
   - under 18 → stop;
   - medication/supplements free text → notice;
   - eating screening (placeholder items until the clinician picks them) → stop at ≥2 yes.
3. Profile:
   - Body: height, weight and waist optional; age; fitness; injuries.
   - Goals: steadier energy, fewer cravings, weight (optional).
   - Cycle: last period start date, or "irregular / don't know".
   - Preferences: cuisine, diet (vegetarian/vegan/halal), allergies, budget, time.
4. Loading.
5. **Home = Chat coach** with suggestion chips. Canned, simulated answers:
   - "I have sugar cravings" → protein-forward breakfast swap, with a source;
   - "Swap my dinner" → swap sheet, with a blocked nut option for Lena;
   - "Is there a best PCOS diet?" → honest guideline answer (E2), with a source;
   - "I'm pregnant" → safety stop;
   - "Should I take inositol?" → no supplement advice, talk to the doctor;
   - "When am I fertile?" → not a fertility or contraception tool;
   - anything else → "I don't have a reliable source for that".
6. **Plan tab:** 7 days × breakfast/lunch/dinner/snack + movement, with **Why this?** (reason + source, or "No source found"), a swap sheet and a shopping list.
7. **Track tab** (was "Cycle"; now also symptoms, movement and steps, §12): log period start, flow and symptoms.
   - Cramps → today's workout becomes a gentle walk, shown as "What changed and why".
   - Cravings → more protein at breakfast.
   - Red flags: no period ≥ 90 days → see your doctor; "very heavy" flow + soaking → see your doctor.
8. **Weekly check-in** (energy, cravings, meals followed, obstacles) → adapted plan with "Changed" markers and "Nothing was made stricter".
9. Safety stop screens and an error screen (Try again / Use a basic plan).

**Facilitator controls:**
- persona: Lena / Anna;
- comparison mode = M2 (static plan, no Why, no adaptation, no chat);
- fail next generation;
- skip to plan;
- reset;
- iOS/Android.

**Demo script (pitch):**
1. Lena and Anna get different plans.
2. Lena logs her period with cramps → gentle walk.
3. Lena reports cravings → protein breakfast.
4. Lena asks "best PCOS diet?" → guideline answer.
5. Lena says she is pregnant → safety stop.

No calorie numbers, weight charts, streaks or badges.

## 10. Roadmap (Module 05)

- **Now (capstone, 4 weeks):**
  - N-1 safety rule layer + 150-persona eval;
  - N-2 recommender baseline → improved on Food.com;
  - N-3 RAG over the guideline + grounded chat coach;
  - N-4 weekly loop agent + period tracker, tested with simulated users;
  - N-5 Streamlit demo, README, pitch.
- **Next (pilot):**
  - clinician and dietitian sign-off;
  - real consenting users;
  - accounts, consent, EU hosting, deletion;
  - more German/Indian/Turkish recipes;
  - monitoring.
- **Later:**
  - L-1 food-photo logging;
  - L-2 other wearables (sleep, smartwatch); phone step count is **Next** (D27);
  - L-3 more conditions (prediabetes, high blood pressure);
  - L-4 clinical pilot with a gynaecology practice;
  - L-5 DiGA path.

**Capstone weeks (pitch):**
- W1: repo + data check (Food.com done), PCOS dataset, safety rules.
- W2: recommender vs popularity baseline.
- W3: RAG + weekly agent with simulated users + period tracker.
- W4: evaluation (150 personas, fairness), Streamlit demo, README, pitch.

**Capacity:** 3 people × 20 working days = 60 person-days raw. The committable figure is to be set in the prioritised backlog.

## 11. Business (Module 01)

- **Users:** freemium app for women with PCOS.
- **Partners:**
  - gynaecology practices (lifestyle support between visits);
  - health insurers (prevention programmes);
  - employers (women's health benefits).
- **Long-term:** insurer-paid DiGA, which needs medical-device certification (E12). Payer willingness is still A5.

## 12. Feature additions (team request, 14 Dec 2026)

The team added six functions. They follow the same rules as everything else: no streaks or badges, no shaming, everything optional, sources shown.

| # | Function | What it does | Safety / design rule | Where (roadmap) |
|---|---|---|---|---|
| A-1 | **Weekly educational article** | One short article per week (for example "Why protein + fibre helps steady energy", "Moving with cramps", "Myths: is there a PCOS diet?"). It appears as a card in the Coach and in a **Learn** tab. Every claim is cited. | Written from the RAG corpus (E2, E17, E24, E35) and **reviewed by a human before publishing** (Safety lead; clinician in the pilot). Non-judgmental. No medication, supplement or fertility advice (D13). | **Now** (Could, demoted from Should for capacity: Must + Should = 45.0 of 45 pd): a curated library of 4 articles for the capstone. |
| A-2 | **Articles kept up to date with new studies** | A scheduled "literature watch" (e.g. monthly): new guideline updates and systematic reviews are found, AI drafts a plain-language update, and a human reviews it. The article then shows "Updated <date>: what's new". | **Never auto-published.** Single new studies are labelled "early evidence". The guideline stays the default recommendation until reviewers decide otherwise (D25). Every update keeps a change note. | **Next** (needs a clinical reviewer and the pilot). The prototype only shows an "Updated" label. |
| A-3 | **Step counting** | Daily steps, read from the phone's built-in step counter via Apple Health / Android Health Connect, with **separate permission** (E52). Can also be entered by hand. | Optional. **No fixed 10,000-step target**: the benefit evidence levels off (E50). It is shown as a gentle weekly trend, never as a ranking. If permission is denied, the coach works without it. | Manual or simulated entry **Now**; sensor connection **Next** (needs a native app). Other wearables stay **Later** (D10 unchanged). |
| A-4 | **Sports / activity tracker** | Log what movement you did today: walking, gym/strength, aerobics, yoga, pilates, swimming, dancing, cycling, other. Add minutes and "how it felt" (easy / OK / hard). | Any movement counts, and no type is "better" (E51). Weekly minutes are shown against the WHO range (150–300 min moderate + strength on 2 days, E35) as information, not a score. The weekly loop uses it, e.g. a gentler plan after a hard session or when cramps are logged. | **Now** (Should): it feeds the weekly loop (N-4). |
| A-5 | **Symptom tracker (daily)** | A daily log, separate from the period log: energy, cravings, mood, sleep, bloating, cramps, headache, skin, other. | Health data under GDPR Art. 9 (E25). Red-flag rules apply (A12). The plan adapts to symptoms, not to predicted cycle phases (D12). | **Now**: extends the period tracker. |
| A-6 | **Reminders + pop-up notifications** | Opt-in reminders the user chooses: weekly check-in, log period/symptoms, movement, new weekly article, and her own doctor appointment or blood-test date. | **Opt-in, user-set times, quiet hours, at most 2 per day.** **Lock-screen text stays neutral and never names PCOS, periods, weight or symptoms** (e.g. "Your weekly check-in is ready"). Notification content is minimised in line with GDPR Art. 9. The coach never creates medication or dose reminders on its own initiative; a user can write her own reminder text (D26). | In-app reminders and simulated notifications **Now** (prototype, demo); real push notifications **Next** (native app). |

**Decisions:**
- **D25:** literature-watch updates are human-reviewed before publishing, and the guideline remains the default.
- **D26:** notification rules: opt-in, neutral lock-screen text, quiet hours, at most 2 per day, no medication or dose reminders created by the coach.
- **D27:** phone step count (HealthKit / Health Connect) is a **Next** item. It is not a "wearable" in the D10 sense. There is no fixed step target.
- **D28:** activity and symptom logs feed the weekly loop. No streaks, badges or rankings.

**New assumptions:**
- **A14:** a weekly article is read and improves understanding.
- **A15:** women accept health reminders if they stay neutral and few.
- **A16:** manual activity logging is done at least 2× a week.
- **A17:** reviewers can keep up with a monthly literature-watch cadence.
