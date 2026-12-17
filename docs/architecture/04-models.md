# ④ Models: local first, EU API as fallback

**What it does for Lena:** the coach can run entirely on a laptop, so nothing she writes leaves the machine; a European AI service steps in when needed.

```mermaid
flowchart LR
  B["Backend"] --> SW{"AI_MODE"}
  SW -- local --> OL["Open-weight model<br/>via Ollama, on the laptop"]
  SW -- api --> EU["EU API model<br/>no training on inputs"]
  B --> EM["Embedding model<br/>local, English"]
  EM --> VI[("Vector index<br/>guideline chunks")]
  classDef s4 fill:#ccfbf1,stroke:#0d9488,color:#134e4a,stroke-dasharray:5 5
  classDef s1 fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  class SW,OL,EU,EM,VI s4
  class B s1
```
*Dashed = the exact product is chosen in SB-035. The architecture depends only on the requirements below, not on a brand.*

**How it works**
- **LLM (+ vision for the dish scan):** a local open-weight model is the main demo model **if it passes the SB-035 tests**; an EU API model is the fallback and benchmark. Switching is one config line.
- **Embedding model:** one model for chunks and questions; English (the app is English only for now); runs locally.
- **Vector index:** a few thousand chunks with source and page; similarity scores for the threshold; runs on the laptop and in the cloud with little ops work.

**What SB-035 must confirm:** stays on source and refuses when it should · valid MCP tool calls in a loop · the SB-003 test questions (7 to answer, 3 to refuse) · fast enough on the demo laptop · EU data terms for the API · dish photo → valid JSON · cost per chat turn.

> [!TIP]
> **Decision (provisional):** hybrid LLM, local first, EU API fallback, one switch. Embedding model and vector index: requirements fixed, product chosen in SB-035.

**Why**
- A local model is the strongest privacy story and a course showcase (course: local LLMs).
- The API fallback protects answer quality and tool calling, where small local models are weaker (course: MCP).
- Naming components by requirement keeps the design stable whatever SB-035 picks (course: RAG pipeline).

> [!NOTE]
> **Open:** exact LLM, vision model, embedding model and vector index → [SB-035 #40](https://github.com/Dhanyacode12/adaptive-health-coach/issues/40), decide by **Thu 31 Dec** (Tim, Irem, Dhanya). Free candidates: [tool options](tool-options.md). Pros/cons: [appendix](appendix-details.md#options-considered).

---
[← ③ Tools and MCP](03-tools-and-mcp.md) · [Overview](README.md) · [⑤ Data and memory →](05-data-and-memory.md)
