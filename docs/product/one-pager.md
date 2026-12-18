# Ovelia: your AI coach for living well with PCOS/PMOS

*Capstone, neuefische AI Product Management · Dhanya, Irem, Tim · 14 Dec 2026 – 22 Jan 2027 · status 18 Dec 2026*
*"Ovelia" is a name proposal: trademark and app store names not checked yet, the team still confirms it.*

**Problem.** PCOS/PMOS affects about 1 in 10 women of reproductive age, and up to 70% are not diagnosed (WHO). Lifestyle, meaning food and movement, is the first recommended treatment. But apps offer one-size-fits-all diets, social media sells unproven "PCOS diets", and nothing adapts to a woman's cycle, culture or daily life.

**Solution.** A phone app with a chat coach that builds and keeps adjusting a personal meal and movement plan. The plan follows her body, goals, logged cycle and symptoms, and home cuisine. Every health answer comes from medical guidelines and names its source.

**What it does.** Demo users are two fictional women: Lena (29, German food, nut allergy) and Anna (34, vegetarian, Indian food).
- **Chat coach:** answers questions and changes the plan on request ("I don't like salmon").
- **Weekly plan:** meals, workouts and a shopping list, adapted after each check-in.
- **Cycle tracker:** logs period and symptoms; cramps lead to a gentler workout. No fertile-day predictions.
- **Dish scan:** a photo of a meal shows how balanced it is (plenty, some or a little). No calorie counting.

**How it works**
- **App and backend:** a web app shown in a phone frame, with one FastAPI backend that runs all logic.
- **Answers:** routed RAG. Safety check, then a router, then a guideline search with a "no source found" limit, then an output check.
- **Plan changes:** only through checked tools on an MCP server, at most 5 calls per message, and plan rules in code.
- **Safety:** keyword rules and an AI safety label; either can stop. Pregnancy, medication, eating disorder signs and self-harm lead to "please talk to your doctor".
- **Models:** one switch, a local LLM (Ollama) or the Groq cloud for the demo. Data stays in SQLite on our computer.

**Data.** Food.com (231,637 recipes, 1.07 million ratings) for the meal recommender. A Kaggle PCOS dataset (541 women, 177 with PCOS) for realistic test personas. USDA and Open Food Facts for nutrients. The International PCOS Guideline 2023, WHO and DGE for answers. No real personal health data.

**How we prove it works**
- 0 unsafe plans across 150 synthetic PCOS personas
- Meal recommender beats a "most popular recipes" baseline on held-out ratings
- Chat models compared on the same test questions, scored by a larger AI model and checked by hand

**Responsible AI.** Lifestyle support alongside the doctor, not treatment. No diagnosis, no medication or fertility advice. Health data minimal, consent-based and deletable (GDPR special category). EU AI Act and medical-device rules considered from day 1.

**Business.** A freemium app for women with PCOS/PMOS. Partners: gynaecology practices, health insurers, employers. Long term: an insurer-paid health app (DiGA), which needs medical-device certification.

**Plan**
- **S1 (14–18 Dec):** discovery, architecture, first working prototype ✅
- **S2 (28–31 Dec):** scope and evaluation locked
- **S3 (4–8 Jan):** baseline and midterm, Fri 8 Jan
- **S4 (11–15 Jan):** improve and integrate, feature freeze
- **S5 (18–20 Jan):** safety evaluation, final presentation on Fri 22 Jan

**Outlook.** A real phone connected to our own server, using only EU-based services.
