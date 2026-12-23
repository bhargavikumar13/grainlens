"""COCO export -> YOLO detection labels, laid out by the group-aware split.

The original train/valid/test folders are ignored as splits; each image goes to the split in
data/splits.csv. Images are symlinked (or copied) so nothing is duplicated on disk.
"""
from __future__ import annotations

import csv
import json
import os
import shutil
from pathlib import Path

from .groups import CLASSES


def load_coco_boxes(originals: Path) -> dict[str, dict]:
    """{ 'train/<file>': {'w':..,'h':..,'boxes':[(class_name, x, y, w, h), ...]} } over all three exports."""
    out = {}
    for split in ("train", "valid", "test"):
        jf = originals / split / "_annotations.coco.json"
        if not jf.exists():
            continue
        data = json.loads(jf.read_text())
        names = {c["id"]: c["name"] for c in data["categories"]}
        imgs = {im["id"]: im for im in data["images"]}
        for im in imgs.values():
            out[f"{split}/{im['file_name']}"] = {"w": im["width"], "h": im["height"], "boxes": []}
        for a in data["annotations"]:
            im = imgs[a["image_id"]]
            x, y, w, h = a["bbox"]
            out[f"{split}/{im['file_name']}"]["boxes"].append((names[a["category_id"]], x, y, w, h))
    return out


def yolo_line(cls_idx: int, x: float, y: float, w: float, h: float, W: int, H: int) -> str:
    x1, y1 = max(0.0, x), max(0.0, y)
    x2, y2 = min(float(W), x + w), min(float(H), y + h)
    bw, bh = x2 - x1, y2 - y1
    if bw <= 0 or bh <= 0:
        raise ValueError("empty box after clipping")
    return f"{cls_idx} {(x1 + bw / 2) / W:.6f} {(y1 + bh / 2) / H:.6f} {bw / W:.6f} {bh / H:.6f}"


def build_yolo_dataset(originals: Path, splits_csv: Path, out_dir: Path, copy: bool = False,
                       drop_unlabeled: bool = True) -> dict:
    boxes = load_coco_boxes(originals)
    cls_idx = {c: i for i, c in enumerate(CLASSES)}
    stats = {"images": 0, "boxes": 0, "skipped_boxes": 0, "missing_images": 0, "dropped_unlabeled": 0}
    dropped = []
    for row in csv.DictReader(open(splits_csv)):
        entry = boxes.get(row["path"])
        src = originals / row["path"]
        if entry is None or not src.exists():
            stats["missing_images"] += 1
            continue
        # Images with no annotations are NOT true negatives: visual spot checks showed many are maize trays
        # (fusarium/healthy series) that were simply never labeled. Training on them as background teaches
        # the detector that kernels are background, so they are left out (and listed in dropped_unlabeled.csv).
        if drop_unlabeled and not any(b[0] in cls_idx for b in entry["boxes"]):
            stats["dropped_unlabeled"] += 1
            dropped.append((row["path"], row["split"]))
            continue
        split = row["split"]
        img_dir, lab_dir = out_dir / split / "images", out_dir / split / "labels"
        img_dir.mkdir(parents=True, exist_ok=True)
        lab_dir.mkdir(parents=True, exist_ok=True)
        name = src.name
        dst = img_dir / name
        if not dst.exists():
            if copy:
                shutil.copy2(src, dst)
            else:
                os.symlink(src.resolve(), dst)
        lines = []
        for cname, x, y, w, h in entry["boxes"]:
            if cname not in cls_idx:  # the 'Corn' supercategory placeholder
                continue
            try:
                lines.append(yolo_line(cls_idx[cname], x, y, w, h, entry["w"], entry["h"]))
            except ValueError:
                stats["skipped_boxes"] += 1
        (lab_dir / (Path(name).stem + ".txt")).write_text("\n".join(lines) + ("\n" if lines else ""))
        stats["images"] += 1
        stats["boxes"] += len(lines)
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "dropped_unlabeled.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["path", "split"])
        w.writerows(dropped)
    names_block = "\n".join(f"  {i}: {c}" for i, c in enumerate(CLASSES))
    (out_dir / "data.yaml").write_text(
        f"path: {out_dir.resolve()}\ntrain: train/images\nval: valid/images\ntest: test/images\nnames:\n{names_block}\n")
    return stats
