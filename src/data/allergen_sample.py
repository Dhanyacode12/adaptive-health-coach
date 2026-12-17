"""Draw the allergen-audit sample from Food.com (safety-rules.md §4.4).

Fixed seed per round, so anyone can rebuild the same 100 recipes:
    uv run python -m src.data.allergen_sample          # round 1
    uv run python -m src.data.allergen_sample 2        # round 2: fresh recipes, none from round 1
Reads data/raw/foodcom/RAW_recipes.csv, writes data/processed/allergen_sample[_r2].csv
(local only: recipe texts stay out of git, licence "© original authors").
"""

import ast
import sys
from pathlib import Path

import pandas as pd

RAW = Path("data/raw/foodcom/RAW_recipes.csv")
SEEDS = {1: 20261217, 2: 20261218}
N = 100


def out_path(rnd: int) -> Path:
    return Path("data/processed/allergen_sample.csv" if rnd == 1 else f"data/processed/allergen_sample_r{rnd}.csv")


def main(rnd: int = 1) -> None:
    df = pd.read_csv(RAW, usecols=["id", "name", "ingredients"])
    for earlier in range(1, rnd):  # never reuse recipes from earlier rounds
        df = df[~df.id.isin(pd.read_csv(out_path(earlier)).id)]
    sample = df.sample(n=N, random_state=SEEDS[rnd]).sort_values("id")
    OUT = out_path(rnd)
    sample["ingredients"] = sample["ingredients"].map(lambda s: "; ".join(ast.literal_eval(s)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    sample.to_csv(OUT, index=False)
    print(f"{len(sample)} recipes → {OUT}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
