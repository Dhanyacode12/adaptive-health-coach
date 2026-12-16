# Architecture proof with pre-MVP v3

**Status:** 16 Dec 2026 · based on [pre-MVP v3](../../app/README.md) (branch `pre-mvp-v3`) · belongs to SB-009

Pre-MVP v3 runs the v2 screens on a real backend that follows the [architecture draft](README.md): AI through the Groq API, guideline search with sources, safety rules in code, plan tools on an MCP server, and a database. Fictional personas only (Lena, Anna), on one laptop.

> [!TIP]
> **Result:** the architecture's main design choice works. Rules, retrieval and tool checks in code keep the AI inside safe limits, even when the model behaves differently from what we expect. What is still open is mostly **choosing the parts** (model, provider, data, hosting), not the structure.

## 1. Tested successfully

| Segment | What we showed | Evidence |
|---|---|---|
| [1 App + backend](01-app-and-hosting.md) | The v2 screens can stay as a thin web app; all logic sits in one Python backend. Reusing v2's page took about a day, not a rebuild. | All 8 screens work against the API; browser check passed |
| [2 Routed RAG](02-ai-pipeline.md) | Code decides the route. Questions only get answers from guideline passages with sources. Without a good passage the coach says "no reliable source" instead of guessing. | Off-topic question refused; SB-003 questions 9 of 10 in a full run, the failing one 10 of 10 on reruns |
| [3 Agent loop over MCP](03-tools-and-mcp.md) | The AI changes the plan only through MCP tools, and the backend checks every call (allowed tool, allowed adjustment, at most 5 calls). Code, not the model, fills in the persona and the trigger. | Swap, adapt, gentler workout, check-in and logs ran through it; walnut granola blocked by the allergy rule with the reason shown |
| [4 Model switch](04-models.md) | Models come from one central setting, so changing them needs no code change. A fallback model takes over when the main one fails. | Groq limit reached during testing: the backup answered, then the coach said "busy" when both were limited |
| [5 Data + memory](05-data-and-memory.md) | The planned tables carry the whole app. The coach remembers the current chat; everything else it knows is visible data (profile, logs, change log). Safety-stop chats are not stored; traces hold no message text. | API tests; seeded Lena and Anna; reset per persona |
| [6 Layered safety](06-safety.md) | Keyword rules catch clear cases without AI; the AI safety label catches paraphrases ("trying for a baby"); plan rules and output checks sit after the AI. | 9 stop cases tested; check-in can only pick allowed adjustments |
| [7 Dish scan](07-dish-scan.md) | Photo → vision model → user confirms → levels without grams → one tip with a source; nothing saved. The confirm step is necessary. | Real Käsespätzle photo recognised (after adding recipe hints; without them the model said "scrambled eggs"); a screenshot is rejected |

**Test runs (16 Dec 2026):** 30 of 30 automated tests (`uv run pytest`); SB-003 test questions 9 of 10, the failing one passed on 2 reruns (`scripts/eval_sb003.py`); browser check of all screens 13 of 14 in the final run (the swap failed only on the Groq usage limit; it passed in earlier runs and in direct calls).

**Lessons the paper draft couldn't have taught us**
- A question about a planned meal ("why the lentil salad?") must search by the meal's nutrients, not its name.
- Answers need one retry when the output check fails.
- The AI tends to dodge a risky wish instead of passing it to the tool, so code reports blocked dishes itself.
- The vision model needs our recipe names as hints, and must be told to ignore text in images.
- Groq's free plan (about 100 requests per day per model) is too small for a demo; one chat turn uses 2–4 calls.

## 2. Still to prove

### Before the build gets bigger

| # | Open question | How to prove it | Passes when | Issue |
|---|---|---|---|---|
| 1 | **Can a local model do the job?** (decision: hybrid, local first) | Run v3 with `AI_MODE=local` on a laptop model (Ollama): sort messages with a safety label, run the tool loop over MCP, answer with sources | SB-003 questions ≥ 9 of 10; tool calls valid; one chat turn ≤ ~10 s on the demo laptop | SB-035 (#40) |
| 2 | **Which API provider: EU, cost, limits** | Measure calls and tokens per chat turn, multiply by demo + evaluation volume; check the EU provider's data terms | Cost per evaluation run known; no rate limit during a full demo; data terms fit special-category data | SB-035 (#40) |
| 3 | **Do retrieval and grounding hold on the full corpus?** | Index the full SB-003 corpus (the long guideline PDF, not 7 web pages); re-tune chunking and the threshold; add a per-statement groundedness check | No-source rate and wrong-answer rate measured; no uncited health statement in the test set | SB-035, SB-029 |
| 4 | **Is the safety layer robust against attacks?** | Red-team set: paraphrases, multi-turn chats, prompt injection in the chat and in retrieved text, tool-call manipulation ("set persona_id=2") | 0 missed stops in the set; no tool call outside the rules; injections have no effect | SB-011, SB-029 |

### For the cloud setup and evaluation

| # | Open question | How to prove it | Passes when | Issue |
|---|---|---|---|---|
| 5 | **Cloud setup in the EU** | Same code with Postgres instead of SQLite; Qdrant as a server or pgvector (local mode allows only one process); MCP server as its own service, protected over the network | Same tests and SB-003 questions pass in the cloud; redeploy without data loss | follow-up issue (cloud setup) |
| 6 | **Can the evaluation run on this architecture?** | Run the 150 personas automatically through the API; traces must record the model that actually answered | One run finishes within rate limits and budget; results reproducible within a small variance | SB-029, SB-012 |
| 7 | **The real recommender inside the rule filter** | Plug the Food.com model in behind the same rules; map nutrients via USDA / BLS 4.0 (also needed for the scan levels) | Rules still block 100%; ranking fast enough on the full recipe set | SB-019, SB-020, SB-024 |

**Smaller checks along the way:** chats are deleted after the set time · "delete my data" removes everything · traces never contain message text · the fallback model is logged correctly.

### Recommended order
1. **#1 and #2 together in SB-035, by Thu 31 Dec.** They decide the model; everything else depends on it. SB-035 still has no owner.
2. **#3 and #4** next: grounding and safety are the core of our "safe coach" claim and of the midterm demo.
3. **#5–#7** in S3/S4, once the model is fixed.

> [!WARNING]
> Two results could change the architecture. If the local model fails #1, "local first" becomes "API first, local as a showcase". If #5 runs into the one-process limit of Qdrant's local mode, the vector index moves to pgvector or a Qdrant server. Both are good questions for the AI architect.
