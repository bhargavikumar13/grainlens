"""Build the YOLO dataset from the COCO export using data/splits.csv.

Usage: python scripts/prepare_yolo.py --originals /path/to/originals --out data/yolo [--copy]
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from grainlens.data.convert import build_yolo_dataset  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--originals", required=True)
ap.add_argument("--out", default=str(ROOT / "data/yolo"))
ap.add_argument("--splits", default=str(ROOT / "data/splits.csv"))
ap.add_argument("--keep-unlabeled", action="store_true", help="keep zero-annotation images as background")
ap.add_argument("--copy", action="store_true", help="copy images instead of symlinking")
a = ap.parse_args()
print(build_yolo_dataset(Path(a.originals), Path(a.splits), Path(a.out), a.copy, drop_unlabeled=not a.keep_unlabeled))
