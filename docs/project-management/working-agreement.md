# Working Agreement – PCOS/PMOS Coach Capstone

**Stories and tasks live only on the [GitHub board "PCOS Coach – Capstone Board"](https://github.com/users/Dhanyacode12/projects/8).** Every story is an issue (`[SB-0xx] …`) with its acceptance criteria in the issue body. This file holds only the team rules for working with the board.

Related: [timeline](timeline.md) · [decision log](decision-log.md) · [sprint log](sprint-log.md) · [risk register](risk-register.md) · [README](../../README.md) · discovery product backlog (frozen snapshot, BL-01 … BL-21): [docs/discovery/05-roadmap/backlog.md](../discovery/05-roadmap/backlog.md)

## Product versions
- **MVP** = the product we present at the graduation presentation (Fri 22 Jan 2027). Only this one is called "the MVP".
- **Prototype / pre-MVP version** = every build before that: clickable prototypes, the midterm build (Fri 8 Jan) and test versions. Name them "pre-MVP v1, v2, …" in issues and slides.

## Prototype review loop
1. **Every prototype version has Review mode.** Copy the `REVIEW LAYER` block from the last version and set `data-proto-version` to the new version ([how](../../prototype/feedback/README.md#carrying-review-mode-into-the-next-version)).
2. **Review:** everyone comments directly in the prototype (Review mode, or comments on the claude.ai link) and commits their export to `prototype/feedback/<version>/`.
3. **Before building the next version:** every comment of the last version gets a decision in its `decisions.md` (done / changed / rejected / later). No comment stays without a decision.
4. **Done:** a new prototype version is only done when the `decisions.md` of the version before it is complete.

## Weekly routine

1. **Monday planning:** the PM of the week picks issues for the sprint, sets the board field **Sprint** = Sx, sets the assignees and moves them to **To do**. A story without acceptance criteria is written up first (Definition of Ready).
2. **During the week:** move cards on the board (To do → Doing → Done). When scope changes, update the issue body.
3. **Friday review:** unfinished issues go back to the next sprint or get the `icebox` label, with a one-line reason as an issue comment.

| When | What | Who |
|---|---|---|
| **Monday** | Sprint planning: pick issues on the [board](https://github.com/users/Dhanyacode12/projects/8), set Sprint = Sx, move them to **To do** | PM of the week leads, all |
| **Daily** | 10-min stand-up from the board: done / doing / blocked | All |
| **Friday** | Sprint review (demo what's done) + retro (keep / change) + update the [sprint log](sprint-log.md) and the milestone status in the [timeline](timeline.md) | PM of the week leads |
| **Weekly check-in** (course) | 5–7 min status update: status · risks & blockers · plan | PM of the week |

Rule from the course: **don't wait for the check-in to ask for help. Ask when the problem appears.** Safety decisions stay with the Safety & Quality Lead (Dhanya).

## PM rota (proposed, confirm at S1 planning)

| Sprint | PM of the week |
|---|---|
| S1 (14–18 Dec) | Tim |
| S2 (28–31 Dec) | Dhanya |
| S3 (4–8 Jan) | Irem |
| S4 (11–15 Jan) | Tim |
| S5 (18–20 Jan) | Dhanya *(Irem leads the final rehearsal)* |

## Fields and labels
- **Status** = To do / Doing / Review / Done
- **Sprint** = S1 … S5 (labels `sprint-1` … `sprint-5` show the same thing on the issue)
- **Deliverable** = capstone deliverable 1–8
- **Estimate (pd)** = person-days
- **Type** (written in the issue body): Story (user value) · Task (deliverable, docs, research) · Spike (timeboxed question) · Enabler (technical groundwork)
- **Ref** (written in the issue body): link to the discovery backlog item (BL-xx) or discovery document, so nothing is written twice
- Label `icebox`: idea, only after M4 if time allows. Quality of the core feature beats the number of extras.

## Definition of Ready
- Clear outcome, written as a story or task, with acceptance criteria
- Owner named, estimate ≤ 2 pd (split it if bigger)
- Dependencies known

## Definition of Done
- Acceptance criteria met and checked by a second team member
- Work is in the repo (notebook, code, doc) and linked from the issue
- AI-generated claims checked by a human. Sources cited where relevant.
- No real personal health data committed
