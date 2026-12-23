"""Build the group-aware split. Usage: python scripts/make_split.py [--seed 0] [--time-gap 300]

Writes data/splits.csv (path, orig_name, group_id, split) and prints a summary.
Reads only the committed manifest; no images needed.
"""
import argparse
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from grainlens.data.groups import (CLASSES, assign_splits, build_groups, leakage_report,  # noqa: E402
                                   load_manifest, load_pairs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--time-gap", type=int, default=300)
    ap.add_argument("--seq-gap", type=int, default=2)
    a = ap.parse_args()

    rows = load_manifest(ROOT / "data/manifest.csv")
    pairs = load_pairs(ROOT / "data/near_duplicate_pairs.csv")
    groups = build_groups(rows, pairs, a.seq_gap, a.time_gap)
    asg = assign_splits(rows, groups, seed=a.seed)

    gid = {i: n for n, g in enumerate(groups) for i in g}
    with open(ROOT / "data/splits.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["path", "orig_name", "group_id", "split", "original_split"])
        for i, r in enumerate(rows):
            w.writerow([r["path"], r["orig_name"], gid[i], asg[i], r["split"]])

    sizes = sorted((len(g) for g in groups), reverse=True)
    print(f"{len(rows)} images -> {len(groups)} groups; largest {sizes[:6]}")
    print("leakage:", leakage_report(rows, asg, pairs))
    imgs, kern, mixed = Counter(), defaultdict(Counter), Counter()
    for i, r in enumerate(rows):
        s = asg[i]
        imgs[s] += 1
        kern[s].update(r["cc"])
        mixed[s] += r["n_classes"] >= 3
    print(f"{'split':<7}{'imgs':>6}{'mixed':>7}  " + " ".join(f"{c[:6]:>7}" for c in CLASSES))
    for s in ("train", "valid", "test"):
        print(f"{s:<7}{imgs[s]:>6}{mixed[s]:>7}  " + " ".join(f"{kern[s][c]:>7}" for c in CLASSES))


if __name__ == "__main__":
    main()
