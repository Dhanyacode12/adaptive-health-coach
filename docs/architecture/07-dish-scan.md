# ⑦ Dish scan

**What it does for Lena:** she photographs her dish and sees how balanced it is, with one tip for next time; no calories, no grams, nothing saved.

```mermaid
flowchart LR
  PH["Photo"] --> V["④ Vision model<br/>local or cloud"]
  V --> J{"Sure?"}
  J -- no --> TY["Type the dish<br/>instead"]
  J -- yes --> CF["Lena confirms<br/>or corrects"]
  TY --> CF
  CF --> L["④ LLM picks the next tool<br/>local or cloud"]
  L -- tool call --> C{"Backend check<br/>allowed tool, valid args,<br/>max 5 calls"}
  C -- no --> L
  C -- yes --> T["③ MCP tools (code)<br/>nutrients, levels"]
  T -- "result or not found" --> L
  L -- done --> TP["One tip<br/>LLM + RAG"]
  TP --> SH["Show result<br/>nothing saved"]
  classDef s3 fill:#ffedd5,stroke:#ea580c,color:#7c2d12
  classDef s7 fill:#fce7f3,stroke:#db2777,color:#831843
  class PH,V,J,TY,CF,L,TP,SH s7
  class C,T s3
```
*The model names the dish and picks the tools. Lena confirms, code computes the levels, nothing is stored.*

**How it works**
- The vision model returns checked JSON: dish, ingredients, confidence, or "unsure".
- If it's unsure or not food, Lena **types the dish** (search over the recipe table).
- After Lena confirms, the LLM works in an **agent loop with tool calling**, like the plan tools in [③](03-tools-and-mcp.md). It has two read-only tools on the same MCP server:

  | Tool | What it does | Example |
  |---|---|---|
  | `get_nutrients(food)` | Looks up a dish or ingredient in the nutrient data (USDA, Open Food Facts, and BLS 4.0 for German foods incl. fibre; see [data sources](../../data/README.md)); returns a match or "not found" | "red lentil dal" not found → the LLM tries "lentil curry" |
  | `compute_levels(foods)` | Computes **levels by composition** (e.g. fibre per 100 kcal) for the foods found, so no portion size is needed | Käsespätzle → vegetables a little, protein some, fat plenty |

- The backend checks every call: allowed tool, valid arguments, at most 5 calls.
- **Code computes the levels, not the LLM.** The LLM passes only the foods; the tool reads the numbers from the nutrient data itself.
- If the loop ends without a result, the app shows no levels and says so.
- The LLM writes **one tip** (what to add) with a guideline citation, through the output checks.

**Model choice** (one switch, `AI_MODE`, sets both; details in [tool options](tool-options.md))

| Step | Local, via Ollama | Cloud, Groq free plan (demo only) |
|---|---|---|
| Vision model: names the dish | **`qwen3.5:4b` (selected)**, `qwen3.5:9b` or `ministral-3:8b` | `qwen3.8-27b` |
| LLM: picks the tools, writes the tip | **`qwen3.5:4b` (selected)**, `qwen3.5:9b`, `ministral-3:8b` or `gpt-oss:20b` | `gpt-oss-120b` |

> [!TIP]
> **Decision (provisional):** vision model via the same `AI_MODE` switch + type-it fallback; after Lena confirms, an agent loop with two read-only MCP tools, max 5 checked calls; levels computed in code by composition; nothing saved.

**Why**
- Recognises German dishes (e.g. Käsespätzle) and gives ingredients; a fixed food classifier can't, and typing alone isn't a scan.
- Levels by composition keep the v1 review decision: no grams, no portions.
- The loop lets the LLM react when a food isn't found, instead of failing at the first try, and it reuses the MCP server and checks from ③.
- Accepted trade-off: every loop step is another LLM call, so the scan gets slower, most of all with a local model. A local vision model may also be weak; worst case, the scan uses the API model even in local mode.

**Built in pre-MVP v3 (18 Dec 2026, [SB-043](https://github.com/Dhanyacode12/adaptive-health-coach/issues/65)):** the loop runs as designed: two checked calls (`get_nutrients` → `compute_levels`), then done. Confirm + loop + tip took about 7–14 s in the cloud and 18–43 s locally with `qwen3.5:2b` (warm / cold). The name search over the 32 sample recipes is simple word matching, a mockup.

> [!NOTE]
> **Open:** how to set ingredient shares when a dish isn't in the recipe table, and level thresholds, both in [SB-020 #21](https://github.com/Dhanyacode12/adaptive-health-coach/issues/21) (by Fri 8 Jan) · vision model in [SB-035 #40](https://github.com/Dhanyacode12/adaptive-health-coach/issues/40).

---
[← ⑥ Safety](06-safety.md) · [Overview](README.md)
