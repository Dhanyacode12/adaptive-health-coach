# ③ Tools and MCP: agent loop over an MCP server

**What it does for Lena:** when she says *"I have sugar cravings"* or *"I don't like salmon"*, the coach changes her plan and tells her what changed and why.

```mermaid
flowchart LR
  M["Plan-change<br/>message"] --> L["LLM proposes<br/>a tool call"]
  L --> C{"Backend check<br/>allowed tool, valid args,<br/>max 5 calls"}
  C -- no --> L
  C -- yes --> T["MCP server<br/>runs the tool"]
  T --> P{"⑥ Plan rules<br/>allergy, calorie floor"}
  P -- "blocked + reason" --> L
  P -- "new plan item" --> L
  L -- done --> E["② RAG explains why<br/>with citation"]
  E --> A["Answer +<br/>change log"]
  classDef s3 fill:#ffedd5,stroke:#ea580c,color:#7c2d12
  classDef s6 fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  classDef s2 fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
  class L,C,T,A s3
  class P s6
  class E s2
```
*The loop may take several steps (try a swap → "blocked: nuts" → try another), but every step is checked and the loop stops after 5 tool calls.*

**How it works**
- Three plan tools run on a separate **MCP server**:

  | Tool | Example |
  |---|---|
  | `swap_meal(day, slot)` | "I don't like salmon" → next-best recipe that passes the rules |
  | `adapt_meal(day, slot, adjustment)` | Cravings → breakfast `more_protein` |
  | `adapt_workout(day, level)` | Cramps → today's workout `gentler` |

- The **dish scan** uses the same server and loop with two **read-only** tools, `get_nutrients` and `compute_levels`; they change nothing in the plan and save nothing ([⑦ Dish scan](07-dish-scan.md)).
- The backend checks every proposed call before it reaches the MCP server; the plan rules are checked again inside the plan tools.
- After the **weekly check-in**, the same loop runs, but the LLM may only pick **rule-defined adjustments**.
- Logs (cycle, symptoms, activity) are plain API endpoints, not tools. Retrieval stays a code step, not a tool.

> [!TIP]
> **Decision (provisional):** plan tools and dish scan tools on an MCP server, built in the MVP as a showcase; the LLM calls them in an agent loop, max 5 checked calls.

**Why**
- Shows a core course technique: tools run as a separate server, cleanly apart from the reasoning (course: MCP, AI agents).
- The loop lets the coach react to a blocked swap within one turn; cap and checks follow "model proposes → policy check → system executes" (course: AI architecture).
- Accepted trade-off: an extra service (~2 pd) and a slower, less predictable turn than a single step; small local models are weaker at tool loops, so `AI_MODE=api` is the fallback.

> [!NOTE]
> **Open:** final list of allowed adjustments in [SB-011 #11](https://github.com/Dhanyacode12/adaptive-health-coach/issues/11) (by Thu 31 Dec).

---
[← ② AI pipeline](02-ai-pipeline.md) · [Overview](README.md) · [④ Models →](04-models.md)
