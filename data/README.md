# Data

Each team member downloads the datasets into `data/raw/`. They are **not** committed to GitHub: they are too large, and each source has its own licence.

| Dataset | Source | Use | Put it in | Licence / reuse terms |
|---|---|---|---|---|
| Food.com Recipes and User Interactions | [Kaggle](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions) | Meal recommender v1/v2 | `data/raw/foodcom/` | [TO CHECK, SB-002] |
| PCOS clinical dataset (541 women, 177 with PCOS) | [Kaggle](https://www.kaggle.com/datasets/prasoonkottarathil/polycystic-ovary-syndrome-pcos) | Descriptive EDA and persona ranges only, **never diagnosis or prediction** | `data/raw/pcos_kaggle/` | [TO CHECK, SB-002] |
| FoodData Central (CSV download) | [USDA](https://fdc.nal.usda.gov/download-datasets) | Nutrient values | `data/raw/usda/` | Public domain (CC0) |
| Open Food Facts | [openfoodfacts.org](https://world.openfoodfacts.org/data) | Nutrient values (packaged foods) | `data/raw/off/` | ODbL, share-alike |
| International PCOS Guideline 2023, WHO, DGE | Publishers' websites | Safety rules + RAG corpus | `data/raw/guidelines/` | [TO CHECK, SB-003] |

**Rules**
- Public or synthetic data only. Never real personal health data (GDPR Art. 9).
- Interview and survey notes are anonymised (P1, P2, …) and never stored here.
- Cleaned outputs go to `data/processed/`, and the script that makes them goes to `src/data/`, so anyone can rebuild them.
