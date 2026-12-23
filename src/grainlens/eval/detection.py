"""Detection metrics with an independent implementation (pycocotools) plus tray counting helpers.

Boxes are normalised YOLO (xc, yc, w, h). IoU is invariant to per-axis scaling, so scaling every box to a
1000x1000 canvas gives the same IoUs as the real pixel boxes.
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path

from ..data.groups import CLASSES

S = 1000.0


def load_yolo_gt(labels_dir: Path) -> dict[str, list[dict]]:
    out = {}
    for f in sorted(Path(labels_dir).glob("*.txt")):
        boxes = []
        for line in f.read_text().splitlines():
            p = line.split()
            if len(p) == 5:
                boxes.append({"cls": CLASSES[int(p[0])], "box": [float(x) for x in p[1:]]})
        out[f.stem] = boxes
    return out


def gt_counts(gt: dict[str, list[dict]]) -> dict[str, dict[str, int]]:
    return {k: dict(Counter(b["cls"] for b in v)) for k, v in gt.items()}


def _xywh(box):
    xc, yc, w, h = box
    return [(xc - w / 2) * S, (yc - h / 2) * S, w * S, h * S]


def coco_metrics(gt: dict[str, list[dict]], preds: dict[str, list[dict]]) -> dict:
    """mAP50, mAP50-95 and per-class AP50 over the images present in `gt`."""
    import contextlib
    import io

    import numpy as np
    from pycocotools.coco import COCO
    from pycocotools.cocoeval import COCOeval

    keys = sorted(gt)
    img_id = {k: i + 1 for i, k in enumerate(keys)}
    cat_id = {c: i + 1 for i, c in enumerate(CLASSES)}
    images = [{"id": img_id[k], "width": int(S), "height": int(S)} for k in keys]
    anns, dets = [], []
    for k in keys:
        for b in gt[k]:
            x, y, w, h = _xywh(b["box"])
            anns.append({"id": len(anns) + 1, "image_id": img_id[k], "category_id": cat_id[b["cls"]],
                         "bbox": [x, y, w, h], "area": w * h, "iscrowd": 0})
        for d in preds.get(k, []):
            dets.append({"image_id": img_id[k], "category_id": cat_id[d["cls"]], "bbox": _xywh(d["box"]),
                         "score": d["conf"]})
    ds = {"images": images, "annotations": anns, "categories": [{"id": v, "name": k} for k, v in cat_id.items()]}
    with contextlib.redirect_stdout(io.StringIO()):
        coco = COCO()
        coco.dataset = ds
        coco.createIndex()
        if not dets:
            return {"mAP50": 0.0, "mAP50_95": 0.0, "AP50_per_class": {c: 0.0 for c in CLASSES}}
        res = coco.loadRes(dets)
        ev = COCOeval(coco, res, "bbox")
        ev.params.maxDets = [1, 10, 1000]   # COCO default caps at 100 per image; trays can hold more kernels
        ev.evaluate()
        ev.accumulate()
        ev.summarize()
    prec = ev.eval["precision"]  # [T, R, K, A, M]
    ap50 = {}
    for c, cid in cat_id.items():
        k = cid - 1
        p = prec[0, :, k, 0, -1]
        p = p[p > -1]
        ap50[c] = float(p.mean()) if p.size else float("nan")
    valid = [v for v in ap50.values() if v == v]
    # mAP50-95 computed here: ev.stats[0] looks up maxDets=100, which we replaced, and returns -1.
    ap_all = []
    for cid in cat_id.values():
        p = prec[:, :, cid - 1, 0, -1]
        p = p[p > -1]
        if p.size:
            ap_all.append(float(p.mean()))
    return {"mAP50": float(np.mean(valid)) if valid else float("nan"),
            "mAP50_95": float(np.mean(ap_all)) if ap_all else float("nan"), "AP50_per_class": ap50}


def iou_xywh(a, b) -> float:
    ax1, ay1, ax2, ay2 = a[0] - a[2] / 2, a[1] - a[3] / 2, a[0] + a[2] / 2, a[1] + a[3] / 2
    bx1, by1, bx2, by2 = b[0] - b[2] / 2, b[1] - b[3] / 2, b[0] + b[2] / 2, b[1] + b[3] / 2
    iw, ih = max(0.0, min(ax2, bx2) - max(ax1, bx1)), max(0.0, min(ay2, by2) - max(ay1, by1))
    inter = iw * ih
    union = a[2] * a[3] + b[2] * b[3] - inter
    return inter / union if union > 0 else 0.0


def merge_overlaps(dets: list[dict], iou_thr: float = 0.5, min_conf: float = 0.0) -> list[dict]:
    """Class-agnostic greedy NMS: one kernel -> one detection (highest confidence wins).

    Needed for counting because per-class NMS can leave two class labels on the same kernel.
    The legacy system used a severity-priority rule instead; that variant is a planned ablation.
    """
    keep = []
    for d in sorted((x for x in dets if x["conf"] >= min_conf), key=lambda x: -x["conf"]):
        if all(iou_xywh(d["box"], k["box"]) < iou_thr for k in keep):
            keep.append(d)
    return keep
