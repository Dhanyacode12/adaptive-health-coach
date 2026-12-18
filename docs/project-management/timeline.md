# Project Timeline – PCOS/PMOS Coach Capstone

*Living document: dates, sprints and milestones only. The PM of the week updates the milestone status every Friday after the sprint review. Last update: Mon 14 Dec 2026 (setup).*

**Key dates:** start Mon 14 Dec 2026 · holidays 21–27 Dec · **midterm + baseline Fri 8 Jan 2027** · **project complete Wed 20 Jan 2027** · **graduation presentation Fri 22 Jan 2027** (we present the **MVP**; earlier builds are pre-MVP versions, see [working agreement](working-agreement.md#product-versions))

Related: [GitHub board (the only backlog)](https://github.com/users/Dhanyacode12/projects/8) · [decision log](decision-log.md) · [risk register](risk-register.md) · [sprint log](sprint-log.md) · [working agreement](working-agreement.md) · [shared Google Drive](https://drive.google.com/drive/folders/1ebafbKe_9HuWtUKTByrP9bwbYoC5QmjD?usp=drive_link) · [README](../../README.md) · [discovery roadmap](../discovery/05-roadmap/roadmap.md)

---

## 1. Calendar overview (weekly sprints)

| Sprint | Dates | Working days | Capacity (3 people) | Sprint goal | Course steps |
|---|---|---|---|---|---|
| **S1** | Mon 14 – Fri 18 Dec | 5 | ~15 pd | **Discovery:** data research, questionnaire + interviews, first architecture, final one-pager, preliminary EDA | 1 Define · 2 Reverse scope · 3 Research · 4 Feasibility |
| — | Mon 21 – Sun 27 Dec | 0 | — | 🎄 Holidays | — |
| **S2** | Mon 28 – Thu 31 Dec *(reduced)* | ~2 | ~6 pd | **Scope locked:** evaluation protocol + metric fixed, clean data tables, safety rule spec v1, research readout | 5 Find data · 6 Backend · scope & roadmap |
| — | Fri 1 Jan | 0 | — | New Year (off) | — |
| **S3** | Mon 4 – Fri 8 Jan | 5 | ~15 pd | **Baseline + midterm:** popularity baseline built and evaluated, rule layer coded, pre-MVP prototype, midterm presentation | 7 Feature (baseline, evaluate) |
| **S4** | Mon 11 – Fri 15 Jan | 5 | ~15 pd | **Improve + integrate:** v2 recommender vs v1, RAG chat, weekly agent, Streamlit demo. **Feature freeze Fri.** | 7 Feature (improve) · 8 Interface |
| **S5** | Mon 18 – Wed 20 Jan | 3 | ~9 pd | **Finish:** 150-persona safety eval, fairness slices, README + run instructions, slides, 2 dry runs | 9 Present · repo |
| — | Thu 21 Jan | — | — | Buffer / final rehearsal | — |
| — | **Fri 22 Jan** | — | — | 🎓 **Graduation presentation** (10–12 min) | — |

**Total:** ~20 working days × 3 = **~60 person-days raw**, about 45 committable after meetings, the course programme and buffer (~75%).

```mermaid
gantt
    title PCOS/PMOS Coach – Capstone (weekly sprints)
    dateFormat  YYYY-MM-DD
    axisFormat  %d %b
    excludes    weekends
    section Sprints
    S1 Discovery                 :s1, 2026-12-14, 2026-12-18
    Holidays                     :crit, 2026-12-21, 2026-12-27
    S2 Scope locked (reduced)    :s2, 2026-12-28, 2026-12-31
    S3 Baseline + midterm        :s3, 2027-01-04, 2027-01-08
    S4 Improve + integrate       :s4, 2027-01-11, 2027-01-15
    S5 Finish                    :s5, 2027-01-18, 2027-01-20
    section Milestones
    M0 Project set up            :milestone, 2026-12-15, 0d
    M1 Discovery done            :milestone, 2026-12-18, 0d
    M2 Scope & eval locked       :milestone, 2026-12-31, 0d
    M3 Baseline + midterm        :milestone, 2027-01-08, 0d
    M4 Improved + feature freeze :milestone, 2027-01-15, 0d
    M5 Final ready               :milestone, 2027-01-20, 0d
    M6 Graduation                :milestone, 2027-01-22, 0d
```

---

## 2. Milestones

Deliverable numbers refer to the 8 required capstone deliverables: 1 Problem & value · 2 Feasibility · 3 Scope & roadmap · 4 Data feature (v1 + v2) · 5 Minimal backend · 6 Demo interface · 7 GitHub repo · 8 Final presentation.

| ID | Milestone | Date | Exit criteria (all must be true) | Deliverables | Status |
|---|---|---|---|---|---|
| **M0** | Project set up | Tue 15 Dec | README updated · board live (To do / Doing / Done) · all stories as issues on the board + timeline in repo · PM rota agreed | 7 (start) | 🟡 In progress |
| **M1** | Discovery done | Fri 18 Dec | Questionnaire live · ≥ 5 interviews held · data sources + licences confirmed · EDA notebooks for Food.com and Kaggle PCOS · architecture v1 · one-pager final | 1, 2 (draft) | ⚪ Not started |
| **M2** | Scope & evaluation locked | Thu 31 Dec | Metric and held-out split **fixed before training** · cleaned recipe/ratings tables + prep script · safety rule spec v1 · research readout · roadmap updated | 2, 3, 5 | ⚪ Not started |
| **M3** | **Baseline ready + midterm** | **Fri 8 Jan** | Popularity baseline (after rule filter) scored on held-out ratings · eval harness runs end to end · pre-MVP prototype · midterm presentation (7–10 min) held. *Internal target: baseline numbers by **Thu 7 Jan** so they make it into the deck.* | 4 (v1), 5 | ⚪ Not started |
| **M4** | Improved model + feature freeze | Fri 15 Jan | v2 compared with v1 on the same cases · RAG chat and weekly loop running in Streamlit · first safety-eval run · no new features after this | 4 (v2), 6 | ⚪ Not started |
| **M5** | **Final ready** | **Wed 20 Jan** | 0 unsafe plans on 150 personas · fairness slices reported · README with run instructions · slides in repo · 2 dry runs done | 7, 8 | ⚪ Not started |
| **M6** | Graduation | Fri 22 Jan | Final presentation delivered: problem, users, feasibility, roadmap, live demo of the **MVP**, v1 vs v2, learnings + next steps | 8 | ⚪ Not started |

Status key: ⚪ Not started · 🟡 In progress / on track · 🟠 At risk · 🔴 Late · 🟢 Done
