"""Cut every labeled kernel out of the full-resolution photos into a classification dataset.

Layout (ultralytics classify): <out>/{train,val,test}/<class>/<image>_<k>.jpg  (valid -> val), plus manifest.csv.
Splits come from the group-aware YOLO dataset, so no physical sample appears in two splits.
Usage: python scripts/extract_crops.py --yolo data/yolo --out data/crops [--pad 0.15]
"""
import argparse
import csv
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from grainlens.data.crops import crop_window  # noqa: E402
from grainlens.data.groups import CLASSES  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--yolo", default="data/yolo")
ap.add_argument("--out", default="data/crops")
ap.add_argument("--pad", type=float, default=0.15)
a = ap.parse_args()
yolo, out = Path(a.yolo), Path(a.out)
rows, skipped = [], 0
for split in ("train", "valid", "test"):
    dst_split = "val" if split == "valid" else split
    for lab in sorted((yolo / split / "labels").glob("*.txt")):
        imgs = list((yolo / split / "images").glob(lab.stem + ".*"))
        if not imgs:
            continue
        im = Image.open(imgs[0]).convert("RGB")
        W, H = im.size
        for k, line in enumerate(lab.read_text().splitlines()):
            p = line.split()
            if len(p) != 5:
                continue
            win = crop_window([float(v) for v in p[1:]], W, H, a.pad)
            if win is None:
                skipped += 1
                continue
            cls = CLASSES[int(p[0])]
            d = out / dst_split / cls
            d.mkdir(parents=True, exist_ok=True)
            name = f"{lab.stem}_{k}.jpg"
            im.crop(win).save(d / name, quality=95)
            rows.append([dst_split, cls, lab.stem, k, *win])
(out).mkdir(parents=True, exist_ok=True)
with open(out / "manifest.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["split", "cls", "image", "k", "x1", "y1", "x2", "y2"]); w.writerows(rows)
print(f"{len(rows)} crops, {skipped} skipped (too small)")
for s in ("train", "val", "test"):
    print(s, {c: sum(1 for r in rows if r[0] == s and r[1] == c) for c in CLASSES})
