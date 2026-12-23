"""Tray-level evaluation: predicted detections vs labeled counts, with bootstrap CIs over images.

Predictions format (one JSON file): {image_key: [{"cls": "healthy", "conf": 0.91}, ...]}
Ground truth: {image_key: {"healthy": 31, "FM": 2, ...}} (from the manifest class_counts).
Detection mAP is computed elsewhere with an independent library; this module only checks the
grading outcome, which is what the product is judged on.
"""
from __future__ import annotations

import random
from collections import Counter

from ..grading.faq import grade_counts


def counts_from_detections(dets: list[dict], conf_floor: float = 0.0, fallback: str = "healthy",
                           min_conf: float = 0.0) -> dict[str, int]:
    """Class counts from detections.

    Detections below `min_conf` are discarded (the operating threshold). Detections between `min_conf`
    and `conf_floor` are NOT dropped but counted as `fallback`, which reproduces the legacy 0.6
    'low confidence = healthy' rule when conf_floor=0.6.
    """
    c = Counter()
    for d in dets:
        if d["conf"] < min_conf:
            continue
        c[d["cls"] if d["conf"] >= conf_floor else fallback] += 1
    return dict(c)


def tray_metrics(pred: dict[str, int], gt: dict[str, int]) -> dict:
    gp, gg = grade_counts(pred), grade_counts(gt)
    out = {"verdict_agree": gp.passed == gg.passed, "pred_pass": gp.passed, "gt_pass": gg.passed}
    for ref, r in gg.refractions.items():
        out[f"err_{ref}"] = gp.refractions[ref].percent - r.percent  # signed, percentage points
    out["near_limit"] = any(
        r.limit and abs(r.percent - r.limit) <= 0.5 * r.limit for r in gg.refractions.values())
    return out


def bootstrap_ci(values: list[float], stat=lambda v: sum(v) / len(v), n: int = 2000, seed: int = 0, alpha: float = 0.05):
    """Percentile bootstrap over images (resample trays with replacement)."""
    rng = random.Random(seed)
    k = len(values)
    s = sorted(stat([values[rng.randrange(k)] for _ in range(k)]) for _ in range(n))
    return stat(values), s[int(alpha / 2 * n)], s[int((1 - alpha / 2) * n) - 1]


def evaluate(preds: dict[str, list[dict]], gts: dict[str, dict[str, int]], conf_floor: float = 0.0,
             min_conf: float = 0.0) -> dict:
    keys = sorted(set(preds) & set(gts))
    rows = [tray_metrics(counts_from_detections(preds[k], conf_floor, min_conf=min_conf), gts[k]) for k in keys]
    res = {"n_trays": len(rows)}
    agree = [1.0 if r["verdict_agree"] else 0.0 for r in rows]
    res["verdict_agreement"] = bootstrap_ci(agree)
    # a missed fail (predicted pass, truly fail) is the costly error for a quality grader
    gt_fail = [r for r in rows if not r["gt_pass"]]
    if gt_fail:
        res["missed_fail_rate"] = bootstrap_ci([1.0 if r["pred_pass"] else 0.0 for r in gt_fail])
    gt_pass = [r for r in rows if r["gt_pass"]]
    res["n_gt_fail"], res["n_gt_pass"] = len(gt_fail), len(gt_pass)
    if gt_pass:
        # a false fail (predicted fail, truly pass) rejects good grain
        res["false_fail_rate"] = bootstrap_ci([0.0 if r["pred_pass"] else 1.0 for r in gt_pass])
    near = [r for r in rows if r["near_limit"]]
    if near:
        res["verdict_agreement_near_limit"] = bootstrap_ci([1.0 if r["verdict_agree"] else 0.0 for r in near])
        res["n_near_limit"] = len(near)
    for k in rows[0]:
        if k.startswith("err_"):
            res[k.replace("err_", "mean_err_")] = bootstrap_ci([r[k] for r in rows])
    return res


def floor_sweep(preds, gts, floors=(0.0, 0.25, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9), min_conf: float = 0.0) -> list[dict]:
    """How the legacy 'low confidence counts as healthy' rule shifts verdicts."""
    out = []
    for f in floors:
        r = evaluate(preds, gts, f, min_conf)
        out.append({"conf_floor": f, "verdict_agreement": r["verdict_agreement"][0],
                    "missed_fail_rate": r.get("missed_fail_rate", (float("nan"),))[0],
                    "false_fail_rate": r.get("false_fail_rate", (float("nan"),))[0]})
    return out
