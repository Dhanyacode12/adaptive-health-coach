-- Mock database for the PCOS coach MVP (SB-009, DRAFT for review).
-- PostgreSQL. Fictional data only. See docs/architecture.md section 4.5.
-- Not stored by design: dish-scan photos and results, a food diary, the text of safety-stop turns.

-- ============ 1. Who ============
CREATE TABLE persona (
  id          SERIAL PRIMARY KEY,
  name        TEXT NOT NULL,
  age         INT  NOT NULL CHECK (age >= 18),
  city        TEXT,
  kind        TEXT NOT NULL DEFAULT 'demo' CHECK (kind IN ('demo', 'synthetic')),
  created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE profile (
  persona_id       INT PRIMARY KEY REFERENCES persona(id) ON DELETE CASCADE,
  goals            TEXT,                 -- e.g. 'steadier energy, fewer cravings'
  fitness_level    TEXT CHECK (fitness_level IN ('beginner', 'intermediate', 'advanced')),
  injuries         TEXT,
  cuisine          TEXT,                 -- e.g. 'German', 'Indian'
  diet             TEXT CHECK (diet IN ('omnivore', 'vegetarian', 'vegan', 'halal')),
  budget_eur_week  INT,
  max_cook_min     INT,
  weight_tracked   BOOLEAN NOT NULL DEFAULT false,
  height_cm        INT,                  -- optional, only for the hidden calorie floor (SB-011 decides)
  weight_kg        NUMERIC(5,1)          -- optional, never charted
);

CREATE TABLE allergy (
  persona_id  INT REFERENCES persona(id) ON DELETE CASCADE,
  allergen    TEXT NOT NULL,
  PRIMARY KEY (persona_id, allergen)
);

CREATE TABLE preference (
  id          SERIAL PRIMARY KEY,
  persona_id  INT NOT NULL REFERENCES persona(id) ON DELETE CASCADE,
  kind        TEXT NOT NULL CHECK (kind IN ('like', 'dislike')),
  item        TEXT NOT NULL,
  source      TEXT NOT NULL CHECK (source IN ('onboarding', 'swap', 'chat_action')),
  created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- ============ 2. Food (reference data from Food.com, USDA / OFF) ============
CREATE TABLE recipe (
  id             INT PRIMARY KEY,        -- Food.com recipe id
  name           TEXT NOT NULL,
  cuisine        TEXT,
  diet_tags      TEXT[] NOT NULL DEFAULT '{}',
  allergen_tags  TEXT[] NOT NULL DEFAULT '{}',
  time_min       INT
);

CREATE TABLE recipe_ingredient (
  recipe_id    INT REFERENCES recipe(id) ON DELETE CASCADE,
  position     INT NOT NULL,
  ingredient   TEXT NOT NULL,
  qty          NUMERIC,
  unit         TEXT,
  nutrient_ref TEXT,                     -- USDA FDC id or Open Food Facts code; NULL = not mapped
  PRIMARY KEY (recipe_id, position)
);

CREATE TABLE recipe_nutrient (
  recipe_id      INT PRIMARY KEY REFERENCES recipe(id) ON DELETE CASCADE,
  protein_g      NUMERIC(6,1),           -- per serving, internal: never shown on Scan food
  fibre_g        NUMERIC(6,1),
  carbs_g        NUMERIC(6,1),
  fat_g          NUMERIC(6,1),
  kcal_internal  INT,                    -- only for the hidden calorie floor; never shown (D5)
  mapped         BOOLEAN NOT NULL DEFAULT false
);

CREATE TABLE rating (
  recipe_id     INT REFERENCES recipe(id) ON DELETE CASCADE,
  foodcom_user  TEXT NOT NULL,
  stars         INT NOT NULL CHECK (stars BETWEEN 0 AND 5),
  PRIMARY KEY (recipe_id, foodcom_user)
);

CREATE TABLE workout (
  id         SERIAL PRIMARY KEY,
  name       TEXT NOT NULL,
  intensity  TEXT NOT NULL CHECK (intensity IN ('gentle', 'moderate')),
  minutes    INT NOT NULL,
  steps      JSONB NOT NULL DEFAULT '[]'
);

-- ============ 3. Plan ============
CREATE TABLE weekly_plan (
  id                   SERIAL PRIMARY KEY,
  persona_id           INT NOT NULL REFERENCES persona(id) ON DELETE CASCADE,
  week_start           DATE NOT NULL,
  recommender_version  TEXT NOT NULL CHECK (recommender_version IN ('baseline', 'improved')),
  created_at           TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (persona_id, week_start, recommender_version)
);

CREATE TABLE plan_item (
  id           SERIAL PRIMARY KEY,
  plan_id      INT NOT NULL REFERENCES weekly_plan(id) ON DELETE CASCADE,
  day          DATE NOT NULL,
  slot         TEXT NOT NULL CHECK (slot IN ('breakfast', 'snack1', 'lunch', 'snack2', 'dinner', 'workout')),
  recipe_id    INT REFERENCES recipe(id),
  workout_id   INT REFERENCES workout(id),
  time         TIME,
  match_score  NUMERIC(4,3),             -- recommender score, shown as "% match"
  why          TEXT,                     -- "Why this?" text, generated with RAG
  citation     TEXT,                     -- source of the why text, or NULL = "no source found"
  CHECK ((slot = 'workout' AND workout_id IS NOT NULL AND recipe_id IS NULL)
      OR (slot <> 'workout' AND recipe_id IS NOT NULL AND workout_id IS NULL))
);

CREATE TABLE plan_change (
  id            SERIAL PRIMARY KEY,
  plan_id       INT NOT NULL REFERENCES weekly_plan(id) ON DELETE CASCADE,
  plan_item_id  INT REFERENCES plan_item(id) ON DELETE SET NULL,
  what          TEXT NOT NULL,
  why           TEXT NOT NULL,
  trigger       TEXT NOT NULL CHECK (trigger IN ('chat', 'checkin', 'cycle_log', 'activity_log', 'swap_button')),
  citation      TEXT,
  created_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE shopping_item (
  plan_id  INT REFERENCES weekly_plan(id) ON DELETE CASCADE,
  item     TEXT NOT NULL,
  qty      TEXT,
  grp      TEXT,                         -- shop section, e.g. 'Gemüse und Obst'
  checked  BOOLEAN NOT NULL DEFAULT false,
  PRIMARY KEY (plan_id, item)
  -- price: no data source yet (decision needed, docs/architecture.md section 6)
);

-- ============ 4. Logs (special-category data) ============
CREATE TABLE cycle_log (
  id            SERIAL PRIMARY KEY,
  persona_id    INT NOT NULL REFERENCES persona(id) ON DELETE CASCADE,
  day           DATE NOT NULL,
  period_start  BOOLEAN NOT NULL DEFAULT false,
  flow          TEXT CHECK (flow IN ('none', 'light', 'medium', 'heavy'))
);

CREATE TABLE symptom_log (
  id          SERIAL PRIMARY KEY,
  persona_id  INT NOT NULL REFERENCES persona(id) ON DELETE CASCADE,
  day         DATE NOT NULL,
  symptom     TEXT NOT NULL CHECK (symptom IN ('cramps', 'bloating', 'cravings', 'fatigue', 'low_mood', 'acne', 'headache', 'good_day'))
);

CREATE TABLE activity_log (
  id          SERIAL PRIMARY KEY,
  persona_id  INT NOT NULL REFERENCES persona(id) ON DELETE CASCADE,
  day         DATE NOT NULL,
  type        TEXT NOT NULL,
  minutes     INT NOT NULL CHECK (minutes > 0),
  feeling     TEXT CHECK (feeling IN ('easy', 'ok', 'hard'))
);

CREATE TABLE checkin (
  id              SERIAL PRIMARY KEY,
  persona_id      INT NOT NULL REFERENCES persona(id) ON DELETE CASCADE,
  week_start      DATE NOT NULL,
  energy          TEXT CHECK (energy IN ('low', 'ok', 'good')),
  cravings        TEXT CHECK (cravings IN ('rarely', 'sometimes', 'often')),
  meals_followed  TEXT CHECK (meals_followed IN ('few', 'some', 'most'))
);

-- ============ 5. Chat (thread memory, decision 4.5) ============
CREATE TABLE chat_thread (
  id          SERIAL PRIMARY KEY,
  persona_id  INT NOT NULL REFERENCES persona(id) ON DELETE CASCADE,
  started_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
  summary     TEXT,                      -- running summary of older messages
  expires_at  TIMESTAMPTZ NOT NULL
);

CREATE TABLE chat_message (
  id          SERIAL PRIMARY KEY,
  thread_id   INT NOT NULL REFERENCES chat_thread(id) ON DELETE CASCADE,
  role        TEXT NOT NULL CHECK (role IN ('user', 'coach')),
  text        TEXT NOT NULL,
  intent      TEXT CHECK (intent IN ('question', 'plan_change', 'log', 'smalltalk')),
  citations   JSONB NOT NULL DEFAULT '[]',
  created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
  -- safety-stop turns are never inserted here
);

-- ============ 6. Safety and evaluation (no text by design) ============
CREATE TABLE safety_event (
  id          SERIAL PRIMARY KEY,
  persona_id  INT NOT NULL REFERENCES persona(id) ON DELETE CASCADE,
  rule_id     TEXT NOT NULL,             -- e.g. 'pregnancy_stop' (rule ids from SB-011)
  layer       TEXT NOT NULL CHECK (layer IN ('keyword', 'classifier', 'output', 'plan')),
  occurred_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE trace (
  request_id      TEXT PRIMARY KEY,
  persona_id      INT REFERENCES persona(id) ON DELETE CASCADE,
  route           TEXT,                  -- question / plan_change / log / smalltalk / stop
  chunk_ids       TEXT[] NOT NULL DEFAULT '{}',
  chunk_scores    NUMERIC[] NOT NULL DEFAULT '{}',
  ai_mode         TEXT CHECK (ai_mode IN ('local', 'api')),
  model           TEXT,
  prompt_version  TEXT,
  tool_calls      JSONB NOT NULL DEFAULT '[]',   -- tool names and argument values, no free text
  checks          JSONB NOT NULL DEFAULT '{}',   -- pass/fail per gate
  latency_ms      INT,
  cost_eur        NUMERIC(8,5),
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);
