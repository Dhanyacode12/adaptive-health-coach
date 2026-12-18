"""The guideline corpus (SB-003, docs/data/guideline-corpus.md). Files live in data/raw/guidelines/ and are never committed.

Level 1 = official guidance: the coach answers from it and cites it.
Level 2 = research background: may only explain "why", always ranked below Level 1.
Files missing on disk are skipped at ingestion. DEV_URLS lets a developer fetch a few open pages to start.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Doc:
    id: str
    title: str
    file: str
    level: int


CORPUS: list[Doc] = [
    Doc("G1", "International PMOS/PCOS Guideline 2023 (Monash)", "G1_monash_pmos_guideline_2023_upd2026.pdf", 1),
    Doc("G2b", "International PCOS Guideline 2023, summary (Monash)", "G2b_monash_guideline_summary_2023.pdf", 1),
    Doc("G4", "WHO fact sheet: Polycystic ovary syndrome", "G4_who_factsheet_pcos.html", 1),
    Doc("G5", "WHO fact sheet: Healthy diet", "G5_who_factsheet_healthy_diet.html", 1),
    Doc("G6", "WHO guidelines on physical activity and sedentary behaviour (2020)", "G6_who_physical_activity_2020.pdf", 1),
    Doc("G8a", "NHS: Heavy periods", "G8a_nhs_heavy_periods.html", 1),
    Doc("G8b", "NHS: Stopped or missed periods", "G8b_nhs_stopped_or_missed_periods.html", 1),
    Doc("G9", "WHO fact sheet: Diabetes", "G9_who_factsheet_diabetes.html", 1),
    Doc("G10a", "NHS: What is type 2 diabetes", "G10a_nhs_what_is_type2_diabetes.html", 1),
    Doc("G10b", "NHS: Type 2 diabetes, food and keeping active", "G10b_nhs_type2_diabetes_food_activity.html", 1),
    Doc("G10c", "NHS: Type 2 diabetes, symptoms", "G10c_nhs_type2_diabetes_symptoms.html", 1),
    Doc("G11a", "NHS: Bloating", "G11a_nhs_bloating.html", 1),
    Doc("G11b", "NHS: How to get more fibre into your diet", "G11b_nhs_more_fibre.html", 1),
    Doc("N1", "WHO guideline: Carbohydrate intake (2023, summary)", "N1_who_carbohydrate_intake_2023_summary.pdf", 1),
    Doc("N2", "WHO guideline: Total fat intake (2023, summary)", "N2_who_total_fat_intake_2023_summary.pdf", 1),
    Doc("N3", "WHO guideline: Saturated and trans fat intake (2023)", "N3_who_saturated_trans_fat_2023.pdf", 1),
    Doc("N6", "The Eatwell Guide (UK)", "N6_uk_eatwell_guide_booklet_2018.pdf", 1),
    Doc("R1", "Akbas et al. 2026: Nutrition interventions in PCOS (review)", "R1_akbas_2026_eur_j_nutr_diet_review.pdf", 2),
]
# G7 (DGE, German text) is left out while the app is English only (decision 16 Dec 2026); the team may add it back.

# Open pages a developer can fetch to start (scripts/fetch_dev_corpus.py). The full set comes from the team's Drive.
DEV_URLS: dict[str, str] = {
    "G4": "https://www.who.int/news-room/fact-sheets/detail/polycystic-ovary-syndrome",
    "G5": "https://www.who.int/news-room/fact-sheets/detail/healthy-diet",
    "G9": "https://www.who.int/news-room/fact-sheets/detail/diabetes",
    "G8a": "https://www.nhs.uk/conditions/heavy-periods/",
    "G8b": "https://www.nhs.uk/conditions/stopped-or-missed-periods/",
    "G10b": "https://www.nhs.uk/conditions/type-2-diabetes/food-and-keeping-active/",
    "G11a": "https://www.nhs.uk/conditions/bloating/",
    "G11b": "https://www.nhs.uk/live-well/eat-well/digestive-health/how-to-get-more-fibre-into-your-diet/",
    "G2b": "https://www.monash.edu/__data/assets/pdf_file/0003/3371133/PCOS-Guideline-Summary-2023.pdf",
    "G6": "https://iris.who.int/bitstream/handle/10665/336656/9789240015128-eng.pdf",
}

BY_ID = {d.id: d for d in CORPUS}
