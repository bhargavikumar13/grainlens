"""Write data/splits_original.csv: the dataset's ORIGINAL (leaky) split, for the leak check only.

Plan: docs/leak_check_plan.md. Same rows as data/splits.csv with `split` replaced by `original_split`.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(ROOT / "data/splits.csv")))
with open(ROOT / "data/splits_original.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    for r in rows:
        orig = next(v for k, v in r.items() if k.startswith("original") and k.endswith("split"))
        w.writerow({**r, "split": orig})
print(len(rows), "rows ->", ROOT / "data/splits_original.csv")
