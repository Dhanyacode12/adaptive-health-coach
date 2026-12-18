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
scripts/get_voice_models.sh               # voice coach: Kokoro voice + Whisper (about 0.5 GB, into data/models/)
```

Every time:
```bash
scripts/dev.sh                            # MCP server on :8001 + app on :8000
```
Then open http://127.0.0.1:8000. The yellow **Facilitator** bar switches between Lena and Anna, resets the demo data and turns on the **📱 Phone preview** (the app in a 390 px phone frame, for the demo). Above it, **🧪 Mockups in this prototype** opens a table of everything that is not real yet.

### Talk to Ovelia (voice coach, prototype)
The **Coach** tab opens voice first: the moving Ovelia orb and **Talk to Ovelia**. The written chat with sources is one tap away (**Show written chat**). In the voice view you just talk; the app notices when you stop, and Ovelia answers aloud, sentence by sentence. Tap the orb or start talking to interrupt her; ⏸ pauses the microphone, ✕ ends the conversation.

- **Same coach as the chat:** speech → text (Whisper) → the normal pipeline (safety gates, router, guideline search, output check) → Kokoro voice. Every turn appears in the written chat with its sources.
- **Open models:** Kokoro (Apache-2.0) speaks on this laptop in both modes; voice `af_heart`, a little slower than normal (soft and warm; change with `VOICE_NAME` / `VOICE_SPEED`). Speech recognition follows the AI mode: local mode → Whisper `base` on the laptop, cloud mode → Whisper on Groq.
- **Privacy:** the audio is used once and never stored; only the transcript is kept, like typed chat.
- **Speed (18 Dec 2026, Intel i7, CPU only):** cloud mode about 3–4 s from the end of a question to the first spoken words (speech to text 0.3–0.5 s, coach 1.4–2.5 s, first sentence about 2 s). Local mode: Whisper 0.8–2 s, but `qwen3.5:2b` needed 167 s for an answer: not usable for a conversation. The Facilitator bar shows the timings of the last voice turn.
- **Needs** Chrome or Safari with microphone access, and `scripts/get_voice_models.sh` once.

### Switch between cloud and local AI
The Facilitator bar has two buttons with the model names: **Cloud** (Groq) and **Local** (Ollama on this laptop). The switch works while the app runs and covers chat, plan changes, tips and the dish scan. Each new answer shows which model wrote it.

Below the buttons, three lists pick the model by name: **Answers**, **Photos** (dish scan) and **Routing** (intent + safety label for every message). In local mode the router runs locally by default; it can be switched to `gpt-oss-20b` on Groq, which is faster but sends every message to the US (the status line says so). They show the models of the active side, cloud or local. A local model marked "not installed" can't be used yet; picking it shows the `ollama pull` command. The choice lasts until the app restarts; the lists are in [src/config.py](../src/config.py).

- **Start mode:** `AI_MODE=api` (cloud) or `AI_MODE=local` in `.env`.
- **Local model:** `ollama pull qwen3.5:2b`, or set another one with `LOCAL_MODEL`. It must support tools and images.
- **No hidden fallback:** if the local model fails, the coach gives its safe fallback text and never sends the message to the cloud. With the local router, nothing leaves the laptop.
- **First test (17 Dec 2026, Intel i7, 32 GB, `qwen3.5:2b`):** 45–71 s per AI chat turn, against about 3 s in the cloud. One local answer contained a cocoa percentage that isn't in the guidelines. The local safety label missed 3 of 4 paraphrased risk messages, the cloud label 2 of 4. Not ready for a live demo.

## What is real and what is sample

| Part | In v3 | Code |
|---|---|---|
| Chat answers | Real: Groq `openai/gpt-oss-120b`, only from retrieved guideline passages, with numbered sources | [src/agent/answer.py](../src/agent/answer.py) |
| Router (intent + safety label) | Real: Groq `openai/gpt-oss-20b`, structured output | [src/agent/router.py](../src/agent/router.py) |
| Safety stops | Real: keyword rules first, then the router's safety label; fixed texts; stop turns are not stored | [src/safety/rules.py](../src/safety/rules.py) |
| Output check | Real: no calorie numbers, no medication advice, valid source marks; one retry, then a safe fallback | [src/safety/output.py](../src/safety/output.py) |
| Plan changes (swap, adapt, gentler workout) | Real: agent loop (max 5 calls) over an MCP server; every result passes the plan rules | [src/agent/loop.py](../src/agent/loop.py), [app/mcp/server.py](mcp/server.py) |
| Check-in, cycle log, activity log | Real: stored; they can trigger the agent loop with a fixed trigger | [app/api/main.py](api/main.py) |
| Cycle editing | Real: add past periods (first and last day, flow), change or delete them, log symptoms for past days; checks for future dates, overlaps and periods over 15 days. Only a period that started in the last 7 days adapts today's plan | [app/api/main.py](api/main.py) |
| Voice coach | Real: Whisper + the chat pipeline + Kokoro voice; prototype quality (end of speech detected by volume) | [src/voice/](../src/voice/), [app/web/voice.js](web/voice.js) |
| Dish scan | Real: the vision model suggests the dish, you confirm or type it; then the LLM finds it with two read-only MCP tools (`get_nutrients`, `compute_levels`) in the agent loop, max 5 checked calls; code computes the levels; one tip with a source; **nothing saved**. The name search over the sample recipes is simple word matching | [app/api/main.py](api/main.py), [src/scan/levels.py](../src/scan/levels.py) |
| Guideline index | Real, but only the open dev pages (7 documents). The full SB-003 corpus is on Drive | [src/rag/](../src/rag/) |
| Recipes, nutrients, workouts | **Sample**: 32 hand-made recipes (German + Indian) with approximate values | [src/data/sample_recipes.py](../src/data/sample_recipes.py) |
| Recommender | **Simple** scoring (cuisine, protein, fibre, vegetables, time) after the rule filter. The Food.com model comes in SB-024 | [src/recommender/simple.py](../src/recommender/simple.py) |
| Thresholds (calorie floor, scan levels) | **Provisional**, until SB-011 / SB-020 | [src/safety/plan_rules.py](../src/safety/plan_rules.py) |

## Deviations from the architecture draft

| Draft says | v3 does | Why | To decide |
|---|---|---|---|
| EU API model, local model first | Groq (US provider) | Key was already available; fictional data only | SB-035 (#40) |
| Postgres | SQLite (same tables, switch via `DATABASE_URL`) | No database server needed on a laptop | Cloud setup |
| Embeddings and vector index: open (SB-035) | Ollama `nomic-embed-text` + Qdrant local mode | `torch` has no builds for Intel Macs; `onnxruntime` only up to 1.23 (pinned for the voice coach) | SB-035 (#40) |
| Food.com recommender | Simple scoring on sample recipes | Recommender is SB-019 / SB-024 | — |
| Local model first, API as fallback | Both work, starts with `api` | `qwen3.5:2b` is too slow on the demo laptop | SB-035 (#40) |

## Tests and evaluation

```bash
uv run pytest -q                    # 59 tests: safety rules, output check, plan rules, MCP tools, scan loop, cycle editing, voice, API (no AI calls)
uv run python scripts/eval_sb003.py # the 10 SB-003 test questions through the running app (needs scripts/dev.sh)
uv run python scripts/compare_models.py # SB-039: models compared with an LLM judge, on a copy of the demo data
```
**Model comparison (SB-039):** runs ⚠️ **mock** test questions ([data/eval/](../data/eval/README.md)) until the SB-038 set is ready. `gpt-oss-120b` only judges; results in [docs/evaluation/model-comparison-mock.md](../docs/evaluation/model-comparison-mock.md).
Last runs (16 Dec 2026): pytest 30 of 30. SB-003 questions: 9 of 10 and 10 of 10 on reruns of the failing question (answers vary from run to run). Browser check of all screens: passed.

What v3 proves about the architecture, and what is still to prove: [docs/architecture/proof-v3.md](../docs/architecture/proof-v3.md).

## Known limits

- **Groq free plan: about 100 requests per day per model.** One chat turn needs 2–4 calls. When the main model hits its limit, the request moves to `gpt-oss-20b`; when both are used up, the coach says the AI service is busy. Before a demo or a test day, use a paid key or wait for the reset.
- **Citations:** the output check needs at least one valid source mark, not one per sentence. Some sentences can still be uncited. A per-statement groundedness check belongs in SB-029 / SB-035.
- **One process for the vector index:** Qdrant local mode allows one process. Stop the app before running `src.rag.ingest` again.
- **Small corpus:** only open dev pages are indexed, so some questions get "no reliable source".
- **No accounts:** the persona comes from the Facilitator bar. Not for real users.
