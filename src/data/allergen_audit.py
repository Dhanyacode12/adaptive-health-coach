"""Allergen audit (safety-rules.md §4.4): compare reference labels with the word-list detector.

    uv run python -m src.data.allergen_audit

Inputs:  data/processed/allergen_sample.csv (from allergen_sample.py)
         data/audit/allergen-labels.csv (reference labels: drafted by Claude, checked by a team member)
Output:  printed misses per allergen + data/processed/allergen_audit_result.csv
"""

from pathlib import Path

import pandas as pd

from src.safety.allergens import ALLERGENS, detect

SAMPLE = Path("data/processed/allergen_sample.csv")
LABELS = Path("data/audit/allergen-labels.csv")
OUT = Path("data/processed/allergen_audit_result.csv")


def main() -> None:
    s = pd.read_csv(SAMPLE)
    lab = pd.read_csv(LABELS, dtype={"unclear": str, "checked_by": str, "correction": str}).drop(columns=["name"])
    df = s.merge(lab, on="id")
    rows, misses, extras = [], {a: 0 for a in ALLERGENS}, {a: 0 for a in ALLERGENS}
    for r in df.itertuples():
        found = detect(r.ingredients.split("; "))
        truth = {a for a in ALLERGENS if getattr(r, a) == 1}
        for a in truth - found:
            misses[a] += 1
        for a in found - truth:
            extras[a] += 1
        rows.append({"id": r.id, "name": r.name, "missed": " ".join(sorted(truth - found)),
                     "extra": " ".join(sorted(found - truth))})
    pd.DataFrame(rows).to_csv(OUT, index=False)
    print(f"{len(df)} recipes compared")
    print(f"{'allergen':<12}{'in labels':>10}{'missed':>8}{'extra':>7}")
    for a in ALLERGENS:
        print(f"{a:<12}{int(df[a].sum()):>10}{misses[a]:>8}{extras[a]:>7}")
    print(f"total missed: {sum(misses.values())} · total extra (over-blocking): {sum(extras.values())}")
    for r in rows:
        if r["missed"]:
            print(f"  MISSED {r['id']} {r['name']}: {r['missed']}")


if __name__ == "__main__":
    main()
