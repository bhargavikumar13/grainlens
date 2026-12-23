"""Run a trained detector over a split and save every detection (low confidence, for mAP and tray grading).

Usage: python scripts/predict.py --weights runs/yolo11l_1280_s0/weights/best.pt \
           --images data/yolo/valid/images --out runs/yolo11l_1280_s0/preds_valid.json [--imgsz 1280]
Output JSON: {image_stem: [{"cls": name, "conf": float, "box": [xc, yc, w, h] normalised}, ...]}
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from grainlens.data.groups import CLASSES  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--weights", required=True)
ap.add_argument("--images", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--imgsz", type=int, default=1280)
ap.add_argument("--conf", type=float, default=0.001)
ap.add_argument("--iou", type=float, default=0.6)
a = ap.parse_args()

from ultralytics import YOLO  # noqa: E402

model = YOLO(a.weights)
out = {}
files = sorted(p for p in Path(a.images).iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png"})
for i in range(0, len(files), 16):
    for r in model.predict([str(f) for f in files[i:i + 16]], imgsz=a.imgsz, conf=a.conf, iou=a.iou,
                           max_det=1000, verbose=False, stream=False):
        key = Path(r.path).stem
        out[key] = [{"cls": CLASSES[int(c)], "conf": float(s), "box": [float(v) for v in b]}
                    for c, s, b in zip(r.boxes.cls.tolist(), r.boxes.conf.tolist(), r.boxes.xywhn.tolist())]
Path(a.out).parent.mkdir(parents=True, exist_ok=True)
Path(a.out).write_text(json.dumps(out))
print(f"{len(out)} images, {sum(len(v) for v in out.values())} detections -> {a.out}")
