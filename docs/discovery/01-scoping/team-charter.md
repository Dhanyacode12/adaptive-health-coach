*Rerun for PCOS-only scope (D10), 14 Dec 2026. Previous version: [archive](../../archive/metabofit-v1-multi-condition-2026-12-11/01-scoping/team-charter.md).*

# Team Charter – [Name TBD] PCOS Coach

*Template: [team-charter.md](../../templates/team-charter.md) · Source of truth: [pivot brief](../00-pcos-pivot-brief.md). Revise when the direction or an owner changes.*

## Product Direction

- **Working title:** [Name TBD] – adaptive lifestyle coach for women with PCOS ("the coach")
- **Problem statement:** Women (18+) with PCOS struggle to turn "change your lifestyle" into daily meals and movement that fit their symptoms, culture and daily life, resulting in giving up within weeks (C1 in [product direction](product-direction.md); A1 untested).
- **Primary user or stakeholder:** Women 18+ in Germany diagnosed with PCOS (D10). Secondary: their gynaecologist and, where available, a dietitian.
- **First discovery decision:** Is "no plan that fits me" the real reason women stop (A1), and will they log symptoms and check in weekly so the plan can adapt (A10, A7)?
- **Primary evidence source available now:** Public guideline and WHO sources (E1, E2, E3, E22, E24); Food.com data (E21); women with PCOS in our network and a clinician/dietitian contact [TEAM TO CONFIRM].
- **Constraint the team must not ignore:** The coach handles health and cycle data and gives health-related recommendations. It never diagnoses, changes medication, gives supplement or fertility advice, or replaces the doctor (D2, D12, D13).

## Team

| Person | Relevant skills | Responsibilities | Learning goal |
|---|---|---|---|
| **Dhanya** | [TEAM TO FILL] | **Product Owner + Safety & Quality Lead:** product direction and backlog; safety rule layer and 150-persona evaluation (G1, D14); responsible-AI review; clinician contact; final risk acceptance | [TEAM TO FILL] |
| **[Data/Business lead – name TBD]** | [TEAM TO FILL] | Food.com data check and recommender baseline → improved (D11, G2); RAG corpus (E24, G3); fairness slices; business model canvas and payer questions (A5) | [TEAM TO FILL] |
| **[UX lead – name TBD]** | [TEAM TO FILL] | Prototype (chat, plan, cycle tab, check-in); interview guide and sessions; non-judgmental wording; demo and pitch flow | [TEAM TO FILL] |

*Roles are responsibilities, not job titles. The PM role still rotates weekly in the capstone (see [capstone requirements](../../07-capstone-requirements.md)); the rotating PM coordinates, but safety decisions stay with the Safety & Quality Lead.*

## Decision Rights

| Decision | Recommends | Must be consulted | Final owner |
|---|---|---|---|
| Product direction | Product Owner | Whole team | Product Owner (Dhanya) |
| Research approach | UX lead | Safety & Quality Lead (consent, health data) | UX lead |
| Prototype scope | UX lead | Product Owner (learning question) | Product Owner |
| Data and model choices (metric, hold-out, baseline) | Data/Business lead | Safety & Quality Lead (rule filter, fairness) | Data/Business lead; metric fixed **before** training (G2) |
| Responsible-AI escalation | Anyone | Clinician/dietitian contact | Safety & Quality Lead. **Any member can veto a feature on safety grounds until it is reviewed.** |
| MVP and roadmap | Weekly PM | Whole team + clinician for medical content | Team consensus; Product Owner breaks ties |

*Conflict of roles:* Dhanya is both Product Owner and Safety Lead. When a product goal and a safety concern clash, the decision and the dissent are written down, and a second member confirms the safety call.

## Working Agreement

- **Decision method:** Consent-based ("any strong objection?"). If still unresolved after one round, the decision owner decides and records the dissent.
- **Decision owner:** See table above.
- **Working-file location:** This repo, [deliverables/](../)
- **Evidence-log location:** [evidence-ledger.md](../evidence-ledger.md)
- **Communication channel:** [TEAM TO FILL, e.g. Slack/WhatsApp group]
- **How blocked work is surfaced:** Posted in the channel the same day, with the owner and what is needed to unblock it.
- **How disagreement is recorded:** In the "Contradictions and Decisions" table of the relevant artifact.
- **How consequential AI suggestions are reviewed:** A second team member checks every AI-generated claim before it enters a deliverable. Logged in [ai-collaboration-log.md](../ai-collaboration-log.md).

## Known Gaps

- **Missing expertise:** Gynaecology/endocrinology and clinical nutrition (partly covered by the clinician/dietitian contact, [TEAM TO CONFIRM]); eating-disorder screening; EU MDR, AI Act and GDPR law (no access yet).
- **Missing user or stakeholder access:** Payers (insurers, employers); gynaecology practices; women outside our own cultural networks.
- **Missing data or tools:** German and Indian recipes (~1% of Food.com, E21); link to the team's data-check notebook (E21: [TEAM TO LINK]); Food.com licence and guideline reuse terms (E24).
- **Capacity:** 3 people × 20 days = 60 person-days raw (pivot brief §10). The committable figure is set in the backlog.
- **Support required:** Coach feedback on the health-data consent approach before interviews.

## Review Trigger

Revisit this charter if the two TBD roles are filled or change, if the clinician contact is unavailable, if research reframes the direction (M1 or M5), or if capacity drops below what the safety evaluation needs.
