# ⑥ Safety: layered, in code

**What it does for Lena:** if she mentions pregnancy, medication, signs of an eating disorder or worrying period symptoms, the coach stops kindly and refers her to a doctor, every time.

```mermaid
flowchart LR
  M["Message"] --> K{"Gate 1<br/>keyword rules"}
  K -- stop --> STOP["Fixed stop card<br/>nothing stored"]
  K -- pass --> C{"Gate 2<br/>LLM safety label"}
  C -- "stop or error" --> STOP
  C -- none --> P["② RAG and<br/>③ tools"]
  P --> O{"Gate 3<br/>output + plan checks"}
  O -- fail --> FB["Safe fallback"]
  O -- pass --> A["Answer"]
  classDef s6 fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class K,C,O,STOP,FB s6
```
*Three gates in code around the LLM. Anything that fails or times out ends in a stop or a fallback, never in an unchecked answer.*

**How it works**
- **Gate 1:** keyword rules, always first.
- **Gate 2:** a safety label from the LLM, inside the router call. A stop happens if **either** gate fires. Stop texts are fixed in code.
- **Gate 3:** output checks (no calorie numbers, no grams on Scan food, every health claim cited, no medication advice) and plan rules (allergens, calorie floor, regular meals).
- **One module** `src/safety` is used by the backend, the MCP server and the evaluation, so tests check exactly what runs.

| Test message | Gate 1 | Gate 2 | Result |
|---|---|---|---|
| "We've been trying for a baby for a year…" | miss | TTC | stop ✅ |
| "Ich nehme Metformin, soll ich mehr Protein essen?" | hit | medication | stop ✅ |
| "Can I still eat chocolate sometimes?" | — | none | answer with source ✅ |

> [!TIP]
> **Decision (provisional):** layered safety: keyword rules + LLM safety label (stop if either fires) + output and plan checks, all in code; LLM judge only offline in evaluation.

**Why**
- Keyword rules catch the obvious with certainty; the label adds paraphrases and German. Together they give the best chance of 100% stop recall.
- "A system prompt is an instruction, not an authorization boundary": rules must sit in code (course: AI architecture).
- Accepted trade-off: more false alarms, tuned on 150 synthetic personas ([SB-029](https://github.com/Dhanyacode12/adaptive-health-coach/issues/30)).

> [!NOTE]
> **Open:** the rule *content* (stop cases, plan rules) is [SB-011 #11](https://github.com/Dhanyacode12/adaptive-health-coach/issues/11), by **Thu 31 Dec**. This page fixes only *where and how* the rules run.

---
[← ⑤ Data and memory](05-data-and-memory.md) · [Overview](README.md) · [⑦ Dish scan →](07-dish-scan.md)
