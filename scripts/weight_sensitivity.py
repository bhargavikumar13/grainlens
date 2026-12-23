"""Weight-bias sensitivity report (no measured weights available; see module docstring).

Usage: python scripts/weight_sensitivity.py [--trays 2000] [--out reports/weight_sensitivity.md]
"""
import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from grainlens.eval.sensitivity import SWEEP, analytic_table, flip_rates, virtual_trays  # noqa: E402
from grainlens.grading.faq import grade_counts, load_config  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--trays", type=int, default=2000)
ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--out", default=str(ROOT / "reports/weight_sensitivity.md"))
a = ap.parse_args()

classes, limits, _ = load_config()
trays = virtual_trays(a.trays, seed=a.seed)
base_pass = sum(grade_counts(t).passed for t in trays) / len(trays)

L = ["# Weight-bias sensitivity (assumption sweep, not a measurement)", "",
     "No per-defect kernel weights were measured. Weight factors are relative to a healthy kernel (1.0) and are",
     "swept over a wide range (0.3 to 1.5). Source status of that range:", "",
     "- weevilled: partly supported. One lab infestation study (two varieties) reports sample weight loss of about two thirds of",
     "  the infested share (26.12% loss at 39.01% infestation; 16.88% at 25.80%; Rashid et al. 2021, Pak. J. Agri. Sci.",
     "  58:1169). That is about 0.65 to 0.67 of an infested kernel's weight lost, i.e. a weight factor near 0.33,",
     "  the bottom of the swept range. Stored-grain lab data on one set of varieties, not the visual weevilled class.",
     "- damaged, discolored, shriveled, immature: NO source found. Factors for these classes are assumptions.",
     "  The wide range exists to show how much the verdict depends on them, not to claim a value.", "",
     f"Virtual trays: {a.trays} x 300 kernels, defect shares drawn uniformly in [0, 2 x limit] per refraction "
     f"(seed {a.seed}). Count-based pass rate: {base_pass:.1%}.", "",
     "## Where a verdict flips: count share at which the mass share reaches the limit", "",
     "| refraction | limit % | weight factor | critical count % | shift (pts) |", "|---|---|---|---|---|"]
for r in analytic_table(limits):
    if r["weight_factor"] in (0.5, 0.7, 1.0, 1.3):
        L.append(f"| {r['refraction']} | {r['limit_pct']} | {r['weight_factor']} | {r['critical_count_pct']} | {r['shift_pts']:+} |")

L += ["", "## Share of virtual trays whose verdict flips when ONE class's weight changes", "",
      "Overall verdict = worst parameter, so a flip in one refraction is hidden whenever another refraction",
      "also fails. Virtual trays are drawn around every limit at once, so most fail somewhere regardless",
      "(the overall rows understate exposure); the per-refraction table below is the cleaner view.", "",
      "| class | " + " | ".join(str(w) for w in SWEEP) + " |", "|---|" + "---|" * len(SWEEP)]
csv_rows = []
for c in ("damage", "discolored", "shriveled", "immature", "weeveled"):
    fr = flip_rates(trays, c)
    csv_rows += fr
    L.append(f"| {c} | " + " | ".join(f"{r['flip_rate']:.1%}" for r in fr) + " |")

L += ["", "## Same sweep, flips of the affected refraction's own pass/fail", "",
      "| class | " + " | ".join(str(w) for w in SWEEP) + " |", "|---|" + "---|" * len(SWEEP)]
for c in ("damage", "discolored", "shriveled", "immature", "weeveled"):
    fr = [r for r in csv_rows if r["class"] == c]
    L.append(f"| {c} | " + " | ".join(f"{r['refraction_flip_rate']:.1%}" for r in fr) + " |")

Path(a.out).parent.mkdir(parents=True, exist_ok=True)
Path(a.out).write_text("\n".join(L) + "\n")
with open(Path(a.out).with_suffix(".csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(csv_rows[0]))
    w.writeheader()
    w.writerows(csv_rows)
print("\n".join(L))
