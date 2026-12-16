# Mock database (SB-009, draft)

The tables and fictional sample data the app needs to run prototype v2 for real. Design and reasoning: [05 Data and memory](../05-data-and-memory.md).

| File | What it holds |
|---|---|
| [schema.sql](schema.sql) | 22 PostgreSQL tables in 6 groups: who, food, plan, logs, chat, safety and evaluation |
| [seed.sql](seed.sql) | Fictional data for **Lena** (values from prototype v2) and **Anna** (unknown values marked `ASSUMPTION`); sample recipes and nutrients until SB-013 / SB-020 deliver real data |

**Load it** (any PostgreSQL 14+):

```bash
createdb pcos_mock
psql pcos_mock -f schema.sql
psql pcos_mock -f seed.sql
```

**Not stored by design:** dish-scan photos and results (F18), a food diary (D30), the text of safety-stop turns (only `safety_event` with the rule ID). `safety_event` and `trace` have no text column.

**Status:** draft for review. Not yet loaded into a running Postgres: check it when the backend skeleton is set up (see [follow-up issues](../follow-up-issues.md)).
