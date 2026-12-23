"""Build data/yolo_kiw: our training split plus 1,000 Kiwoli single-kernel images with pseudo-labelled classes.

Plan: docs/kiwoli_finetune_plan.md. Healthy -> healthy; Unhealthy -> the frozen baseline's highest-confidence
non-healthy, non-FM prediction overlapping the box at IoU >= 0.3, else damage.
Usage: python scripts/prepare_kiwoli_train.py --weights runs/yolo11l_1280_s0/weights/best.pt \
           --images data/ext_kiwoli/train_img --labels data/ext_kiwoli/labels --list docs/train1000.txt
"""
import argparse, collections, json, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from grainlens.data.groups import CLASSES  # noqa: E402
from grainlens.eval.detection import iou_xywh  # noqa: E402

ap = argparse.ArgumentParser()
for k in ("weights", "images", "labels", "list"):
    ap.add_argument("--" + k, required=True)
ap.add_argument("--out", default=str(ROOT / "data/yolo_kiw"))
a = ap.parse_args()

from PIL import Image, ImageOps  # noqa: E402
from ultralytics import YOLO  # noqa: E402
from grainlens.infer.pipeline import detect  # noqa: E402

out = Path(a.out).resolve()
img_out, lab_out = out / "kiwoli_train" / "images", out / "kiwoli_train" / "labels"
img_out.mkdir(parents=True, exist_ok=True); lab_out.mkdir(parents=True, exist_ok=True)
m = YOLO(a.weights)
stems = [s for s in Path(a.list).read_text().split() if s]
tally = collections.Counter()
for s in stems:
    src = Path(a.images) / f"{s}.jpg"
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    dets = [d for d in detect(m, im, imgsz=1280, conf=0.05) if d["cls"] not in ("healthy", "FM")]
    lines = []
    for l in (Path(a.labels) / f"{s}.txt").read_text().splitlines():
        p = l.split()
        if not p:
            continue
        box = [float(x) for x in p[1:5]]
        if int(p[0]) == 0:
            c = "healthy"; tally["healthy"] += 1
        else:
            cand = [d for d in dets if iou_xywh(d["box"], box) >= 0.3]
            c = max(cand, key=lambda d: d["conf"])["cls"] if cand else "damage"
            tally[("pseudo:" if cand else "fallback:") + c] += 1
        lines.append(f"{CLASSES.index(c)} " + " ".join(f"{x:.6f}" for x in box))
    shutil.copy(src, img_out / src.name)
    (lab_out / f"{s}.txt").write_text("\n".join(lines) + "\n")

base = (ROOT / "data/yolo").resolve()
names = "\n".join(f"  {i}: {c}" for i, c in enumerate(CLASSES))
(out / "data.yaml").write_text(f"train:\n  - {base}/train/images\n  - {img_out}\nval: {base}/valid/images\n"
                               f"test: {base}/test/images\nnames:\n{names}\n")
(out / "label_tally.json").write_text(json.dumps(tally, indent=1))
print(len(stems), "images;", dict(tally))
