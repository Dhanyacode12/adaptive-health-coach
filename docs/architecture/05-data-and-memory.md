# ⑤ Data and memory

**What it does for Lena:** the app remembers her profile, plan and logs, and the last few chat messages, but nothing she didn't choose to share or can't see.

```mermaid
flowchart LR
  subgraph Stored["Stored · SQLite, fictional data"]
    P["Profile and<br/>preferences"]
    PL["Plan and<br/>change log"]
    LG["Cycle, symptom,<br/>activity logs, check-ins"]
    CH["Recent chat"]
    EV["Safety events<br/>no text"]
    TR["Traces<br/>IDs and numbers"]
  end
  subgraph Never["Never stored"]
    SC["Dish photo<br/>and scan result"]
    ST["Safety-stop<br/>conversations"]
  end
  classDef s5 fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef never fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-dasharray:3 3
  class P,PL,LG,CH,EV,TR s5
  class SC,ST never
```
*Health text is stored only where Lena can see it. Safety stops and scans leave no text; traces hold IDs and numbers only.*

**How it works**
- **SQLite** on our computer (selected 17 Dec 2026): one file, no database server, enough for one demo laptop. The same tables could move to Postgres later via `DATABASE_URL`, e.g. for our own server.
- **Short-term memory:** the coach sees the last ~6–10 messages; older ones are summarised; threads expire.
- **Long-term memory** is only structured and visible: profile, preferences (e.g. "dislikes salmon", saved by a swap), logs, change log.
- **"Delete all my data"** = reset persona.
- **Mock database:** 22 tables with Lena and Anna as sample data → [mock-db/](mock-db/).

> [!TIP]
> **Decision (17 Dec 2026, from the expert review):** SQLite; chat-thread memory + structured long-term memory; safety stops and scans never stored; traces without message text.

**Why**
- The capstone runs on one computer, so a database server adds work without benefit; SQLite already runs pre-MVP v3. Trade-off: weaker with many parallel writes (e.g. parallel evaluation runs), so evaluation runs one at a time.
- "Conversation is not automatically memory": long-term knowledge stays visible and correctable (course: AI architecture, MCP).
- Free-text memory would store health facts nobody chose to save; minimal data for special-category health data.

> [!NOTE]
> **Open:** Anna's allergy, budget and goals are marked assumptions (team, by Mon 4 Jan) · price data for the shopping budget (no issue yet, by Fri 15 Jan).

---
[← ④ Models](04-models.md) · [Overview](README.md) · [⑥ Safety →](06-safety.md)
