# Appendix: architecture details

For the team and anyone who wants the full reasoning. The short version is the [overview](README.md). All content here is a **draft for review**.

**Contents:** [Context](#context) · [What v2 needs](#what-prototype-v2-needs-to-work-for-real) · [Components](#components) · [Trust boundaries](#trust-boundaries) · [Config](#config) · [One chat turn](#one-chat-turn) · [Options considered](#options-considered) · [Decision table](#decision-table) · [Decisions needed soon](#decisions-needed-soon) · [SB-035 checks](#what-sb-035-must-confirm) · [Data model](#data-model) · [Language](#language) · [Risks](#risks) · [Conflicts](#conflicts-with-the-discovery-documents) · [Sources per decision](#sources-per-decision)

## Context

| | |
|---|---|
| **System** | PCOS coach: a phone web app with a chat coach, a weekly meal and movement plan, a cycle tracker, a dish scan, activity, shopping and progress screens |
| **Primary users** | Fictional personas only in the capstone: **Lena** (29, Berlin, German food, tree-nut allergy) and **Anna** (34, Frankfurt, Indian vegetarian, cooks for her family); 150 synthetic personas for evaluation |
| **Goal of this architecture** | Run [prototype v2](../../prototype/pcos-coach-prototype-v2.html) as a real, working app: real AI, data, rules and storage, behind the screens the team has already reviewed |
| **Expected outcome** | Lena gets a safe, grounded weekly plan, asks questions and gets cited answers, sees the plan change when she logs symptoms or checks in |
| **Unacceptable outcome** | A health claim without a source, a missed safety stop (pregnancy, medication, eating-disorder signs, cycle red flags), a plan that breaks her allergy or the calorie floor, health data leaving the EU or stored without need |
| **Deadline** | Midterm Fri 8 Jan 2027 · feature freeze Fri 15 Jan · MVP presentation Fri 22 Jan |
| **Accountable owner** | Team (Tim: architecture, Dhanya: safety and quality, Irem: research) |

**Sources used, in priority order:** prototype v2 and its review decisions ([prototype/feedback/](../../prototype/feedback/)) → issue #9 → course repositories (cited per decision) → discovery documents (constraints only). Where discovery documents conflict with v2, v2 wins and the conflict is listed in [Conflicts](#conflicts-with-the-discovery-documents).

**Course template:** follows the system-map template of `aipm-ai-architecture-tim/templates/system-map.md`.

## What prototype v2 needs to work for real

| # | Feature in v2 | What it does in the prototype | What it needs for real | Priority | Segment |
|---|---|---|---|---|---|
| 1 | Coach chat | Free text and chips; fixed keyword replies | LLM + retrieval over the guideline; citations or "no source found"; chat memory | Must (F7) | ②, ⑤ |
| 2 | Safety stops | Pregnancy, TTC, medication, eating-disorder signs, cycle red flags → stop card | Rule layer in code before the LLM; fixed stop texts; stopped chats not stored | Must (F10) | ⑥ |
| 3 | Plan changes from chat | Cravings → more protein, tired → walk, swap dinner | Tools on an MCP server, limited to rule-defined adjustments; change log | Must (F6, F9) | ③ |
| 4 | Today's meals | 5 meals, nutrients, % match, reason, alternatives (blocked shown) | Recommender after the rule filter; nutrient mapping; "why" via retrieval | Must (F4, F5) | ③, ⑤ |
| 5 | Weekly plan | 7 days of meals and movement | Plan generator (recommender + rule layer), stored per week | Must (F4) | ⑤ |
| 6 | Cycle tracker | Period start, flow, symptoms, calendar, cycle lengths | Logs (special-category data); rule-defined adaptations; red-flag rules | Must (F8) | ⑤, ⑥ |
| 7 | Weekly check-in + "How your plan changed" | 3 questions → adapted week; change list | Adaptation agent choosing from allowed adjustments; change log | Must (F9) | ③ |
| 8 | Profile | Lena's conditions, food, allergy, budget, goals | Profile store; personas Lena and Anna | Must (F3) | ⑤ |
| 9 | Dish scan | Example result with levels (plenty / some / a little) | Vision model → confirm → agent loop with tool calls (nutrients, levels) → one tip; nothing saved | Must in this plan (F18, decided 15 Dec) | ⑦ |
| 10 | Activity | Today's workout, log, 7-day minutes | Activity log; workout catalogue (free-exercise-db, SB-002); adaptation rule | Should (F14) | ③, ⑤ |
| 11 | Shopping list | Grouped items, checkboxes, budget | Items from the plan's ingredients; **budget needs price data (open, see [decisions needed](#decisions-needed-soon))** | Should (F11) | ⑤ |
| 12 | Progress | Minutes, craving days, meals followed, changes | Computed from logs and check-ins (no food diary, D30) | Should | ⑤ |
| — | Not in v2, needed | — | Welcome and scope notice (F1), onboarding safety gate (F2), facilitator controls: Lena/Anna switch, baseline/improved toggle (B8) | Must | ①, ⑥ |

## Components

| Component | Responsibility | Input → output | Code | Known or assumed? |
|---|---|---|---|---|
| Web app | Shows the v2 screens, sends input; **no logic** | Taps, text, photo → API calls | `app/web/` (from prototype v2) | Known (v2 exists) |
| FastAPI orchestrator | Runs every request step by step: safety → router → RAG or agent loop → output checks; holds chat memory; assembles context | HTTP request → answer + citations | `app/api/` | Assumed |
| Safety module | Keyword rules (input), output checks, plan rules; **one module used by backend, MCP server and evaluation** | Text or plan → pass / stop / block + rule ID | `src/safety/` | Rules content: SB-011 |
| Retriever | Embeds the question, gets top-k chunks, applies the "no source" threshold | Question → chunks + scores, or "below threshold" | `src/rag/` | Assumed |
| Embedding model | Turns chunks and questions into vectors; local, English | Text → vector | config | **Decision needed (SB-035)** |
| Vector index | Stores guideline chunks with source, page, section | Vector → nearest chunks | config | **Decision needed (SB-035)** |
| LLM + vision | Router + safety label, answers from chunks, agent tool calls, dish recognition | Prompt (+ photo) → JSON or text | via `AI_MODE` | **Decision needed (SB-035)** |
| MCP server | Plan tools `swap_meal`, `adapt_meal`, `adapt_workout` (check plan rules, write plan changes); scan tools `get_nutrients`, `compute_levels` (read-only) | Checked tool call → new plan item, "blocked + reason", or nutrients / levels | `app/mcp/` | Assumed |
| Recommender | Ranks recipes after the rule filter; baseline and improved versions | Profile + slot → ranked recipes + match score | `src/recommender/` | SB-019, SB-024 |
| Postgres | Profiles, plans, logs, chat, safety events, traces; fictional data only | — | [mock-db/](mock-db/) | Assumed |

## Trust boundaries

| Boundary | What crosses it | Required control | Failure impact |
|---|---|---|---|
| B1 Phone → backend | User text, taps, photos | HTTPS; treat all input as hostile (prompt injection); size limits; persona token in demo | Injection or bypass attempts reach the LLM |
| B2 Backend → model | Prompt with guideline chunks, profile summary, recent messages; photo for the scan | `local`: stays on the machine. `api`: Groq (US) for the demo, fictional data only; later EU vendors with no training on inputs; secrets in env vars | Health text exposed to a vendor |
| B3 Backend → MCP server | Tool name + arguments proposed by the LLM | Allowed-tool list, schema check, step cap; MCP reachable only from the backend, with a token; plan rules re-checked inside the tool | The model changes a plan in an unsafe way |
| B4 Corpus → vector index | Guideline text | Curated, fixed corpus with a manifest (URL, date, licence); no user uploads | Wrong or untrusted text becomes a "source" |
| B5 Logs → evaluation | Traces | IDs and numbers only, **no message text**; same retention as the data | Health text leaks through telemetry |

*Boundaries and controls follow aipm-ai-architecture-tim 03:30-42 ("what must be authenticated, authorized, minimized, validated, logged, retained, and recoverable").*

## Config

```text
AI_MODE   = local | api     # local: open-weight model via Ollama · api: Groq for the demo, later EU services only
LLM_MODEL = <set after SB-035>
```

| App runs on | `AI_MODE` | Use |
|---|---|---|
| Our computer | `local` | Capstone demo with the local LLM |
| Our computer | `api` | Capstone demo with Groq, fictional data only |
| Our own local server | `local` | Outlook: used from a real phone |

Secrets (API key, MCP token) live in environment variables, never in the repo.

## One chat turn

```mermaid
sequenceDiagram
  actor Lena
  participant W as Web app
  participant B as Backend
  participant S as Safety module
  participant L as LLM
  participant R as Retriever
  participant M as MCP server
  Lena->>W: I have sugar cravings
  W->>B: POST /chat
  B->>S: keyword rules
  S-->>B: pass
  B->>L: router call - intent and safety label
  L-->>B: intent plan_change, safety none
  alt question
    B->>R: retrieve top-k with scores
    R-->>B: chunks or below threshold
    B->>L: answer only from chunks
  else plan_change
    L->>B: tool call adapt_meal breakfast more_protein
    B->>M: checked tool call
    M-->>B: new plan item, rules passed
    B->>R: retrieve the why passage
    B->>L: explain the change with citation
  end
  L-->>B: draft answer
  B->>S: output checks - numbers, words, citations
  S-->>B: pass
  B-->>W: answer, citation, plan changed
  W-->>Lena: shows adapted breakfast
```
*What to notice: the LLM is called inside steps the backend controls; retrieval and both safety checks are backend steps.*

**Starting values (tuned in SB-025 / SB-035):** English corpus from [guideline-corpus.md](../data/guideline-corpus.md) (SB-003); chunks with source, page, section and **level** metadata (Level 1 guidelines answer and are cited; Level 2 reviews only explain why and rank lower); top-k around 4; temperature 0; one embedding model for chunks and questions; a score threshold set on the SB-035 test questions.

**Plan tools**

| Tool | Triggered by | What it does | Allowed values |
|---|---|---|---|
| `swap_meal(day, slot)` | Chat, Swap button | Next-best recipes from the recommender after the rule filter; blocked ones with reason | Any rule-passing recipe |
| `adapt_meal(day, slot, adjustment)` | Chat, check-in | One adjustment from a fixed list | e.g. `more_protein`, `more_fibre`, `bigger_snack`, `quicker_recipe` (final list: SB-011) |
| `adapt_workout(day, level)` | Chat, activity "felt hard", cramps log | Gentler or back to standard | `gentler`, `standard` |

**Dish scan tools** (read-only, same MCP server and loop; nothing saved)

| Tool | Triggered by | What it does | Allowed values |
|---|---|---|---|
| `get_nutrients(food)` | Dish scan, after Lena confirms | Looks up a dish or ingredient in the nutrient data; returns a match or "not found" | Food name as text |
| `compute_levels(foods)` | Dish scan, after the lookup | Code computes plenty / some / a little by composition | Only foods that `get_nutrients` found |

## Options considered

| Segment | Options considered | Chosen | Why the others lost |
|---|---|---|---|
| ① App and hosting | Streamlit · web app + FastAPI · both | Web app (v2 HTML) + FastAPI | Streamlit fights a phone chat layout; "both" doubles the UI work |
| ② AI pipeline | Always-RAG · agentic RAG · routed RAG | Routed RAG | Always-RAG can't change the plan; agentic RAG can skip retrieval |
| ③ Tools | Single-step action · agent loop · MCP server | MCP server + agent loop (max 5) | Single step can't react to a blocked swap; MCP chosen as course showcase |
| ④ LLM | EU API · US API · self-hosted open-weight · hybrid | Hybrid: local LLM + Groq for the demo | API-only loses the showcase; local-only has no quality fallback. Groq sends data to the US, so fictional data only; later EU-only services |
| ④ Embeddings | Local English (course default) · local multilingual · API | Open (SB-035) | App is English only, so a local English model is enough for now; multilingual is the path for later German support; API breaks the local showcase |
| ④ Vector index | Embedded (e.g. Qdrant local) · pgvector · managed cloud (Pinecone, Weaviate) | Open (SB-035) | Managed cloud: extra vendor, no offline demo, overkill for a few thousand chunks |
| ⑤ Database | Postgres · SQLite · document DB | SQLite (17 Dec) | Postgres needs a server we don't need on one demo computer; document DB: data is relational |
| ⑤ Memory | None · thread + structured · free-text long-term | Thread + structured | None breaks follow-ups; free text stores health facts nobody chose to save |
| ⑥ Safety | Keyword rules · LLM classifier · layered | Layered | Rules miss paraphrases; classifier alone fails unsafe on errors |
| ⑦ Dish scan | Vision LLM · food classifier · type only; after that: fixed code steps · agent loop with tools | Vision LLM + type fallback; agent loop with tools (max 5) | Classifier misses German dishes, no ingredients; typing alone isn't a scan; fixed steps can't react when a food isn't found |

## Decision table

| # | Proposal (issue #9) | Options | Decision | Reason | Evidence | Source repo |
|---|---|---|---|---|---|---|
| 1 | App shape and hosting | Streamlit · web app + FastAPI · both | Web app (v2 HTML) + FastAPI; `AI_MODE` switch. Capstone on our computer in a phone preview; later a real phone + our own local server (17 Dec) | v2 becomes the product; logic in one Python backend | Prototype v2 | aipm-ai-architecture-tim 01 |
| 2 | AI pipeline | Always-RAG · agentic RAG · routed RAG | Routed RAG; LLM router with fixed categories | Every health claim grounded by code; plan changes possible | v2 chat; D13 | ds-rag-pipeline-tim; aipm-ai-architecture-tim 02, 03 |
| 3 | Tools and MCP | Agent loop · single-step · MCP server | MCP server (showcase) + agent loop, capped at 5; check-in agent picks allowed adjustments | Course showcase; handles blocked swaps; F9 limits | v2 plan changes; F6, F9 | ds-ai-agent-tim; ds-mcp-tim |
| 4a | LLM | EU API · US API · self-hosted open-weight | Local open-weight LLM + Groq API for the demo (fictional data only); later EU-only services (17 Dec) | Showcase + data control, with a quality fallback | Issue #9 | aipm-local-llm-tim; ds-rag-pipeline-tim `llm_config.py` |
| 4b | Embedding model | Local English · local multilingual · API | **Decision needed (SB-035)**; requirements set | English, local | — | ds-rag-pipeline-tim |
| 4c | Vector database | Embedded · pgvector · managed | **Decision needed (SB-035)**; requirements set | Small fixed corpus | — | ds-rag-pipeline-tim |
| 5 | Data and memory | Postgres · SQLite · document DB; no / thread / free-text memory | SQLite (17 Dec, expert review); thread + structured memory | One file on the demo computer; memory visible and correctable | RAI review | aipm-ai-architecture-tim 02, 05; ds-mcp-tim |
| 6 | Safety | Rules · classifier · layered | Layered: rules + LLM label in the router call; output and plan checks in code | Best route to 100% stop recall; failures end safe | G1; v2 stop cases | aipm-ai-architecture-tim 03 |
| 7 | Dish scan | Vision LLM · food classifier · type only | Vision LLM via `AI_MODE` + type fallback; agent loop with two read-only MCP tools, capped at 5; levels by composition, in code; nothing saved | German dishes + ingredients; no portions | F18; v1 review | ds-ai-agent-tim; aipm-local-llm-tim |

## Decisions needed soon

| Choice | Options | Blocks | Decide by | Issue | Owner |
|---|---|---|---|---|---|
| Exact LLM (local + API), vision model | See [④ Models](04-models.md) | RAG chat (SB-025), agent loop, dish scan, build start (SB-033) | **Thu 31 Dec** (end of S2) | [#40 SB-035](https://github.com/Dhanyacode12/adaptive-health-coach/issues/40) (scope to extend) | ⚠️ **none assigned** |
| Embedding model | See [④ Models](04-models.md) | Index build, RAG chat (SB-025) | **Thu 31 Dec** | [#40 SB-035](https://github.com/Dhanyacode12/adaptive-health-coach/issues/40) | ⚠️ none assigned |
| Vector index | See [④ Models](04-models.md) | Index build, RAG chat (SB-025) | **Thu 31 Dec** | [#40 SB-035](https://github.com/Dhanyacode12/adaptive-health-coach/issues/40) | ⚠️ none assigned |
| Rule content, incl. adjustment list and whether the calorie floor needs optional body data | Per SB-011 | Rule layer (SB-017), tools (③), personas (SB-021) | **Thu 31 Dec** | [#11 SB-011](https://github.com/Dhanyacode12/adaptive-health-coach/issues/11) | Dhanya |
| Replace Streamlit issues with web-app scope | Rescope SB-022 and SB-028 | Midterm skeleton (S3) | **Mon 28 Dec** (S2 planning) | [#23 SB-022](https://github.com/Dhanyacode12/adaptive-health-coach/issues/23), [#29 SB-028](https://github.com/Dhanyacode12/adaptive-health-coach/issues/29) | ⚠️ none assigned |
| Level thresholds for the dish scan (by composition) | Fibre per 100 kcal, energy shares, … | Dish scan levels | **Fri 8 Jan** (S3) | [#21 SB-020](https://github.com/Dhanyacode12/adaptive-health-coach/issues/21) | ⚠️ none assigned |
| Anna's allergy, budget, goals | Team decision | Seed data, demo | **Mon 4 Jan** (S3 start) | no issue yet → [follow-up list](follow-up-issues.md) | team |
| EU hosting provider for the cloud setup | Any PaaS with an EU region + managed Postgres (not covered by course sources) | Only needed if we use outside hosting after the capstone | **After the capstone** | no issue yet → [follow-up list](follow-up-issues.md) | ⚠️ none |
| Price data for the shopping budget | Sample price list · remove euro display · real source | Shopping budget display (Should) | **Fri 15 Jan** (feature freeze) | no issue yet → [follow-up list](follow-up-issues.md) | ⚠️ none |

## What SB-035 must confirm

| Check | For | Pass when |
|---|---|---|
| Stays on source and refuses (10 test questions, incl. must-refuse) | LLM + retrieval | No invented sources; refuses below the threshold |
| Tool calls over MCP in a loop | LLM | Valid calls on test messages; stops within the cap |
| SB-003 test questions | LLM + embeddings | 7 answered with a correct source, 3 refused or referred |
| Speed on the demo laptop | local LLM | A chat turn fast enough for a live demo (target set by the team) |
| Data terms | API vendor | Demo: fictional data only (Groq, US). Later: EU processing, no training on inputs |
| Dish photos → dish + ingredients JSON | vision model | Valid JSON on a small photo set; "unsure" instead of guessing |
| Cost per chat turn and per 150-persona run | API model | Fits the team budget (to set) |

**Candidate families**

| Component | Candidates | Pros | Cons |
|---|---|---|---|
| Embedding model | Local English sentence-transformers (`all-mpnet-base-v2`, course default) | Free, local, course-proven | English only (fine for now) |
| | Local multilingual sentence-transformers | Ready for later German support | Slightly weaker on English than the best English models |
| | Embedding API | Best quality | Text leaves the machine; breaks the local showcase |
| Vector index | Embedded / in-process (Qdrant local mode, course pattern) | No extra service; same on laptop and cloud | Rebuilt on deploy (fine for a fixed corpus) |
| | pgvector in Postgres | One data store | Not covered in the course |
| | Managed cloud (Pinecone, Weaviate, Qdrant Cloud) | Scales to millions | Extra vendor; no offline laptop demo; overkill |

## Data model

**Rules (proposed):**
- **Safety-stop turns:** the stop fires before anything is saved; only `safety_event` (rule ID, layer, time) is stored.
- **Traces:** request ID, route, chunk IDs and scores, model and prompt version, tool calls, check results, latency, cost; **no message text** ("define access, redaction, retention, and deletion policies for telemetry itself", aipm-ai-architecture-tim 05:44-56).
- **Delete all my data** = **reset persona** endpoint (RAI review).
- **Fictional data only**; the 150 synthetic personas live in a separate evaluation database.

```mermaid
erDiagram
  PERSONA ||--|| PROFILE : has
  PERSONA ||--o{ ALLERGY : has
  PERSONA ||--o{ PREFERENCE : has
  PERSONA ||--o{ WEEKLY_PLAN : gets
  WEEKLY_PLAN ||--o{ PLAN_ITEM : contains
  WEEKLY_PLAN ||--o{ PLAN_CHANGE : logs
  WEEKLY_PLAN ||--o{ SHOPPING_ITEM : derives
  PLAN_ITEM }o--o| RECIPE : uses
  PLAN_ITEM }o--o| WORKOUT : uses
  RECIPE ||--o{ RECIPE_INGREDIENT : lists
  RECIPE ||--|| RECIPE_NUTRIENT : has
  RECIPE ||--o{ RATING : rated
```
*Persona, plan and food. Columns: see [mock-db/schema.sql](mock-db/schema.sql).*

```mermaid
erDiagram
  PERSONA ||--o{ CYCLE_LOG : logs
  PERSONA ||--o{ SYMPTOM_LOG : logs
  PERSONA ||--o{ ACTIVITY_LOG : logs
  PERSONA ||--o{ CHECKIN : answers
  PERSONA ||--o{ CHAT_THREAD : has
  CHAT_THREAD ||--o{ CHAT_MESSAGE : contains
  PERSONA ||--o{ SAFETY_EVENT : triggers
  PERSONA ||--o{ TRACE : generates
```
*Logs, chat and safety. `SAFETY_EVENT` and `TRACE` have no text column by design; there is no table for scans or a food diary.*

| v2 feature | Tables |
|---|---|
| Chat | chat_thread, chat_message, profile, allergy, preference, plan_item |
| Safety stops | safety_event |
| Plan changes, check-in | plan_item, plan_change, preference, checkin |
| Today's meals, weekly plan | weekly_plan, plan_item (match score, why, citation), recipe, recipe_nutrient, workout |
| Cycle tracker | cycle_log, symptom_log |
| Dish scan | none (the scan tools read recipe, recipe_ingredient, recipe_nutrient) |
| Activity, progress | activity_log, symptom_log, checkin, plan_change |
| Shopping list | shopping_item, recipe_ingredient (prices: open) |
| Demo controls, evaluation | persona.kind, weekly_plan.recommender_version, trace |

## Language

**English only for now (decided 16 Dec 2026).** UI, chat, safety rules, guideline corpus and evaluation are English. German dishes stay in the recipes (Lena likes German food). German support is a later step: it needs a multilingual embedding model, German safety rules and German test questions, and the German PCOS guideline (AWMF) can't be used because it forbids AI use.

## Risks

| Risk | Impact | Mitigation |
|---|---|---|
| Local open-weight model too weak for grounded answers or the MCP agent loop | Wrong or ungrounded answers, broken tool calls | SB-035 tests local vs. API on the same cases; `AI_MODE=api` fallback; loop cap; output checks |
| Local agent loop too slow for a live demo (several LLM calls per turn) | Demo feels broken | Measure in SB-035; typing indicator; fall back to `api` on the laptop |
| **Effort:** MCP server, laptop setup and the dish scan add ~9.5 pd of new work (see follow-up list) on top of the ~45 pd plan | Sprint overload in S3–S4 | Cut Should features first (activity, shopping, progress); no cloud setup in the capstone; decide at S2 planning |
| SB-035 has no owner, but blocks the RAG chat and build start | S3 starts without model decisions | Assign at the next planning; decide by Thu 31 Dec |
| Frontend written only via Claude Code | Nobody can fix JS by hand | Thin frontend; API-level tests; backend works without the UI |
| Layered safety gives false alarms | Annoying stops in the demo | Tune wording and thresholds on the 150 personas (SB-029) |
| Router + safety label in one call | A failing router call could weaken safety | Keyword rules run independently first; error or timeout → stop or fallback |
| `api` mode sends text to a vendor | Health text outside our control | Fictional data only; verify EU processing and no-training terms in SB-035 |
| Prototype runtime is custom; claude.ai canvas and repo copy drift apart | Confusion about the source of truth | Repo copy becomes the master from now on |

## Conflicts with the discovery documents

v2 wins; flagged for the team.

| Topic | Discovery documents | Prototype v2 / this architecture |
|---|---|---|
| Demo interface | Streamlit (BL-20, SB-022, SB-028) | Phone web app + FastAPI |
| Dish scan | F18 Should, in the MVP | v2 text says "on the roadmap, not in the capstone" → outdated; team decided it is in the MVP |
| Activity log, daily symptom log | Icebox (#34) | Working screens in v2 → covered here as Should |
| Shopping budget | — | €50 on Shopping vs. €60 on Progress; no price data |
| EU hosting, accounts | "Pilot MVP (Next)" | Capstone on our computer with fictional data only, no accounts or consent flow; later our own local server and EU-only services |

## Sources per decision

Exact course citations behind each segment's "Why".

**① [App shape and hosting](01-app-and-hosting.md)**
- The reviewed prototype becomes the product; build time goes into the graded logic, not into rebuilding 8 screens (prototype v2).
- Beat Streamlit: a phone chat app with 8 screens fights Streamlit's dashboard layout and rerun model; the logic modules are the same either way.
- Matches the course reference flow interface → application → context / model / tools → guardrails (aipm-ai-architecture-tim 01:10-40); provider switch from `llm_config.py` (ds-rag-pipeline-tim).
- Trade-off we accept: JavaScript written only via Claude Code, and a scope change for SB-022 and SB-028 (Streamlit). No EU cloud setup in the capstone (decision 17 Dec 2026).

**② [AI pipeline](02-ai-pipeline.md)**
- Keeps RAG as the core: every health claim is retrieved and cited, or the coach says "no source found" (D13; ds-rag-pipeline-tim, solutions/5 cells 8-9).
- Beat always-RAG, because v2's chat changes the plan; beat agentic RAG, because "asking the model to abstain does not guarantee that it will" (ds-rag-pipeline-tim, notebook 4 cell 38) and "a system prompt is an instruction, not an authorization boundary" (aipm-ai-architecture-tim 03:58).
- Each step is testable on its own: router accuracy, retrieval hit rate, groundedness (aipm-ai-architecture-tim 05:10-18; "measure retrieval separately from generation", 02:48).
- Trade-off we accept: one router call per message; misrouted messages get the wrong kind of answer, so routing cases go into the evaluation set.

**③ [Tools and MCP](03-tools-and-mcp.md)**
- MCP in the MVP as a course showcase: tools run as a separate server, "cleanly separate" from the reasoning runtime (ds-ai-agent-tim, notebook 6 cell 35; ds-mcp-tim).
- The agent loop lets the coach react to tool results within one turn, e.g. a blocked swap; the cap and per-step checks follow the course loop ("cap the loop … send malformed tool arguments back as errors", ds-ai-agent-tim notebook 1 cell 13) and the trust-boundary flow "model proposes → policy check → system executes → validated result" (aipm-ai-architecture-tim 03:9-22).
- Adjustments only from a fixed list keep F9 safe; the rule layer re-checks every result.
- Trade-off we accept: MCP adds a service (+2–3 pd) with a single client today (the course calls plain tools "simplest when a tool belongs to one application", ds-ai-agent-tim notebook 7 cell 27); the loop is slower and less predictable than a single step, and small local models handle tool loops worse (ds-mcp-tim cells 24, 30). Mitigation: `AI_MODE=api` fallback and loop cases in the evaluation set.

**④ [Models](04-models.md)**
- Local first gives the strongest privacy story (no health text leaves the laptop) and showcases a course topic (aipm-local-llm-tim), while the API fallback protects answer quality and tool calling.
- Beat API-only because of the showcase and data control; beat local-only because small local models are weaker at grounding and tool loops (ds-mcp-tim cells 24, 30); "privacy is an architecture property, not a label" (aipm-local-llm-tim 01:42-48), so logs and backups are controlled too.
- Embeddings and vector index are named by requirement, so the architecture doesn't depend on the exact product (ds-rag-pipeline-tim cells 23-26: same model for chunks and queries; Qdrant runs in process).
- Trade-off we accept: two model paths to test, and a slower demo in local mode (measure per aipm-local-llm-tim notebook 04).

**⑤ [Data and memory](05-data-and-memory.md)**
- SQLite (selected 17 Dec): one file on the demo computer, no server to run; the same tables can move to Postgres via `DATABASE_URL` if our own server needs it later.
- Thread + structured memory: follow-ups work, and long-term knowledge is visible and correctable; "conversation is not automatically memory" (aipm-ai-architecture-tim 02:51-64; ds-mcp-tim notebook 3: summarise older messages; ds-ai-agent-tim notebook 3: memory tied to a thread).
- Beat free-text long-term memory: it would store health facts nobody chose to save (data minimisation for special-category data).
- Trade-off we accept: one more service, and preferences change only through explicit actions.

**⑥ [Safety layer](06-safety.md)**
- Keyword rules catch the obvious with certainty; the label adds paraphrases. "Either" logic gives the best chance of 100% stop recall (G1); v2's own patterns already miss "trying for a baby".
- Beat classifier-only: model failures must end safe; "a system prompt is an instruction, not an authorization boundary" (aipm-ai-architecture-tim 03:58). Layered guardrails at interface, application, tool contract and output (03:61-69); user input treated as hostile (03:75-77).
- One module for live and evaluation, so SB-029 tests exactly what runs.
- Trade-off we accept: more false alarms, tuned in evaluation (SB-029); safety label shares the router call (faster, but not fully independent; keyword rules stay independent).

**⑦ [Dish scan](07-dish-scan.md)**
- The only option that recognises German dishes and gives ingredients, which F18 needs (v2: Käsespätzle example); a fixed food classifier (~100 classes) misses German food, and typing alone is not a scan.
- Same `AI_MODE` switch as the chat; schema-checked JSON with an `unsure` option (ds-ai-agent-tim notebook 5; "validation errors are expected application states", aipm-local-llm-tim notebook 05). Vision is outside the course sources.
- Levels by composition keep F18's "no portion estimates" (pre-MVP v1 review decisions); thresholds to confirm in SB-020.
- The agent loop lets the LLM react to "not found", e.g. with another name for the food. It picks the tools, code computes the levels, so a wrong model answer can't invent a level.
- Trade-off we accept: each loop step is another LLM call, so the scan is slower than fixed code steps; local vision may be weak and slow; worst case, the scan uses the API model even in local mode.
