# ① App and hosting

**What it does for Lena:** she uses the screens she already knows from prototype v2 on her phone; behind them, one backend does the real work.

> [!IMPORTANT]
> **Decision: demo setup and privacy path** (17 Dec 2026, after our senior architect's recommendation)
>
> **Capstone presentation**
> - The app runs on our computer with a **local LLM**.
> - We show it in a **phone preview** on the computer, not on a real phone.
> - We also use the **Groq API** for the demo. Groq is a US service, so only with fictional data.
>
> **Outlook** (shown at the end of the presentation)
> - The app runs on a **real phone**, connected to **our own local server**. The backend and the LLM run there, so health data stays with us.
> - Any outside service we use must **run in the EU**.

```mermaid
flowchart TB
  subgraph F["Outlook · after the capstone"]
    F1["Real phone"] --> F2["Our own local server:<br/>backend, database, local LLM"]
    F2 -.-> F3["Outside services<br/>EU only"]
  end
  subgraph N["Capstone demo · our computer"]
    N1["Phone preview"] --> N2["web + api"]
    N2 --> N3["MCP server"]
    N2 --> N4[("Database")]
    N3 --> N4
    N2 --> N5["Local LLM<br/>via Ollama"]
    N2 -.-> N6["Groq API, US<br/>fictional data only"]
  end
  classDef s1 fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef s4 fill:#ccfbf1,stroke:#0d9488,color:#134e4a,stroke-dasharray:5 5
  class N1,N2,F1,F2 s1
  class N5,N6,F3 s4
```
*The app code stays the same; only where it runs and which services it may use change.*

**How it works**
- Prototype v2's HTML becomes the **web app**: mock data and keyword replies are replaced by API calls. It holds **no logic**.
- One **FastAPI** backend in Python runs everything: e.g. `POST /chat`, `GET /plan/week`, `POST /checkin`, `POST /scan`, `POST /persona/{id}/reset`.
- Two settings, independent of each other: **where it runs** (our computer now, our own server later) and **which model answers** (`AI_MODE=local` or `api`).
- Facilitator controls (Lena/Anna, baseline/improved) sit in a hidden panel.

| Runs on | `AI_MODE` | Use |
|---|---|---|
| Our computer | `local` | Capstone demo with the local LLM |
| Our computer | `api` | Capstone demo with Groq, fictional data only |
| Our own local server | `local` | Outlook: used from a real phone |

**Phone preview today:** the browser's device view (Chrome: developer tools → phone icon). The app has no preview button of its own yet.

> [!TIP]
> **App shape (provisional):** v2 HTML as a thin web app + one FastAPI backend, with the `AI_MODE` switch.

**Why**
- The reviewed prototype becomes the product; time goes into the AI logic, not into rebuilding 8 screens.
- A phone chat app fits a web frontend better than Streamlit's dashboard layout (course: AI architecture, reference flow).
- All logic in Python: the team writes JavaScript only with Claude Code, so the frontend stays thin and is tested through the API.

> [!NOTE]
> **Open:** Streamlit issues [SB-022 #23](https://github.com/Dhanyacode12/adaptive-health-coach/issues/23) and [SB-028 #29](https://github.com/Dhanyacode12/adaptive-health-coach/issues/29) need a new scope (by Mon 28 Dec).

---
[← Overview](README.md) · [② AI pipeline →](02-ai-pipeline.md)
