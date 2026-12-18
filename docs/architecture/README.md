# PCOS coach: MVP architecture overview

**Status: DRAFT for review, not approved.** Story [SB-009](https://github.com/Dhanyacode12/adaptive-health-coach/issues/9) · Owner: Tim · Reviewers: Dhanya, Irem, then our AI architect · 16 Dec 2026
**Visual version with animated flows:** [web page](https://claude.ai/artifact/8ja2JBsu8Y9cAeGR7gCDQa) (private until shared; source: [overview-page.html](overview-page.html))

> **In one sentence:** we turn the reviewed clickable prototype ([v2](../../prototype/pcos-coach-prototype-v2.html)) into a working phone app whose chat coach answers only from medical guidelines with a citation, changes the plan through checked tools, and stops safely in risky cases.

**Context.** A phone web app that coaches women with PCOS on food and movement: chat coach, weekly meal and movement plan, cycle tracker, dish scan. Capstone MVP, 3 people, ~45 person-days, **fictional personas only** (Lena, Anna), **English only** for now. Midterm Fri 8 Jan 2027, presentation **Fri 22 Jan 2027**.

## The big picture

```mermaid
flowchart LR
  WEB["① Phone web app<br/>prototype v2 screens"]
  API["① Backend<br/>FastAPI"]
  SAFE["⑥ Safety guard<br/>rules in code"]
  RAG["② Routed RAG<br/>guideline search + citation"]
  MCP["③ MCP server<br/>plan + scan tools"]
  LLM["④ AI model<br/>local or Groq (demo)"]
  DB[("⑤ SQLite<br/>profile, plan, logs")]
  SCAN["⑦ Dish scan<br/>vision + tool loop"]
  WEB --> API
  API <--> SAFE
  API --> RAG
  API --> MCP
  API --> SCAN
  RAG -.-> LLM
  MCP -.-> LLM
  SCAN -.-> LLM
  SCAN --> MCP
  MCP --> DB
  API --> DB
  classDef s1 fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef s2 fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
  classDef s3 fill:#ffedd5,stroke:#ea580c,color:#7c2d12
  classDef s4 fill:#ccfbf1,stroke:#0d9488,color:#134e4a,stroke-dasharray:5 5
  classDef s5 fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef s6 fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  classDef s7 fill:#fce7f3,stroke:#db2777,color:#831843
  class WEB,API s1
  class RAG s2
  class MCP s3
  class LLM s4
  class DB s5
  class SAFE s6
  class SCAN s7
```
*Every request goes through the backend; the AI model works only inside steps that code opens for it. Dashed = exact model still to be chosen (SB-035).*

**In plain words, like a small restaurant:** the phone app is the **dining room**, the backend the **kitchen**, the AI model the **cook**, the guideline library the **recipe book**, the safety guard the **head chef** who checks every order and every plate, the tools the **kitchen assistants**, and the database the **pantry and notebook**.

## The 7 segments and our provisional decisions

| # | Segment | In plain words | Provisional decision | Status |
|---|---|---|---|---|
| ① | [App and hosting](01-app-and-hosting.md) | Dining room + kitchen | Prototype v2 HTML as a thin web app + one **FastAPI** backend; **capstone:** on our computer, shown in a phone preview; **later:** a real phone connected to our own local server | ✅ decided 17 Dec |
| ② | [AI pipeline](02-ai-pipeline.md) | How an order is handled | **Routed RAG:** safety check → LLM router → guideline search with a "no source found" threshold → output check; every health claim cited | ✅ proposed |
| ③ | [Tools and MCP](03-tools-and-mcp.md) | Kitchen assistants | Plan tools (`swap_meal`, `adapt_meal`, `adapt_workout`) and read-only scan tools (`get_nutrients`, `compute_levels`) on an **MCP server**; the LLM calls them in an **agent loop**, max 5 checked calls | ✅ proposed |
| ④ | [Models](04-models.md) | The cook | **Local LLM** (Ollama) plus the **Groq API** for the demo, fictional data only; one switch. **Later:** EU-only services. First models selected: [tool options](tool-options.md) | ⏳ pending [SB-035](https://github.com/Dhanyacode12/adaptive-health-coach/issues/40) |
| ⑤ | [Data and memory](05-data-and-memory.md) | Pantry and notebook | **SQLite** on our computer (selected 17 Dec); memory = recent chat + visible profile/preferences; safety stops and scans **never stored** | ✅ proposed |
| ⑥ | [Safety](06-safety.md) | Head chef | **Layered:** keyword rules + LLM safety label (stop if either fires) + output and plan checks, all in code | ✅ proposed (rule content: [SB-011](https://github.com/Dhanyacode12/adaptive-health-coach/issues/11)) |
| ⑦ | [Dish scan](07-dish-scan.md) | Tasting a plate | **Vision model** names the dish, Lena confirms, then the LLM calls the scan tools in an **agent loop**; code computes *plenty / some / a little*; nothing saved | ✅ proposed |

> [!NOTE]
> **Tested in practice:** pre-MVP v3 runs this architecture end to end on a laptop. What it proved and what is still to prove: [proof-v3.md](proof-v3.md).

## Still open

> [!IMPORTANT]
> - **Models** (LLM, vision, embeddings, vector index): [SB-035 #40](https://github.com/Dhanyacode12/adaptive-health-coach/issues/40), decide by **Thu 31 Dec** (Tim, Irem, Dhanya). Free candidates: [tool options](tool-options.md).
> - **Rule content** (stop cases, plan rules, allowed adjustments): [SB-011 #11](https://github.com/Dhanyacode12/adaptive-health-coach/issues/11), by **Thu 31 Dec**.
> - **Price data** for the shopping budget: no issue yet → [suggested follow-ups](follow-up-issues.md).

> [!WARNING]
> **Effort:** MCP server, laptop setup and the dish scan add about **9.5 person-days** on top of the plan. The team decides at S2 planning (Mon 28 Dec) what to simplify.

## Questions for you

1. Is a **local open-weight model** realistic for grounded answers **and** an MCP tool loop, or should the EU API be the default and local only a showcase?
2. Is it OK to put the **safety label inside the router call**, or should safety classification be its own step?
3. **MCP with a single client:** worth it as a showcase, or risk without value?
4. How would you set and validate the **"no source found" threshold** for a few thousand guideline chunks?
5. What's missing in our **trust boundaries and telemetry** (no message text in traces) for health data in `api` mode?
6. Which of the **[free tool options](tool-options.md)** would you pick or rule out?

---

**More detail:** [tool options](tool-options.md) · [appendix](appendix-details.md) (feature table, components, trust boundaries, options considered, all decisions, risks) · [suggested follow-up issues](follow-up-issues.md) · [mock database](mock-db/)
