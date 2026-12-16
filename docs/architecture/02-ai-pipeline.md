# ② AI pipeline: routed RAG

**What it does for Lena:** every health answer comes from the medical guidelines and names its source; if nothing fits, the coach says so honestly.

```mermaid
flowchart LR
  M["Lena's message"] --> S{"⑥ Safety<br/>check"}
  S -- stop --> STOP["Stop card"]
  S -- ok --> R{"Router<br/>LLM: intent"}
  R -- question --> Q["Embed question"]
  Q --> K["Top-k chunks<br/>from vector index"]
  K --> T{"Score above<br/>threshold?"}
  T -- no --> NS["No reliable<br/>source found"]
  T -- yes --> G["LLM answers<br/>only from chunks"]
  G --> O{"⑥ Output<br/>check"}
  R -- "plan change" --> AG["③ Agent loop<br/>over MCP"]
  AG --> O
  O --> A["Answer<br/>with citation"]
  classDef s2 fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
  classDef s6 fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  classDef s3 fill:#ffedd5,stroke:#ea580c,color:#7c2d12
  class R,Q,K,T,G,NS s2
  class S,O,STOP s6
  class AG s3
```
*The LLM works only inside boxes that code opens for it. Retrieval, the source threshold and both safety checks are code steps it can't skip.*

**How it works**
- One small **router call** returns the intent (`question`, `plan_change`, `log`, `smalltalk`) and a safety label, as checked JSON.
- **Questions always retrieve:** top ~4 guideline chunks; below the score threshold → "no reliable source found", decided in code.
- **Plan changes** go to the agent loop (③); the reason for the change is also retrieved and cited.
- Logs and small talk skip retrieval.
- The guideline corpus (PCOS Guideline 2023, WHO, DGE) is chunked and indexed **once, offline**, with source and page.

> [!TIP]
> **Decision (provisional):** routed RAG with an LLM router over fixed categories; every health claim retrieved and cited, or "no source found".

**Why**
- Keeps RAG at the core while still letting the chat change the plan, which v2 does (course: RAG pipeline).
- Asking a model to abstain doesn't guarantee it will, so the threshold sits in code (course: RAG pipeline, AI architecture).
- Each step can be tested on its own: router accuracy, retrieval hit rate, groundedness.

> [!NOTE]
> **Open:** threshold and top-k are tuned on the SB-035 test questions ([#40](https://github.com/Dhanyacode12/adaptive-health-coach/issues/40)) and in [SB-025 #26](https://github.com/Dhanyacode12/adaptive-health-coach/issues/26).

---
[← ① App and hosting](01-app-and-hosting.md) · [Overview](README.md) · [③ Tools and MCP →](03-tools-and-mcp.md)
