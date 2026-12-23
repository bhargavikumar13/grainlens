"""Verdicts that admit uncertainty: PASS / FAIL only when the answer does not depend on shaky detections, else REVIEW.

Two ways to get the "shaky" view:
- single model: grade once trusting every detection >= min_conf, once trusting only detections >= floor_high.
- several models (seeds): a defect that not every model agrees on is shaky ("consensus_detections").
Motivation: on four phone-photo plates the verdict flipped with the confidence floor (reports/plate_check.md).
"""
from __future__ import annotations

from ..eval.detection import iou_xywh, merge_overlaps
from .pipeline import report


def review_verdict(low: dict, high: dict) -> dict:
    """Combine a 'trust everything' report and a 'trust only confident detections' report."""
    fl, fh = set(low["failing"]), set(high["failing"])
    if low["passed"] == high["passed"] and fl == fh:
        status = "PASS" if low["passed"] else "FAIL"
    else:
        status = "REVIEW"
    gl, gh = low["is16518"]["grade"], high["is16518"]["grade"]
    return {"status": status, "failing_if_all_trusted": sorted(fl), "failing_if_only_confident": sorted(fh),
            "disputed": sorted(fl ^ fh),
            # IS 16518 grade under both views; "stable" only when they agree (a grade that moves is not a result)
            "is_grade_if_all_trusted": gl, "is_grade_if_only_confident": gh, "is_grade_stable": gl == gh}


def review_single(dets: list[dict], min_conf: float = 0.25, floor_high: float = 0.7) -> dict:
    low = report(dets, min_conf=min_conf)
    high = report(dets, min_conf=min_conf, floor=floor_high)
    return {"low": low, "high": high, **review_verdict(low, high)}


def consensus_detections(per_model: list[list[dict]], min_conf: float = 0.25, merge_iou: float = 0.5,
                         match_iou: float = 0.5) -> tuple[list[dict], list[dict]]:
    """Fuse detections from several models. Returns (majority, unanimous):
    majority  - each kernel takes the class most models gave it (a defect needs MORE than half the models);
    unanimous - same, but a defect class that not every model gave is reported as healthy (shaky flag ignored)."""
    n = len(per_model)
    merged = [merge_overlaps(d, merge_iou, min_conf) for d in per_model]
    used = [set() for _ in merged]
    majority, unanimous = [], []
    for mi, dets in enumerate(merged):
        for di, d in enumerate(dets):
            if di in used[mi]:
                continue
            group = [d]
            used[mi].add(di)
            for mj in range(mi + 1, n):
                best, bj = 0.0, None
                for dj, e in enumerate(merged[mj]):
                    if dj in used[mj]:
                        continue
                    o = iou_xywh(d["box"], e["box"])
                    if o > best:
                        best, bj = o, dj
                if bj is not None and best >= match_iou:
                    used[mj].add(bj)
                    group.append(merged[mj][bj])
            votes: dict[str, list[float]] = {}
            for g in group:
                votes.setdefault(g["cls"], []).append(g["conf"])
            cls = max(votes, key=lambda c: (len(votes[c]), sum(votes[c]) / len(votes[c])))
            if cls not in ("healthy", "FM") and len(votes[cls]) * 2 <= n:
                cls = "healthy"           # a defect flagged by at most half the models is not a majority call
                votes.setdefault(cls, [g["conf"] for g in group])
            conf = sum(votes[cls]) / len(votes[cls])
            box = group[0]["box"]
            row = {"cls": cls, "conf": conf, "box": box, "support": len(votes[cls]), "n_models": n}
            majority.append(row)
            shaky = cls not in ("healthy", "FM") and (len(votes[cls]) < n or len(group) < n)
            unanimous.append({**row, "cls": "healthy"} if shaky else row)
    return majority, unanimous


def review_consensus(per_model: list[list[dict]], min_conf: float = 0.25) -> dict:
    maj, una = consensus_detections(per_model, min_conf)
    low = report(maj, min_conf=0.0)       # already thresholded and merged
    high = report(una, min_conf=0.0)
    return {"low": low, "high": high, **review_verdict(low, high)}
