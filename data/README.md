# Data

Each team member downloads the datasets into `data/raw/`. They are **not** committed to GitHub: they are too large, and each source has its own licence.

| Dataset | Source | Size | Use | Put it in | Licence / reuse terms | Status |
|---|---|---|---|---|---|---|
| Food.com Recipes and User Interactions | [Kaggle](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions) | 231,637 recipes; 1,132,367 interactions (1,071,520 with a star rating), see [data check](../docs/data_check_foodcom.md) | Meal recommender v1/v2 | `data/raw/foodcom/` | [TO CHECK, SB-002]: not stated on the public pages (checked 14 Dec 2026). Until confirmed: commit scripts only, never derived data. | Usable for the recommender; **licence open** |
| PCOS clinical dataset | [Kaggle](https://www.kaggle.com/datasets/prasoonkottarathil/polycystic-ovary-syndrome-pcos) | 541 women from 10 hospitals in Kerala, India; **177 with PCOS**; ~43–45 clinical and lifestyle features | Descriptive EDA and persona ranges only, **never diagnosis or prediction** | `data/raw/pcos_kaggle/` | [TO CHECK, SB-002] | **Not enough on its own:** too few women with PCOS and only one region. More PCOS data is being researched (see below). |
| FoodData Central (CSV download) | [USDA](https://fdc.nal.usda.gov/download-datasets) | [TO FILL] | Nutrient values | `data/raw/usda/` | Public domain (CC0 1.0); citation requested | OK |
| Open Food Facts | [openfoodfacts.org](https://world.openfoodfacts.org/data) | [TO FILL] | Nutrient values (packaged foods) | `data/raw/off/` | Database ODbL (attribution, share-alike), contents DbCL, images CC BY-SA. Do not publish a merged database without checking. | OK, with attribution |
| Guideline corpus for the chat coach: International PMOS/PCOS Guideline 2023, WHO (PCOS, healthy diet, diabetes, physical activity, carbohydrate, fat), DGE, NHS, UK Eatwell Guide – see [guideline corpus](../docs/guideline-corpus.md) | Publishers' websites | 24 files (~68 MB): **16 for user answers**, 1 background review, 7 kept out of the RAG | Safety rules + RAG corpus | `data/raw/guidelines/` | Per document in the [guideline corpus](../docs/guideline-corpus.md): NHS and Eatwell = Open Government Licence; WHO publications 2020+ = CC BY-NC-SA 3.0 IGO; review R1 = CC BY 4.0; WHO fact sheets and DGE = short quotes with link; Monash guideline = restricted (personal/organisation use, unaltered). **Not in the RAG:** German AWMF guidelines incl. NVL Diabetes (forbid use in AI systems), older WHO sugar/salt guidelines (all rights reserved), one meta-analysis that recommends calorie restriction (conflicts with D5). | Files collected; team review open (SB-003) |

**Open: more PCOS data.** 177 women with PCOS from one region is too small and too narrow for realistic personas. The team is researching more datasets. A new dataset must be public, have a clear licence and ideally cover other countries (especially Germany or Europe). The same rule applies to it: descriptive use and persona ranges only, never diagnosis or prediction.

**Rules**
- Public or synthetic data only. Never real personal health data (GDPR Art. 9).
- Interview and survey notes are anonymised (P1, P2, …) and never stored here.
- Cleaned outputs go to `data/processed/`, and the script that makes them goes to `src/data/`, so anyone can rebuild them.
