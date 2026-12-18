# ④ Models: local LLM, with Groq for the demo

**What it does for Lena:** the AI model runs on a machine we control. For the capstone demo we also use a cloud service, with fictional data only.

```mermaid
flowchart LR
  B["Backend"] --> SW{"AI_MODE"}
  SW -- local --> OL["Open-weight model<br/>via Ollama, on the laptop"]
  SW -- api --> EU["Groq API, US<br/>demo, fictional data only"]
  B --> EM["Embedding model<br/>local, English"]
  EM --> VI[("Vector index<br/>guideline chunks")]
  classDef s4 fill:#ccfbf1,stroke:#0d9488,color:#134e4a,stroke-dasharray:5 5
  classDef s1 fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  class SW,OL,EU,EM,VI s4
  class B s1
```
*Dashed = the final product choice follows the SB-035 tests. The architecture depends on the requirements below, not on a brand.*

**How it works**
- **LLM (+ vision for the dish scan):** a local open-weight model is the main demo model; Groq is the second option for the demo. A button in the Facilitator bar switches between them.
- **Selected to start with** ([tool options](tool-options.md)): `qwen3.5:4b` for answers and photos, `gpt-oss-20b` on Groq as router, `nomic-embed-text` for embeddings, Qdrant as vector index.
- **Router: selectable (decided 18 Dec 2026).** In local mode the router runs locally by default, so nothing leaves the computer. In the Facilitator bar it can be switched to `gpt-oss-20b` on Groq: faster and better safety labels, but then every message that passes the keyword rules goes to the US. Acceptable for fictional data, not for real users. The SB-039 comparison measures both.
- **Voice models (proposal, 18 Dec 2026, built in pre-MVP v3):** speech recognition with **Whisper** (MIT): `base` on the laptop in local mode, `whisper-large-v3-turbo` on Groq in cloud mode. Voice with **Kokoro** (Apache-2.0, 82M parameters), on the laptop in both modes; voice `af_heart` (female, soft and warm). Both wrap the normal chat pipeline, so every spoken answer passes the same safety gates. A speech-to-speech model would answer without them and is not planned. Details: [app/README.md](../../app/README.md#talk-to-ovelia-voice-coach-prototype).
- **Later:** all models on our own local server; any outside service must run in the EU ([decision](01-app-and-hosting.md)).
- **Embedding model:** one model for chunks and questions; English (the app is English only for now); runs locally.
- **Vector index:** a few thousand chunks with source and page; similarity scores for the threshold; runs on our computer and later on our server with little ops work.

**What SB-035 must confirm:** stays on source and refuses when it should · valid MCP tool calls in a loop · the SB-003 test questions (7 to answer, 3 to refuse) · fast enough on the demo laptop · dish photo → valid JSON · cost per chat turn.

> [!TIP]
> **Decision (17 Dec 2026):** local LLM plus the Groq API for the capstone demo, one switch. After the capstone: our own local server and EU-only services. Final model choice after the SB-035 tests.

**Why**
- A local model is the strongest privacy story and a course showcase (course: local LLMs).
- Groq protects the demo's answer quality and tool calling, where small local models are weaker (course: MCP).
- Naming components by requirement keeps the design stable whatever SB-035 picks (course: RAG pipeline).

> [!NOTE]
> **Open:** exact LLM, vision model, embedding model and vector index → [SB-035 #40](https://github.com/Dhanyacode12/adaptive-health-coach/issues/40), decide by **Thu 31 Dec** (Tim, Irem, Dhanya). Free candidates: [tool options](tool-options.md). Pros/cons: [appendix](appendix-details.md#options-considered).

---
[← ③ Tools and MCP](03-tools-and-mcp.md) · [Overview](README.md) · [⑤ Data and memory →](05-data-and-memory.md)
