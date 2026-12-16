# ① App and hosting

**What it does for Lena:** she uses the screens she already knows from prototype v2 on her phone; behind them, one backend does the real work.

```mermaid
flowchart TB
  subgraph L["Laptop setup · docker compose up"]
    L1["web + api"] --> L2["MCP server"]
    L1 --> L3[("Postgres")]
    L2 --> L3
    L1 --> L4["Ollama<br/>local model"]
  end
  subgraph C["EU cloud setup · provider open"]
    C1["web + api"] --> C2["MCP server"]
    C1 --> C3[("managed Postgres, EU")]
    C2 --> C3
    C1 --> C4["EU API model"]
  end
  CFG["config: AI_MODE = local | api"] -.-> L1
  CFG -.-> C1
  classDef s1 fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef s4 fill:#ccfbf1,stroke:#0d9488,color:#134e4a,stroke-dasharray:5 5
  class L1,C1 s1
  class L4,C4 s4
```
*Same containers in both setups; only the config and where the model runs differ.*

**How it works**
- Prototype v2's HTML becomes the **web app**: mock data and keyword replies are replaced by API calls. It holds **no logic**.
- One **FastAPI** backend in Python runs everything: e.g. `POST /chat`, `GET /plan/week`, `POST /checkin`, `POST /scan`, `POST /persona/{id}/reset`.
- Two settings, independent of each other: **where it runs** (laptop or EU cloud) and **which model answers** (`AI_MODE=local` or `api`).
- Facilitator controls (Lena/Anna, baseline/improved) sit in a hidden panel.

| Runs on | `AI_MODE` | Use |
|---|---|---|
| Laptop | `local` | Showcase: nothing leaves the laptop |
| Laptop | `api` | Local model too slow or fails a test |
| EU cloud | `api` | Always-on link for anyone to try |

> [!TIP]
> **Decision (provisional):** v2 HTML as a thin web app + one FastAPI backend; laptop and EU cloud setups, chosen equally; `AI_MODE` switch.

**Why**
- The reviewed prototype becomes the product; time goes into the AI logic, not into rebuilding 8 screens.
- A phone chat app fits a web frontend better than Streamlit's dashboard layout (course: AI architecture, reference flow).
- All logic in Python: the team writes JavaScript only with Claude Code, so the frontend stays thin and is tested through the API.

> [!NOTE]
> **Open:** EU hosting provider (no issue yet, by Fri 8 Jan) · Streamlit issues [SB-022 #23](https://github.com/Dhanyacode12/adaptive-health-coach/issues/23) and [SB-028 #29](https://github.com/Dhanyacode12/adaptive-health-coach/issues/29) need a new scope (by Mon 28 Dec).

---
[← Overview](README.md) · [② AI pipeline →](02-ai-pipeline.md)
