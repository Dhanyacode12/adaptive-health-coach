# Suggested follow-up issues for the MVP architecture

> **Suggestions. Created on the board after the architecture draft is approved.**
> Source: [architecture overview](README.md) (SB-009). Format: [working agreement](../project-management/working-agreement.md#definition-of-ready). `SB-new-n` numbers are replaced with real issue numbers when created.

**Effort check:** the new issues below add about **9.5 pd** (without the EU cloud setup, which moved to after the capstone). Together with the existing plan (~45 committable pd), S3–S4 are over capacity. At S2 planning, decide what to cut first (proposal: Should features activity, shopping and progress keep their v2 look with seed data).

## A. Existing issues: suggested scope changes

| Issue | Today | Suggested change |
|---|---|---|
| [#40 SB-035](https://github.com/Dhanyacode12/adaptive-health-coach/issues/40) Spike: test LLMs, embedding model and vector database | Compare API vs. open-weight LLMs, vector DBs, one embedding model | Add: **local (Ollama) vs. Groq API** under the `AI_MODE` switch; tool calls **over MCP in a loop**; the SB-003 test questions (English only); speed on the demo laptop; **vision model** on a small dish-photo set. **Assign an owner; decide by Thu 31 Dec.** ([04 Models](04-models.md)) |
| [#23 SB-022](https://github.com/Dhanyacode12/adaptive-health-coach/issues/23) Streamlit skeleton | Streamlit skeleton for the midterm | Rename: **"Web app skeleton: prototype v2 wired to the backend"**: split v2 into `index.html` + `app.js`, call `GET /plan/week` and a stub `POST /chat`, loading and error states. (4.1) |
| [#29 SB-028](https://github.com/Dhanyacode12/adaptive-health-coach/issues/29) Streamlit demo: all screens | All screens in Streamlit | Rename: **"Web app: all v2 screens on the real API for Lena and Anna"**, plus the facilitator panel (persona switch, baseline/improved toggle). (4.1) |
| [#26 SB-025](https://github.com/Dhanyacode12/adaptive-health-coach/issues/26) Guideline retrieval index + grounded chat coach | Retrieval index + grounded chat | Add: **routed RAG**: router call with intent + safety label (schema), "no source found" threshold in code, citations; **thread memory** (last messages + summary, expiry). (4.2, 4.5) |
| [#27 SB-026](https://github.com/Dhanyacode12/adaptive-health-coach/issues/27) Weekly plan assembly + swap + "Why this?" | Plan, swap, why | Swap via the MCP tool `swap_meal`; store `match_score`, `why`, `citation` per plan item. (4.3) |
| [#28 SB-027](https://github.com/Dhanyacode12/adaptive-health-coach/issues/28) Period/symptom tracker + weekly check-in agent | Tracker + check-in agent | Check-in agent = the **agent loop over MCP**, choosing only rule-defined adjustments; logs as plain API endpoints. (4.3) |
| [#18 SB-017](https://github.com/Dhanyacode12/adaptive-health-coach/issues/18) Deterministic rule layer + unit tests | Rule layer | One module `src/safety` used by backend, MCP server and evaluation: keyword rules, output checks, plan rules. (4.6) |
| [#21 SB-020](https://github.com/Dhanyacode12/adaptive-health-coach/issues/21) Nutrient mapping USDA/OFF | Mapping + tolerance | Use BLS 4.0 next to USDA/OFF (German foods, fibre). Add: **level thresholds by composition** (plenty / some / a little) for the dish scan. (4.7) |
| [#19 SB-018](https://github.com/Dhanyacode12/adaptive-health-coach/issues/19) Evaluation harness | Same cases for v1 and v2 | Add: per-step checks from `trace` (router accuracy, retrieval hits, valid tool calls, stop recall); runs in both `AI_MODE`s. (4.2, 4.5) |
| [#38 SB-033](https://github.com/Dhanyacode12/adaptive-health-coach/issues/38) Implement the MVP architecture (epic) | Epic | Link the new issues below as children. |

## B. New issues

Ordered by sprint and dependency.

### [SB-new-1] Decide Anna's profile details
- **Type:** Task · **Estimate:** 0.25 pd · **Sprint:** S2 · **Depends on:** — · **Ref:** [appendix: decisions needed](appendix-details.md#decisions-needed-soon), [mock-db/seed.sql](mock-db/seed.sql)
- **Story:** As the team, we fix Anna's allergy, budget, goals and cooking time, so that the seed data and the demo don't rely on assumptions.
- **Acceptance criteria:**
  - [ ] Values agreed and written into `docs/architecture/mock-db/seed.sql` (no `ASSUMPTION` markers left)
  - [ ] Consistent with the persona description in the discovery documents

### [SB-new-2] Backend skeleton with `AI_MODE` switch and laptop setup
- **Type:** Enabler · **Estimate:** 2 pd · **Sprint:** S3 · **Depends on:** SB-035 (model names; can start with placeholders) · **Ref:** [01 App and hosting](01-app-and-hosting.md), [04 Models](04-models.md)
- **Story:** As the build team, we have a FastAPI backend that starts with one command on a laptop, so that every feature can be built and demoed on the same base.
- **Acceptance criteria:**
  - [ ] `docker compose up` starts web + api, Postgres and Ollama; the app opens in a phone browser on the same Wi-Fi
  - [ ] `AI_MODE=local|api` switches the LLM without code changes (provider-switch pattern from `llm_config.py`)
  - [ ] Schema and seed from `docs/architecture/mock-db/` load on start; `POST /persona/{id}/reset` restores a persona
  - [ ] Secrets only in environment variables; `.env.example` updated

### [SB-new-3] Traces and safety events without text
- **Type:** Enabler · **Estimate:** 1 pd · **Sprint:** S3 · **Depends on:** SB-new-2 · **Ref:** [05 Data and memory](05-data-and-memory.md)
- **Story:** As the evaluation owner, I get a trace per request with IDs and numbers only, so that we can evaluate every step without storing health text.
- **Acceptance criteria:**
  - [ ] Every `/chat` request writes a `trace` row (route, chunk IDs and scores, model, prompt version, tool calls, checks, latency)
  - [ ] A test confirms no message text is written to `trace` or `safety_event`
  - [ ] Safety-stop turns are not written to `chat_message`

### [SB-new-4] MCP server with plan tools
> **Built in pre-MVP v3.** The remaining part, the transaction boundary from the expert review, is [#64 SB-042](https://github.com/Dhanyacode12/adaptive-health-coach/issues/64).

- **Type:** Story · **Estimate:** 2 pd · **Sprint:** S4 · **Depends on:** SB-new-2, SB-017 · **Ref:** [03 Tools and MCP](03-tools-and-mcp.md)
- **Story:** As the coach, I can change Lena's plan through `swap_meal`, `adapt_meal` and `adapt_workout` on an MCP server, so that plan changes are separate, checked tools.
- **Acceptance criteria:**
  - [ ] FastMCP server (streamable HTTP) with the three tools; reachable only from the backend, with a token
  - [ ] Each tool re-checks plan rules via `src/safety` and returns "blocked + reason" when a rule fails
  - [ ] Each tool writes a `plan_change` row with what, why and trigger
  - [ ] Tools tested directly, without an LLM (ds-ai-agent-tim notebook 7: "test tools directly before adding them to an agent")

### [SB-new-5] Agent loop over MCP in the backend
> **Built in pre-MVP v3.** Remaining part: [#64 SB-042](https://github.com/Dhanyacode12/adaptive-health-coach/issues/64).

- **Type:** Story · **Estimate:** 1.5 pd · **Sprint:** S4 · **Depends on:** SB-new-4, SB-025 · **Ref:** [03 Tools and MCP](03-tools-and-mcp.md)
- **Story:** As Lena, when I write "I'm tired and don't like salmon", the coach adapts my plan in one turn and explains why with a source.
- **Acceptance criteria:**
  - [ ] In the chat, the loop runs only for intent `plan_change` (the dish scan reuses it, SB-new-6); at most 5 tool calls; malformed calls go back to the LLM as errors
  - [ ] The backend checks the allowed tool and arguments before every MCP call
  - [ ] After the loop, RAG explains the change with a citation; output checks pass
  - [ ] Works in `AI_MODE=local` and `api` on 5 test messages

### [SB-new-6] Dish scan: vision call, confirm step, agent loop, tip
> **Created as [#65 SB-043](https://github.com/Dhanyacode12/adaptive-health-coach/issues/65)** (the agent loop part; the rest is in pre-MVP v3).

- **Type:** Story · **Estimate:** 2 pd (set before the agent loop was added; re-check at S2 planning) · **Sprint:** S4 · **Depends on:** SB-new-2, SB-new-4, SB-new-5, SB-020, SB-035 (vision model) · **Ref:** [07 Dish scan](07-dish-scan.md)
- **Story:** As Lena, I photograph my dish, confirm or correct what the coach recognised, and see how balanced it is plus one tip, without anything being saved.
- **Acceptance criteria:**
  - [ ] Vision call via `AI_MODE` returns schema-checked JSON `{dish, ingredients, confidence, unsure}`
  - [ ] Unsure or not food → "type it instead" search over the recipe table
  - [ ] After Lena confirms, the LLM calls `get_nutrients` and `compute_levels` on the MCP server in a loop; at most 5 calls, each checked by the backend
  - [ ] "Not found" goes back to the LLM, which can try another name; if the loop ends without a result, no levels are shown
  - [ ] Levels (plenty / some / a little) computed in code by composition, never by the LLM; no grams, calories or portions shown
  - [ ] One tip with a citation passes the output checks; nothing about the scan is stored (test)

### [SB-new-7] EU cloud setup – later, not in the capstone
> **Moved out on 17 Dec 2026:** the capstone demo runs on our computer. The outlook is a real phone connected to our own local server ([decision](01-app-and-hosting.md)).

- **Type:** Task · **Estimate:** 1.5 pd · **Sprint:** S4 · **Depends on:** SB-new-2 · **Ref:** [01 App and hosting](01-app-and-hosting.md), [appendix: decisions needed](appendix-details.md#decisions-needed-soon)
- **Story:** As the team, we have an always-on link in an EU region, so that reviewers and the jury can try the app without the laptop.
- **Acceptance criteria:**
  - [ ] Hosting provider chosen (EU region, managed Postgres) with a one-line reason; decided by Fri 8 Jan
  - [ ] Same containers deployed with `AI_MODE=api`; secrets in the provider's secret store
  - [ ] Demo personas seeded; reset works

### [SB-new-8] Price data for the shopping budget
- **Type:** Spike · **Estimate:** 0.5 pd · **Sprint:** S4 · **Depends on:** — · **Ref:** [appendix: decisions needed](appendix-details.md#decisions-needed-soon)
- **Story:** As the team, we decide how the Shopping screen handles the budget, so that it doesn't show numbers without a data source.
- **Acceptance criteria:**
  - [ ] Decision: sample price list, real source, or no euro display (budget stays a recipe filter)
  - [ ] Shopping and Progress show the same budget (v2 shows €50 vs. €60)

### [SB-new-9] Prototype text fixes from the architecture review
- **Type:** Task · **Estimate:** 0.25 pd · **Sprint:** S3 · **Depends on:** — · **Ref:** [appendix: conflicts](appendix-details.md#conflicts-with-the-discovery-documents)
- **Story:** As a reviewer, I see a prototype that matches the decided scope, so that the next review round doesn't comment on outdated text.
- **Acceptance criteria:**
  - [ ] "Photo recognition is on the roadmap, not in the capstone" replaced (the dish scan is in the MVP)
  - [ ] Budget shown consistently, per SB-new-8
  - [ ] Handled through the [prototype review loop](../../prototype/feedback/README.md) (comment or decision row)
