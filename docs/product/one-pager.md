# [Name TBD] – Your AI Coach for Living Well with PCOS
*Capstone pitch · neuefische AI Project Management · team of 3 · 4 weeks*

**Problem**
**PCOS** (polycystic ovary syndrome) affects about **1 in 10 women** of reproductive age, and the WHO estimates that up to 70% are not diagnosed. Many live with irregular periods, insulin resistance, sugar cravings, low energy and weight gain. **Lifestyle (food + movement) is the first recommended treatment**, but women get little practical help: apps give one-size-fits-all diets, social media sells unproven "PCOS diets", and nothing adapts to their cycle, culture or daily life. So they give up.

**Solution**
An **AI coach** that builds and keeps adjusting a personal **meal and movement plan** for women with PCOS, based on:
- **Body:** height, weight, waist, age, fitness level, injuries
- **PCOS goals:** steadier energy, fewer cravings, weight (optional)
- **Cycle:** period, flow and symptoms from the built-in period tracker
- **Preferences:** cuisine (e.g. German, Indian, Turkish), vegetarian/vegan/halal, allergies, budget, time

**How it works**
1. **Chat coach** – a warm chat as the main screen: "I have sugar cravings", "swap my dinner", "is there a best PCOS diet?"
2. **Period tracker** – log period, flow and symptoms → the plan adapts (gentler workout with cramps, more protein with cravings). Warning signs (no period for 3+ months, very heavy bleeding) → "see your doctor". **No fertile-day predictions** – not a contraception tool.
3. **Weekly loop (agent)** – plan meals + workouts → shopping list → check-in (energy, cravings, meals) → **adapt** → explain *why*, with a source.

**Why AI – and where rules are safer**
- **Own meal recommender (ML):** learns which healthy meals you will actually enjoy, trained on real ratings.
- **Agent:** adapts the plan to check-ins and cycle logs.
- **RAG:** answers and explanations come from the **International PCOS Guideline 2023**, WHO and DGE – not from diet myths.
- **Rules guarantee safety:** calorie floor, allergies, PCOS rules (regular meals, protein + fibre, no "cure" claims), injuries, and safety stops for **pregnancy, fertility questions, medication and supplements (e.g. metformin, inositol) and eating-disorder signs** → "please talk to your doctor".

**Data (real and public, no personal health data)**
- **Food.com** – 231,637 recipes and 1.07 million real star ratings → meal recommender *(data check done: clean, no duplicates; caveats: 72% are 5-star ratings, most users rated only once)*
- **PCOS clinical dataset (Kaggle)** – 541 women (196 with PCOS) from 10 hospitals in Kerala, India: cycle length, BMI, waist, lifestyle → analysis and realistic PCOS test personas *(not used to diagnose)*
- **USDA FoodData Central / Open Food Facts** – verified nutrient values
- **International PCOS Guideline 2023, WHO, DGE** – rules and RAG
- **Honest gap:** no public long-term data on PCOS + diet + cycles exists → adaptation is tested with **simulated users**.

**What makes us different**
**PCOS-specific** (2023 guideline, not diet myths) · **cycle-aware** (plan reacts to your period and symptoms) · **culture-aware** (your home cuisine) · **adapts every week** · **explains every recommendation with a source** – unlike generic diet apps, period apps without coaching, or a one-off ChatGPT plan.

**Proof it works (release gate)**
- **0 unsafe plans** across 150 synthetic PCOS personas (pregnancy, fertility questions, medication, allergies, injuries, very low calorie requests)
- PCOS rules and allergies always respected; nutrient values accurate against the database
- Recommender beats a **"most popular recipes" baseline** on held-out real ratings
- Equally good across **cuisines, ages and body sizes** (German and Indian recipes are only ~1% of the data → tested explicitly)
- Coach answers checked against the guideline (correct source, no made-up facts)

**Responsible AI**
Lifestyle support **alongside your doctor – not treatment** · no diagnosis, no medication or fertility advice · health and cycle data minimal, consent-based and deletable (GDPR special category) · non-judgmental language, no "bad food" shaming · EU AI Act and medical-device rules (MDR) considered from day 1

**Business**
**Users:** freemium app for women with PCOS · **Partners:** gynaecology practices (lifestyle support between visits), health insurers (prevention programmes), employers (women's health benefits) · *Long-term:* insurer-paid health app (DiGA) – would need medical-device certification

**Demo**
Two women with PCOS, same goal: **Lena, 29, German food, nut allergy** and **Anna, 34, vegetarian, Indian food** → completely different plans, each explained. Lena logs her period with cramps → her workout becomes a gentle walk. She reports sugar cravings → more protein at breakfast. She asks "Is there a best PCOS diet?" → honest guideline answer. She says she is pregnant → **safety stop**.

**Team**
Dhanya, Irem, Tim: Product Managers + Safety & Quality Lead · [Data/Business]: meal recommender, nutrient data, RAG, business case · [UX]: onboarding, chat, period tracker, check-ins, user interviews

**Plan (4 weeks)**
W1 repo + data check (Food.com done), PCOS dataset, safety rules · W2 recommender vs. popular-recipes baseline · W3 RAG on the PCOS guideline + weekly agent with simulated users + period tracker · W4 evaluation (150 personas, 0 unsafe plans, fairness), Streamlit demo, README, pitch

**Roadmap (not in capstone)**
Food photo logging · wearables (sleep, steps) · more conditions (prediabetes, high blood pressure) · clinical pilot with a gynaecology practice
