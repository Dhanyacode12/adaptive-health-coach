# Pattern Table, Bias Audit and Hypotheses – PCOS coach

*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/04-research/pattern-table-and-hypotheses.md).*

*Lesson: [02-analyse-patterns-and-bias](../../04-ai-user-research/02-analyse-patterns-and-bias.md) · IDs → [pivot brief](../00-pcos-pivot-brief.md) · [evidence ledger](../evidence-ledger.md)*

> **Status (14 Dec 2026): empty template.** No real sessions have run. Patterns are added **only** from real records (R#) and expert records (X#). Synthetic records (S1, S2) never appear in the "Supporting records" or "Contradicting records" columns.

## Pattern table (real records only)

| Pattern or tension | Supporting records | Contradicting records | Evidence type | Confidence | Research need |
|---|---|---|---|---|---|
| [TEAM TO FILL] | R… | R… | Direct observation / participant statement / expert | Low / Medium / High | |
| [TEAM TO FILL] | | | | | |
| [TEAM TO FILL] | | | | | |

**Where to look first** (topics from the [guide](interview-guide.md), not findings):

| Guide topic | Hypothesis | What a pattern would describe |
|---|---|---|
| What they tried + PR-1 stopping moment | H1 | The reasons women stopped or changed a plan, and what was happening that week |
| Food and culture | H1, A2 | How PCOS advice fits (or doesn't) the household's food, budget and time |
| Symptoms and tracking | H3, A10 | What women already log, and whether symptoms change what they eat or do |
| Sources they trust | H2 | How women decide what to believe |
| Doctor visits | M5 | Whether food comes up with the doctor at all |
| EX-2 tasks | H2, H3, A11 | Start point (chat or plan), use of "Why this?", understanding of "What changed" |
| EX-3 review | G1, A12, A13 | Rules, wording or persona cases the clinician changes |

### Confidence dimensions (use for each real pattern)

Source quality · Repetition across **independent** participants · Consequence (one safety case is enough) · Contradictions · Coverage (who is missing?) · Triangulation (does E-evidence agree?)

**Unit-of-evidence rule:** one participant repeating a point = 1 record. An AI summary of notes + the notes + a slide = 1 source, not 3.

### Secondary context (not user evidence, kept separate)

| Hypothesis | External evidence that supports | External evidence that challenges |
|---|---|---|
| H1 Fit | E2 (no single best diet, so fit may matter more than a "PCOS diet"); E14 (app dropout ≈ 43%) | E15 (human support linked to better results, an alternative reason) |
| H2 Trust | E16 (generic LLM plans make errors in personalised cases) | — (no evidence yet that sources change behaviour) |
| H3 Loop | — | E19 (cycle-phase effects are trivial, so value depends on symptoms, not phases); E14 |

## Bias and missing-context audit

| Risk | Where it could enter | Mitigation |
|---|---|---|
| **Sampling: network bias** | Second-degree contacts and student channels: young, educated, digital, German/English speakers | Record the sample gap; don't generalise; ask community organisers (E44) for wider reach |
| **Sampling: diagnosed only** | Up to 70% of women with PCOS are undiagnosed (E1); we only reach diagnosed women | Name as a limitation; the product also targets diagnosed women only (D10) |
| **Sampling: eating-disorder segment excluded** | Women in ED treatment are asked not to join | Their safety needs are covered by EX-3 and the stop rules, not by interview patterns |
| **Sampling: missing groups** | Low digital literacy, women without German/English, women 40+, lower income, women with disabilities | Record as gaps; English-only prototype is a known limit |
| **Interviewer bias** | The team built the prototype and wants M3 to win; tone can lead | Moderator ≠ note-taker; guide v2 is non-leading; M3/M2 order alternated; no help in one session and not another |
| **Politeness bias** | Participants who know the team (`rel=known`) | Behaviour-first questions; compare `rel=known` vs. others |
| **Synthetic echo** | S1 agreed with our H1 wording; S2 repeated words from Mia's description | S-records live only in the [synthetic file](synthetic-rehearsal.md); never in this table; any pattern that sounds like S1/S2 needs extra contradiction checks |
| **Cultural bias: clinical data (E20)** | The Kaggle PCOS data (541 women from 10 hospitals in Kerala, India) shapes the synthetic personas | Use for value ranges only (D15); label personas as such; check ranges against the guideline |
| **Cultural bias: recipe data (E21)** | Food.com is US-centric; German and Indian recipes are ~1% | Fairness slice by cuisine (G2); in interviews, listen for dishes the recommender would never suggest |
| **Persona stereotypes** | "Indian home cooking" (Anna), "German food" (Lena) | Personas are behavioural; check how real participants with these cuisines actually cook |
| **Weight stigma** | Questions or notes that frame body size as the problem (E2 stresses weight-stigma awareness) | Never ask about weight; weight is optional in the product; neutral language in notes |
| **Flattened contradictions** | AI clustering smooths over differences | Manual comparison; the contradiction column is mandatory |

## AI clustering prompt (anonymised excerpts with IDs only)

```
Cluster these records by behaviour, friction, expectation, and contradiction. Preserve every record ID and keep synthetic, direct, and inferred material separate. Show negative cases. Do not estimate prevalence or add motivations that are not present in the records.
```

Use only with the [research-assistant instructions](research-assistant-instructions.md). Log clusters **merged / split / rejected** after the manual check in the [AI collaboration log](../ai-collaboration-log.md).

## Three prioritised hypotheses for real research

Wording and thresholds as in the [pivot brief §5](../00-pcos-pivot-brief.md) and the [research plan](research-plan.md#decision-thresholds-set-before-any-session).

| # | Hypothesis | Observed in (so far) | Supported if… | Weakened if… |
|---|---|---|---|---|
| **H1 Fit** (highest: core mechanism) | In everyday life with PCOS, women may drop food and movement plans **because the plans don't fit their cuisine, diet, budget or time**, rather than because they lack information. | A1, A2 (assumptions); no R-records yet | At least half of participants describe a fit reason unprompted | Most stories centre on information, guilt/stress or missing support (HR-1); then reframe toward M1 or M4 |
| **H2 Trust** | When shown a plan, women may trust and act on it more **when each recommendation gives a plain reason with a guideline source**, and an honest "no single best diet" answer may reduce confusion. | A3; E16 (context) | Most restate a reason correctly and prefer M3 because of the explanation | Most skip "Why this?" and prefer M2 (HR-2); then explanations on demand |
| **H3 Loop** | Women may log period/symptoms and do a weekly check-in **for at least 4 weeks if they can see the plan change because of it**. | A7, A10; challenged by E14 | Most already note symptoms and can say what changed after T4/T5 | Most track dates only or stopped past trackers within 2 weeks (HR-3); then symptom adaptation optional. The 4-week claim needs a pilot (G4) |

*Each hypothesis is written as: In [context], [group] may [behaviour] because [interpretation]. Observed in [record IDs]. Weakened by [evidence].*
