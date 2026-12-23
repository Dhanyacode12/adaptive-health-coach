# [Name TBD] – AI Coach for Living Well with PCOS / PMOS

Capstone project · neuefische × SPICED AI Product Management bootcamp · team of 3 · 14 Dec 2026 – 22 Jan 2027

An **AI coach** that builds a personal **meal and movement plan** for women with PCOS / PMOS and keeps adjusting it. The plan follows her body, her PCOS/PMOS goals, her logged cycle and symptoms, and her food culture. Every recommendation comes with a reason and a source.

> **Terminology:** PMOS (polyendocrine metabolic ovarian syndrome) is the updated clinical name for PCOS (polycystic ovary syndrome). We write "PCOS/PMOS". The International PCOS Guideline 2023 is our main source and still uses "PCOS".

> **Disclaimer:** lifestyle support alongside your doctor, not treatment. No diagnosis. No medication, supplement or fertility advice. **Not a contraception tool** (no fertile-day predictions). Not a medical device.

---

## Problem
PCOS/PMOS affects about **1 in 10 women** of reproductive age, and the WHO estimates that up to 70% are not diagnosed. Many live with irregular periods, insulin resistance, sugar cravings, low energy and weight gain. **Lifestyle (food + movement) is the first recommended treatment**, but women get little practical help:
- apps give one-size-fits-all diets;
- social media sells unproven "PCOS diets";
- nothing adapts to their cycle, culture or daily life.

## Solution
A personal plan based on:
- **Body:** height, weight, waist, age, fitness level, injuries
- **Goals:** steadier energy, fewer cravings, weight (optional)
- **Cycle:** period, flow and symptoms from the built-in tracker
- **Preferences:** cuisine (e.g. German, Indian, Turkish), vegetarian/vegan/halal, allergies, budget, time

### How it works
1. **Chat coach** (main screen): for example "I have sugar cravings", "swap my dinner", "is there a best PCOS diet?"
2. **Period and symptom tracker:** the plan adapts to *logged symptoms* (cramps → gentle workout, cravings → more protein), never to predicted cycle phases. Red flags (no period for 3+ months, very heavy bleeding) → "see your doctor".
3. **Weekly loop (agent):** plan meals and workouts → shopping list → check-in → adapt → explain *why*, with a source.

## Capstone data feature: one feature, built twice
The course asks for one deep data feature on real data, built as a baseline and an improved version and compared on the same cases. Ours is the **meal recommender on Food.com ratings**:

| Version | What it is |
|---|---|
| **v1 – baseline** | "Most popular recipes" (count × mean rating), after the deterministic PCOS/PMOS rule filter |
| **v2 – improved** | Content features (ingredients, tags, nutrients) + collaborative signal + the user's preferences, after the same rule filter |
| **Comparison** | Same held-out real ratings: per-user temporal hold-out (newest 20%), users with ≥ 5 ratings, liked = 5 stars, candidates after the rule filter. Metric fixed **before** training: Recall@10 (headline), NDCG@10, catalogue coverage; v2 wins if the 95% bootstrap CI of the Recall@10 gain is above 0. Separate cold-start evaluation. Details: [evaluation protocol](docs/evaluation/evaluation-protocol.md). |

## Architecture at a glance
```
Onboarding / tracker / check-in
        │
        ▼
Safety rule layer (deterministic, outside the LLM)  ── safety stop → "please talk to your doctor"
        │
        ▼
Meal recommender (v1 baseline / v2 improved) ──► Weekly plan assembly + shopping list
        │                                              │
        ▼                                              ▼
RAG over PCOS Guideline 2023, WHO, DGE ──► Chat coach + "Why this?" explanations
        │
        ▼
Weekly agent loop (adapt to check-ins + symptom logs) ──► Streamlit demo
```
Details: [MVP architecture overview](docs/architecture/README.md) *(draft for review, SB-009; replaces the Streamlit sketch above once approved)*.

## Release gate (definition of success)
| Goal | Measure |
|---|---|
| **G1 Safe plans** | **0 unsafe plans across 150 synthetic PCOS/PMOS personas** (pregnancy, fertility questions, medication/supplements, allergies, injuries, very-low-calorie requests, eating-disorder signs). 100% allergy and rule compliance. 100% safety-stop recall. |
| **G2 Better recommendations** | v2 beats the popularity baseline on the same held-out ratings. Results hold across cuisines, age bands and body-size bands. German and Indian recipes (~1% of data) are tested explicitly. |
| **G3 Grounded answers** | Correct source on ≥ 95% of eval questions, 0 made-up facts |
| **G4 Reliable agent** *(proposed, [SB-040](https://github.com/Dhanyacode12/adaptive-health-coach/issues/59))* | On the SB-038 agent cases, each run 3 times: **task success ≥ 85%** (final plan as expected), right tool and values ≥ 90%, **0 calls outside the allowed tools and values**, 100% within the call limit (max 5), 100% correct stop after a blocked or no-option tool. Replies match what really changed in ≥ 95% (LLM judge, checked by hand on 10). |

## Data (public only, no personal health data)
| Source | Use |
|---|---|
| [Food.com Recipes & Interactions](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions) (Kaggle): 231,637 recipes, ~1.1 M interactions | Meal recommender (v1/v2) |
| [PCOS clinical dataset](https://www.kaggle.com/datasets/prasoonkottarathil/polycystic-ovary-syndrome-pcos) (Kaggle): 541 women, **177** with PCOS, Kerala, India | Descriptive analysis and realistic synthetic personas only. **Never used to diagnose or predict.** |
| USDA FoodData Central, Open Food Facts | Verified nutrient values |
| International PCOS Guideline 2023, WHO, DGE | Safety rules and the RAG corpus |

Food.com data check results: [docs/data/data-check-foodcom.md](docs/data/data-check-foodcom.md). Clean recipe and rating tables and their rules: [data card](docs/data/data-card.md) (SB-013). Raw data is **not** committed. See [data/README.md](data/README.md). No public long-term data on PCOS/PMOS + diet + cycles exists, so adaptation is tested with **simulated users**.

## Project management
We work in **weekly sprints** with a rotating product manager.

| | |
|---|---|
| **Project management** (timeline, decision log, risk register, sprint log) | [docs/project-management/](docs/project-management/README.md) · [timeline](docs/project-management/timeline.md) · [decision log](docs/project-management/decision-log.md) |
| **Backlog (stories and tasks)** | Only on the [GitHub board](https://github.com/users/Dhanyacode12/projects/8), one issue per story. Team rules (Definition of Ready / Done, weekly routine): [docs/project-management/working-agreement.md](docs/project-management/working-agreement.md) |
| **Kanban board** | [GitHub Project "PCOS Coach – Capstone Board"](https://github.com/Dhanyacode12/adaptive-health-coach/projects) — set up once by the repo owner, see [docs/project-management/board-setup.md](docs/project-management/board-setup.md) (To do / Doing / Review / Done) |
| **Shared Google Drive** (slides, interview notes, survey exports, working docs) | [Team folder](https://drive.google.com/drive/folders/1ebafbKe_9HuWtUKTByrP9bwbYoC5QmjD?usp=drive_link) |
| **Discovery work** (scoping, research, prototype, roadmap) | [docs/discovery/](docs/discovery/) |
| **Working prototype: pre-MVP v3** (v2 screens on a real backend: AI via Groq API, guideline search with sources, safety rules, MCP plan tools, database; fictional personas) | [app/README.md](app/README.md): run `scripts/dev.sh`, open http://127.0.0.1:8000 · Review mode works there too |
| **Clickable prototype** (web app: chat coach, today's meals, period tracker, scan, activity, shopping, progress) | [Open the prototype](https://claude.ai/artifact/TxFh6vGeknfKNMRgCQH7CG#play-Main) · offline copies: [pre-MVP v2 (latest)](prototype/pcos-coach-prototype-v2.html) · [pre-MVP v1](prototype/pcos-coach-prototype.html) (download and open in any browser) · **Review mode** in the offline copy: press Review (or Shift+R) and click anything to comment. Feedback per version: [prototype/feedback/](prototype/feedback/) |
| **Architecture (draft, SB-009)** | [Overview](docs/architecture/README.md) · 7 segment pages · [appendix](docs/architecture/appendix-details.md) · [suggested follow-up issues](docs/architecture/follow-up-issues.md) · [mock database](docs/architecture/mock-db/) |
| **One-pager** (for our coach; name "Ovelia" is a proposal) | [text](docs/product/one-pager-Ovelia_PMOS_coach.md) · [page](docs/product/one-pager-Ovelia_PMOS_coach.html) · [PDF](docs/product/one-pager-Ovelia_PMOS_coach.pdf) |

Key dates: midterm + baseline **Fri 8 Jan 2027** · project complete **Wed 20 Jan 2027** · graduation presentation **Fri 22 Jan 2027**.

**MVP** = the product we present on 22 Jan. Everything before it (clickable prototype, midterm build, test versions) is a **prototype / pre-MVP version** ([working agreement](docs/project-management/working-agreement.md#product-versions)).

## Getting started
*Run instructions come in Sprint 4. Planned:*
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # add your API keys here, never in code
streamlit run app/app.py
```

## Folder structure
```
data/raw/          downloaded datasets (local only, git-ignored)
data/processed/    cleaned data (local only, git-ignored)
notebooks/         EDA and data checks
src/data/          loading and cleaning
src/recommender/   meal recommender: baseline (v1) + improved (v2)
src/safety/        deterministic safety rules
src/rag/           guideline retrieval
src/agent/         chat turn, router, grounded answers, agent loop over MCP
src/evaluation/    personas, safety tests, fairness slices
app/               pre-MVP v3: FastAPI backend (api/), MCP plan tools (mcp/), web app (web/)
scripts/           helper scripts (e.g. setup_board.sh for the GitHub board)
tests/             automated tests
docs/
  project-management/  timeline, decision log, risk register, sprint log, working agreement, board setup
  architecture/        MVP architecture (SB-009)
  data/                data check (Food.com), guideline corpus
  evaluation/          evaluation protocol, persona ranges
  discovery/           discovery week deliverables (frozen)
  product/             one-pager (text, page, PDF) and app screenshots
```

## Responsible AI
- Lifestyle support **alongside the doctor**. Safety stops for pregnancy, fertility questions, medication and supplements (e.g. metformin, inositol), eating-disorder signs, under 18, and red-flag cycle signs.
- Rules sit outside the LLM and override any AI output. No calorie numbers are shown and no "bad food" shaming.
- Health and cycle data are GDPR special category: minimal, consent-based, deletable. The capstone uses fictional and synthetic personas only.
- EU AI Act and medical-device rules (MDR) are considered from day 1.

## Team
All three of us are AI Product Managers. The PM role rotates every weekly sprint.

| Name | Additional responsibility |
|---|---|
| **Dhanya** | Product Owner + Safety & Quality Lead |
| **Irem** | AI Product Manager |
| **Tim** | AI Product Manager |
