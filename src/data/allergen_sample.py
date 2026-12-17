"""Draw the allergen-audit sample from Food.com (safety-rules.md §4.4).

Fixed seed, so anyone can rebuild the same 100 recipes:
    uv run python -m src.data.allergen_sample
Reads data/raw/foodcom/RAW_recipes.csv, writes data/processed/allergen_sample.csv
(local only: recipe texts stay out of git, licence "© original authors").
"""

import ast
from pathlib import Path

import pandas as pd

RAW = Path("data/raw/foodcom/RAW_recipes.csv")
OUT = Path("data/processed/allergen_sample.csv")
SEED = 20261217
N = 100


def main() -> None:
    df = pd.read_csv(RAW, usecols=["id", "name", "ingredients"])
    sample = df.sample(n=N, random_state=SEED).sort_values("id")
    sample["ingredients"] = sample["ingredients"].map(lambda s: "; ".join(ast.literal_eval(s)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    sample.to_csv(OUT, index=False)
    print(f"{len(sample)} recipes → {OUT}")


if __name__ == "__main__":
    main()
