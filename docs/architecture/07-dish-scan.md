# ⑦ Dish scan

**What it does for Lena:** she photographs her dish and sees how balanced it is, with one tip for next time; no calories, no grams, nothing saved.

```mermaid
flowchart LR
  PH["Photo"] --> V["Vision model<br/>via AI_MODE"]
  V --> J{"Sure?"}
  J -- no --> TY["Type the dish<br/>instead"]
  J -- yes --> CF["Lena confirms<br/>or corrects"]
  TY --> CF
  CF --> LV["Levels in code<br/>plenty / some / a little"]
  LV --> TP["One tip<br/>LLM + RAG"]
  TP --> SH["Show result<br/>nothing saved"]
  classDef s7 fill:#fce7f3,stroke:#db2777,color:#831843
  class PH,V,J,TY,CF,LV,TP,SH s7
```
*The model only names the dish. Lena confirms, code computes the levels, nothing is stored.*

**How it works**
- The vision model returns checked JSON: dish, ingredients, confidence, or "unsure".
- If it's unsure or not food, Lena **types the dish** (search over the recipe table).
- Code maps ingredients to nutrient data (USDA, Open Food Facts, and BLS 4.0 for German foods incl. fibre; see [data sources](../../data/README.md)) and computes **levels by composition** (e.g. fibre per 100 kcal), so no portion size is needed.
- The LLM writes **one tip** (what to add) with a guideline citation, through the output checks.

> [!TIP]
> **Decision (provisional):** vision model via the same `AI_MODE` switch + type-it fallback; levels computed in code by composition; nothing saved.

**Why**
- Recognises German dishes (e.g. Käsespätzle) and gives ingredients; a fixed food classifier can't, and typing alone isn't a scan.
- Levels by composition keep the v1 review decision: no grams, no portions.
- Accepted trade-off: a local vision model may be weak and slow; worst case, the scan uses the API model even in local mode.

> [!NOTE]
> **Open:** level thresholds in [SB-020 #21](https://github.com/Dhanyacode12/adaptive-health-coach/issues/21) (by Fri 8 Jan) · vision model in [SB-035 #40](https://github.com/Dhanyacode12/adaptive-health-coach/issues/40).

---
[← ⑥ Safety](06-safety.md) · [Overview](README.md)
