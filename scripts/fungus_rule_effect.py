"""How many labeled trays change verdict if fungus counts as 'damaged' (current) vs a separate nil limit (legacy)?"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from grainlens.grading.faq import grade_counts  # noqa: E402

split = {r["path"]: r["split"] for r in csv.DictReader(open(ROOT / "data/splits.csv"))}
legacy = ROOT / "configs/variants/fungus_nil"
tot = {}
for r in csv.DictReader(open(ROOT / "data/manifest.csv")):
    if not r["class_counts"]:
        continue
    cc = {k: int(v) for k, v in (p.rsplit(":", 1) for p in r["class_counts"].split(";"))}
    a, b = grade_counts(cc).passed, grade_counts(cc, config_dir=legacy).passed
    t = tot.setdefault(split[r["path"]], {"n": 0, "has_fungus": 0, "flip_fail_to_pass": 0, "flip_pass_to_fail": 0})
    t["n"] += 1
    t["has_fungus"] += "fungus" in cc
    t["flip_fail_to_pass"] += (not b) and a
    t["flip_pass_to_fail"] += b and (not a)
for s, t in tot.items():
    print(s, t)
