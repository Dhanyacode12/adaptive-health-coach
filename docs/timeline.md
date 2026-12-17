# Project Timeline – PCOS/PMOS Coach Capstone

*Living document. The PM of the week updates it every Friday after the sprint review. Last update: Mon 14 Dec 2026 (setup).*

**Key dates:** start Mon 14 Dec 2026 · holidays 21–27 Dec · **midterm + baseline Fri 8 Jan 2027** · **project complete Wed 20 Jan 2027** · **graduation presentation Fri 22 Jan 2027** (we present the **MVP**; earlier builds are pre-MVP versions, see [working agreement](working-agreement.md#product-versions))

Related: [GitHub board (the only backlog)](https://github.com/users/Dhanyacode12/projects/8) · [working agreement](working-agreement.md) · [shared Google Drive](https://drive.google.com/drive/folders/1ebafbKe_9HuWtUKTByrP9bwbYoC5QmjD?usp=drive_link) · [README](../README.md) · [discovery roadmap](../DiscoceryWeekDeliverables/05-roadmap/roadmap.md)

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

---

## 3. Weekly rhythm

| When | What | Who |
|---|---|---|
| **Monday** | Sprint planning: pick issues on the [board](https://github.com/users/Dhanyacode12/projects/8), set Sprint = Sx, move them to **To do** | PM of the week leads, all |
| **Daily** | 10-min stand-up from the board: done / doing / blocked | All |
| **Friday** | Sprint review (demo what's done) + retro (keep / change) + update this file | PM of the week leads |
| **Weekly check-in** (course) | 5–7 min status update: status · risks & blockers · plan | PM of the week |

Rule from the course: **don't wait for the check-in to ask for help. Ask when the problem appears.** Safety decisions stay with the Safety & Quality Lead (Dhanya).

### PM rota (proposed, confirm at S1 planning)

| Sprint | PM of the week |
|---|---|
| S1 (14–18 Dec) | Tim |
| S2 (28–31 Dec) | Dhanya |
| S3 (4–8 Jan) | Irem |
| S4 (11–15 Jan) | Tim |
| S5 (18–20 Jan) | Dhanya *(Irem leads the final rehearsal)* |

---

## 4. Sprint log

Fill in one block per sprint. Keep it short.

### S1 – Discovery · Mon 14 – Fri 18 Dec · PM: Tim
- **Sprint goal:** We understand our users and data well enough to fix scope: questionnaire live, first interviews done, data sources confirmed, preliminary EDA, architecture v1, one-pager final.
- **Committed stories:** SB-001 … SB-010 (SB-011 moved to S2). See the [board](https://github.com/users/Dhanyacode12/projects/8) (field Sprint = S1).
- **Review (Fri):** _done / not done, and why_
- **Retro:** Keep: _…_ · Change: _…_
- **Milestone status:** M0 _…_ · M1 _…_

### S2 – Scope locked · Mon 28 – Thu 31 Dec (reduced) · PM: Dhanya
- **Sprint goal:** _…_
- **Committed stories:** _…_
- **Review:** _…_
- **Retro:** Keep: _…_ · Change: _…_
- **Milestone status:** M2 _…_

### S3 – Baseline + midterm · Mon 4 – Fri 8 Jan · PM: Irem
- **Sprint goal:** _…_
- **Committed stories:** _…_
- **Review:** _…_
- **Retro:** Keep: _…_ · Change: _…_
- **Milestone status:** M3 _…_

### S4 – Improve + integrate · Mon 11 – Fri 15 Jan · PM: Tim
- **Sprint goal:** _…_
- **Committed stories:** _…_
- **Review:** _…_
- **Retro:** Keep: _…_ · Change: _…_
- **Milestone status:** M4 _…_

### S5 – Finish · Mon 18 – Wed 20 Jan · PM: Dhanya
- **Sprint goal:** _…_
- **Committed stories:** _…_
- **Review:** _…_
- **Retro:** Keep: _…_ · Change: _…_
- **Milestone status:** M5 _…_

---

## 5. Weekly check-in template (course)

```
Week: Sx · PM: <name> · Date: <date>
1. Status   – Done: … · In progress: … · Priority/scope changes: … · Learned: …
2. Risks    – Data / technical / unclear needs: … · Missing decisions / dependencies: … · "To unblock this we need: …"
3. Plan     – Next week we deliver: … · Why it matters now: … · Assumptions and open risks: …
Follow-ups / open questions: …
```

---

## 6. Risk register

| # | Risk | Likelihood | Impact | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|
| R1 | Midterm and baseline milestone fall on the same day (Fri 8 Jan) | High | High | Fix the metric in S2. Baseline numbers by Thu 7 Jan. Draft the midterm deck from Wed 6 Jan. | PM S3 | Open |
| R2 | Reduced capacity in the year-end week (28–31 Dec) | High | Medium | Plan S2 at ~2 days. Only scope-locking tasks, no new build work. | PM S2 | Open |
| R3 | Too few interview / survey participants before 18 Dec | Medium | Medium | Launch the survey on day 1, use several allowed channels, keep interviews going into S2 | Irem | Open |
| R4 | Recommender signal is weak (72% 5-star ratings, most users rate once, ~1% German/Indian recipes) | High | High | Evaluate only users with ≥ 5 ratings, liked = 5 stars (SB-012), add a cold-start eval, report limits honestly | Tim | Open |
| R5 | LLM provider terms or cost unclear (training on inputs, health data) | Medium | Medium | Decide the provider in the S1 architecture work. Use synthetic data only. | Dhanya | Open |
| R6 | Scope creep from the discovery feature list (articles, reminders, steps) | Medium | High | MVP Musts first. Shoulds/Coulds only after M4. Quality of the core feature beats extras. | PM of the week | Open |

---

## 7. Decision log

Decisions from discovery are in [00-pcos-pivot-brief.md](../DiscoceryWeekDeliverables/00-pcos-pivot-brief.md) (D1–D29). Add new capstone decisions here:

| Date | Decision | Why / alternatives | Owner |
|---|---|---|---|
| 14 Dec 2026 | Work in weekly sprints with a rotating PM. Kanban board To do / Doing / Done. | Course weekly rhythm; simple enough for a 3-person team | Team |
| 14 Dec 2026 | Use "PCOS/PMOS" in all new documents | PMOS is the updated clinical term | Team |
| 16 Dec 2026 | **English only for now:** UI, chat, safety rules, guideline corpus and evaluation are English; no German language support for users yet. German dishes stay in the recipes. | Smaller scope for embeddings, safety rules and test sets; the German PCOS guideline (AWMF) is excluded from the RAG anyway (forbids AI use). German support is a later step | Tim |
| 17 Dec 2026 | **Evaluation protocol fixed (SB-012)** *(pending team review)*: liked = 5 stars; per-user temporal hold-out (newest 20% test, validation for tuning only); test users ≥ 5 ratings; candidates = top-4 scope after the rule filter; Recall@10 (headline) + NDCG@10 + coverage; v2 wins if the 95% bootstrap CI of the Recall@10 gain is above 0; cold-start from cuisine/vegetarian preferences + Lena/Anna review. Details: [evaluation-protocol.md](evaluation-protocol.md) | Fixed before training so the metric cannot be chosen after seeing results. ≥ 4 stars rejected: ~89% of ratings would count as liked. Global time cut-off rejected: many test users would have no history. | Dhanya |
| 17 Dec 2026 | **Scope: all `indian` recipes count as `asian`** *(pending team review)*. Extends the top-4 cuisine scope (SB-004); `german` is already fully inside `european`. German and Indian are reported as extra slices in the evaluation. | Only ~84% of Indian recipes carry the `asian` tag; 408 would drop out (Anna). Changes the eval numbers by only +2 test users. SB-013 must apply the same rule. | Dhanya |
| 17 Dec 2026 | **Demo setup and privacy path.** *Capstone presentation:* the app runs on our computer with a local LLM, shown in a phone preview, not on a real phone; the Groq API is also used for the demo. *Outlook, shown at the end of the presentation:* a real phone connected to our own local server, where the backend and the LLM run; any outside service must run in the EU. | Recommendation of our senior architect; privacy of health data. Groq is a US service, so fictional data only. The EU cloud setup is no longer part of the capstone. Details: [App and hosting](architecture/01-app-and-hosting.md) | Tim |
