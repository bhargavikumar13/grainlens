"""Re-label saved detector predictions with the crop classifier and write them in the same JSON schema, so the
existing scripts (eval_run.py, confusion.py) score the two-stage system unchanged.

Usage: python scripts/eval_two_stage.py --preds runs/yolo11l_1280_s0/preds_test.json --images data/yolo/test/images \
          --cls runs/cls_yolo11s_224_s0/weights/best.pt --out runs/two_stage_s0/preds_test.json
"""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from grainlens.eval.detection import merge_overlaps  # noqa: E402
from grainlens.infer.two_stage import reclassify  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--preds", required=True)
ap.add_argument("--images", required=True)
ap.add_argument("--cls", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--min-conf", type=float, default=0.25)
ap.add_argument("--imgsz", type=int, default=224)
a = ap.parse_args()
from ultralytics import YOLO  # noqa: E402

model = YOLO(a.cls)


def classify(crops):
    res = model.predict(crops, imgsz=a.imgsz, verbose=False)
    return [(model.names[int(r.probs.top1)], float(r.probs.top1conf)) for r in res]


preds = json.loads(Path(a.preds).read_text())
out = {}
for n, (stem, dets) in enumerate(preds.items()):
    files = list(Path(a.images).glob(stem + ".*"))
    kept = merge_overlaps(dets, 0.5, a.min_conf)
    out[stem] = reclassify(Image.open(files[0]).convert("RGB"), kept, classify) if files and kept else kept
    if n % 20 == 0:
        print(n, len(preds), flush=True)
Path(a.out).parent.mkdir(parents=True, exist_ok=True)
Path(a.out).write_text(json.dumps(out))
print("wrote", a.out)
