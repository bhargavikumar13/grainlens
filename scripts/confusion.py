"""Kernel-level confusion matrix: match each labeled kernel to the best overlapping prediction (IoU>=0.5).

Rows = labeled class, columns = predicted class, plus 'missed' (no prediction) and, for predictions, 'extra' (no label).
Predictions are merged class-agnostically at conf>=0.25 exactly as in grading. Also prints the refraction-level matrix.
Usage: python scripts/confusion.py --root <dir with data/yolo and runs/> --runs yolo11l_1280_s0 ... --split valid
"""
import argparse, json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from grainlens.data.groups import CLASSES  # noqa: E402
from grainlens.eval.detection import iou_xywh, load_yolo_gt, merge_overlaps  # noqa: E402

REFR = {"healthy": "healthy", "FM": "foreign_matter", "shriveled": "shriveled_immature", "immature": "shriveled_immature",
        "fungus": "damaged", "damage": "damaged", "discolored": "discolored", "weeveled": "weevilled", "broken": "broken"}


def match(gt, preds, iou_thr=0.5):
    pairs = sorted(((iou_xywh(g["box"], p["box"]), gi, pi) for gi, g in enumerate(gt) for pi, p in enumerate(preds)), reverse=True)
    ug, up, out = set(), set(), []
    for o, gi, pi in pairs:
        if o < iou_thr:
            break
        if gi in ug or pi in up:
            continue
        ug.add(gi); up.add(pi); out.append((gi, pi))
    return out, ug, up


def run(root: Path, run: str, split: str, min_conf=0.25):
    gt = load_yolo_gt(root / "data/yolo" / split / "labels")
    preds = json.load(open(root / "runs" / run / f"preds_{split}.json"))
    names = CLASSES + ["missed"]
    M = np.zeros((len(CLASSES), len(names)), int)
    extra = {c: 0 for c in CLASSES}
    for img, g in gt.items():
        p = merge_overlaps(preds.get(img, []), 0.5, min_conf)
        pairs, ug, up = match(g, p)
        for gi, pi in pairs:
            M[CLASSES.index(g[gi]["cls"]), CLASSES.index(p[pi]["cls"])] += 1
        for gi, gg in enumerate(g):
            if gi not in ug:
                M[CLASSES.index(gg["cls"]), -1] += 1
        for pi, pp in enumerate(p):
            if pi not in up:
                extra[pp["cls"]] += 1
    return M, extra


def refraction_matrix(M):
    refs = sorted(set(REFR.values()))
    R = np.zeros((len(refs), len(refs) + 1), int)
    for i, ci in enumerate(CLASSES):
        for j, cj in enumerate(CLASSES + ["missed"]):
            R[refs.index(REFR[ci]), (len(refs) if cj == "missed" else refs.index(REFR[cj]))] += M[i, j]
    return refs, R


def show(M, rows, cols):
    w = max(len(c) for c in cols) + 1
    print(" " * 12 + "".join(f"{c[:8]:>9}" for c in cols) + "   total  recall")
    for i, r in enumerate(rows):
        t = M[i].sum()
        print(f"{r[:11]:<12}" + "".join(f"{v:>9}" for v in M[i]) + f"{t:>8}  {M[i, i] / t if t else 0:.2f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--split", default="test")
    a = ap.parse_args()
    tot, ex = None, {c: 0 for c in CLASSES}
    for r in a.runs:
        M, e = run(Path(a.root), r, a.split)
        tot = M if tot is None else tot + M
        for c in e:
            ex[c] += e[c]
    print(f"== {a.split}: {len(a.runs)} run(s) summed ({', '.join(a.runs)}) ==")
    show(tot, CLASSES, CLASSES + ["missed"])
    print("unmatched predictions (no label) by predicted class:", ex)
    refs, R = refraction_matrix(tot)
    print("-- refraction level --")
    show(R, refs, refs + ["missed"])
