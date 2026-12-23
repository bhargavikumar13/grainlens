"""One-photo pipeline: detect kernels -> merge overlaps -> count -> FAQ grade -> overlay.

Counts are a COUNT-BASED proxy; the FCI limits are defined by weight. The weight model is not built yet.
"""
from __future__ import annotations

from ..data.groups import CLASSES
from ..eval.detection import merge_overlaps
from ..grading.faq import grade_counts
from ..grading.is16518 import grade_is16518

COLORS = {"healthy": (46, 160, 67), "FM": (140, 90, 40), "shriveled": (230, 160, 20), "fungus": (200, 30, 200),
          "broken": (30, 110, 230), "immature": (240, 220, 40), "damage": (220, 40, 40),
          "weeveled": (20, 190, 200), "discolored": (120, 60, 200)}
LABELS = {"foreign_matter": "Foreign matter", "damaged": "Damaged", "discolored": "Discolored",
          "shriveled_immature": "Shriveled + immature", "weevilled": "Weevilled",
          "broken": "Broken (not graded)"}


def detect(model, image, imgsz: int = 1280, conf: float = 0.25, iou: float = 0.6) -> list[dict]:
    """Run an ultralytics YOLO model on a PIL image or path; returns normalised detections."""
    r = model.predict(image, imgsz=imgsz, conf=conf, iou=iou, max_det=1000, verbose=False)[0]
    return [{"cls": CLASSES[int(c)], "conf": float(s), "box": [float(v) for v in b]}
            for c, s, b in zip(r.boxes.cls.tolist(), r.boxes.conf.tolist(), r.boxes.xywhn.tolist())]


def report(dets: list[dict], min_conf: float = 0.25, merge_iou: float = 0.5, floor: float = 0.0) -> dict:
    """Count and grade detections. `floor` > 0 reproduces the legacy rule: detections between min_conf and floor are
    counted as healthy instead of dropped (used only to test how much a verdict depends on low-confidence boxes)."""
    kept = merge_overlaps(dets, merge_iou, min_conf)
    if floor > 0:
        kept = [{**d, "cls": "healthy"} if d["conf"] < floor and d["cls"] not in ("healthy", "FM") else d for d in kept]
    counts: dict[str, int] = {}
    for d in kept:
        counts[d["cls"]] = counts.get(d["cls"], 0) + 1
    g = grade_counts(counts)
    rows = []
    for ref, r in g.refractions.items():
        status = "not graded" if r.passed is None else ("PASS" if r.passed else "FAIL")
        rows.append([LABELS.get(ref, ref), r.count, r.percent, "nil" if r.limit == 0 else ("-" if r.limit is None else r.limit), status])
    warnings = []
    if counts.get("fungus"):
        warnings.append(f"Visible mould suspected on {counts['fungus']} kernel(s). The standard asks for maize free from "
                        "moulds (IS 16518:2018 cl. 4.1(c)); these kernels also count toward the damaged limit.")
    isg = grade_is16518(counts)
    return {"detections": kept, "counts": counts, "rows": rows, "passed": g.passed, "failing": g.failing, "warnings": warnings,
            "n_kernels": g.n_kernels, "n_foreign": g.n_foreign,
            "is16518": {"grade": isg.grade, "label": isg.label, "percents": isg.percents}}


def draw_overlay(image, dets: list[dict], max_side: int = 1600):
    from PIL import Image, ImageDraw

    im = image.convert("RGB")
    s = min(1.0, max_side / max(im.size))
    if s < 1.0:
        im = im.resize((round(im.width * s), round(im.height * s)), Image.BILINEAR)
    dr = ImageDraw.Draw(im)
    W, H = im.size
    for d in dets:
        xc, yc, w, h = d["box"]
        x1, y1, x2, y2 = (xc - w / 2) * W, (yc - h / 2) * H, (xc + w / 2) * W, (yc + h / 2) * H
        col = COLORS.get(d["cls"], (255, 255, 255))
        dr.rectangle([x1, y1, x2, y2], outline=col, width=max(2, W // 500))
        if d["cls"] != "healthy":   # label only the non-healthy kernels so the picture stays readable
            dr.text((x1 + 2, max(0, y1 - 12)), f"{d['cls']} {d['conf']:.2f}", fill=col)
    return im
