# Adaptive Health Coach (working title)

Capstone project, neuefische AI Project Management bootcamp. Team of 3, 4 weeks.

An AI coach that builds and adapts personal meal and exercise plans for women with
**PCOS** (polycystic ovary syndrome), based on body data, PCOS symptoms (energy, cravings,
weight) and preferences (cuisine, diet, allergies, budget, time).

> Lifestyle support alongside your doctor. Not a medical device, no diagnosis, no medication advice.

## How it works
1. **Meal recommender (own ML model)**: trained on Food.com ratings, compared with a "most popular recipes" baseline.
2. **Safety layer (rules)**: calorie minimum, allergies, PCOS rules (regular meals, protein and fibre, no "cure" claims), injuries, safety stops (pregnancy, fertility questions, medication and supplements, eating-disorder signs).
3. **RAG on guidelines**: International PCOS Guideline 2023, WHO, DGE, so every recommendation is explained with a source.
4. **Weekly agent loop**: plan → shopping list → check-in → adapt → explain. Tested with simulated users.

## Release gate
- 0 unsafe plans across 150 PCOS test personas
- PCOS rules always respected
- Recommender beats the popular-recipes baseline on held-out ratings
- Similar quality across cuisines, ages and body sizes

## Data (public only)
Food.com Recipes & Interactions (Kaggle), Indian recipe datasets (Kaggle), USDA FoodData Central,
Open Food Facts, free-exercise-db, Compendium of Physical Activities, NHANES.
**No real personal health data.** Test users are synthetic.

Data check results: [docs/data_check_foodcom.md](docs/data_check_foodcom.md). Raw data is not stored in this repo
(see `data/README.md`).

## Folder structure
```
data/raw/          downloaded datasets (local only, git-ignored)
data/processed/    cleaned data (local only, git-ignored)
notebooks/         exploration and data checks
src/data/          loading and cleaning
src/recommender/   meal recommender + baseline
src/safety/        safety rules
src/rag/           guideline retrieval
src/agent/         weekly adaptive loop
src/evaluation/    personas, safety tests, fairness
app/               Streamlit demo
tests/             automated tests
docs/              decisions, safety rules, evaluation reports
```

## Team
- Product Owner + Safety & Quality Lead
- UX
- Data / Business
