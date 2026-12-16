# pre-MVP v3: the prototype on a real backend

The v2 screens, now driven by a real system: an AI model through the Groq API, a guideline search with sources, safety rules in code, plan tools on an MCP server and a database. It runs on one laptop. **Fictional personas only** (Lena, Anna).

It follows the [architecture draft](../docs/architecture/README.md) (SB-009). Where v3 differs from the draft, see [Deviations](#deviations-from-the-architecture-draft).

## Run it

One-time setup:
```bash
uv sync                                   # Python packages
ollama pull nomic-embed-text              # local embedding model (needs Ollama running)
cp .env.example .env                      # then add your GROQ_API_KEY
uv run python scripts/fetch_dev_corpus.py # a few open guideline pages (or copy the full corpus from Drive into data/raw/guidelines/)
uv run python -m src.rag.ingest           # build the guideline index
uv run python -m src.data.seed            # create the demo database (Lena + Anna)
```

Every time:
```bash
scripts/dev.sh                            # MCP server on :8001 + app on :8000
```
Then open http://127.0.0.1:8000. The yellow **Facilitator** bar switches between Lena and Anna and resets the demo data.

## What is real and what is sample

| Part | In v3 | Code |
|---|---|---|
| Chat answers | Real: Groq `openai/gpt-oss-120b`, only from retrieved guideline passages, with numbered sources | [src/agent/answer.py](../src/agent/answer.py) |
| Router (intent + safety label) | Real: Groq `openai/gpt-oss-20b`, structured output | [src/agent/router.py](../src/agent/router.py) |
| Safety stops | Real: keyword rules first, then the router's safety label; fixed texts; stop turns are not stored | [src/safety/rules.py](../src/safety/rules.py) |
| Output check | Real: no calorie numbers, no medication advice, valid source marks; one retry, then a safe fallback | [src/safety/output.py](../src/safety/output.py) |
| Plan changes (swap, adapt, gentler workout) | Real: agent loop (max 5 calls) over an MCP server; every result passes the plan rules | [src/agent/loop.py](../src/agent/loop.py), [app/mcp/server.py](mcp/server.py) |
| Check-in, cycle log, activity log | Real: stored; they can trigger the agent loop with a fixed trigger | [app/api/main.py](api/main.py) |
| Dish scan | Real: Groq `qwen/qwen3.8-27b` suggests the dish, you confirm or type it; levels by composition; one tip with a source; **nothing saved** | [app/api/main.py](api/main.py) |
| Guideline index | Real, but only the open dev pages (7 documents). The full SB-003 corpus is on Drive | [src/rag/](../src/rag/) |
| Recipes, nutrients, workouts | **Sample**: 32 hand-made recipes (German + Indian) with approximate values | [src/data/sample_recipes.py](../src/data/sample_recipes.py) |
| Recommender | **Simple** scoring (cuisine, protein, fibre, vegetables, time) after the rule filter. The Food.com model comes in SB-024 | [src/recommender/simple.py](../src/recommender/simple.py) |
| Thresholds (calorie floor, scan levels) | **Provisional**, until SB-011 / SB-020 | [src/safety/plan_rules.py](../src/safety/plan_rules.py) |

## Deviations from the architecture draft

| Draft says | v3 does | Why | To decide |
|---|---|---|---|
| EU API model, local model first | Groq (US provider) | Key was already available; fictional data only | SB-035 (#40) |
| Postgres | SQLite (same tables, switch via `DATABASE_URL`) | No database server needed on a laptop | Cloud setup |
| Embeddings and vector index: open (SB-035) | Ollama `nomic-embed-text` + Qdrant local mode | `torch`/`onnxruntime` have no builds for Intel Macs | SB-035 (#40) |
| Food.com recommender | Simple scoring on sample recipes | Recommender is SB-019 / SB-024 | — |
| `AI_MODE` local / api | `api` only | Local mode is a later version | Next version |

## Tests and evaluation

```bash
uv run pytest -q                    # 30 tests: safety rules, output check, plan rules, MCP tools, API (no AI calls)
uv run python scripts/eval_sb003.py # the 10 SB-003 test questions through the running app (needs scripts/dev.sh)
```
Last runs (16 Dec 2026): pytest 30 of 30. SB-003 questions: 9 of 10 and 10 of 10 on reruns of the failing question (answers vary from run to run). Browser check of all screens: passed.

What v3 proves about the architecture, and what is still to prove: [docs/architecture/proof-v3.md](../docs/architecture/proof-v3.md).

## Known limits

- **Groq free plan: about 100 requests per day per model.** One chat turn needs 2–4 calls. When the main model hits its limit, the request moves to `gpt-oss-20b`; when both are used up, the coach says the AI service is busy. Before a demo or a test day, use a paid key or wait for the reset.
- **Citations:** the output check needs at least one valid source mark, not one per sentence. Some sentences can still be uncited. A per-statement groundedness check belongs in SB-029 / SB-035.
- **One process for the vector index:** Qdrant local mode allows one process. Stop the app before running `src.rag.ingest` again.
- **Traces** record the configured model, not the fallback model when it was used.
- **Small corpus:** only open dev pages are indexed, so some questions get "no reliable source".
- **No accounts:** the persona comes from the Facilitator bar. Not for real users.
