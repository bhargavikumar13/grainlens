"""Sensitivity of FAQ pass/fail to per-class kernel weight assumptions.

We have NO measured per-defect kernel weights. So this does not estimate a bias; it measures how
wrong the weight assumptions would have to be to change a verdict, and how many trays sit close
enough to a limit to be exposed. Sweep ranges are assumptions to be replaced by cited literature values.
"""
from __future__ import annotations

import random

from ..grading.faq import grade_counts, load_config

SWEEP = [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.5]


def critical_count_share(limit_pct: float, w: float) -> float:
    """Count share (%) at which the mass share of a refraction with relative weight w hits the limit.

    mass share = w p / (1 - p + w p) = l  =>  p = l / (w (1 - l) + l)   (p, l as fractions).
    """
    l = limit_pct / 100.0
    return 100.0 * l / (w * (1 - l) + l)


def analytic_table(config_limits: dict[str, dict]) -> list[dict]:
    rows = []
    for ref, spec in config_limits.items():
        lim = spec["limit"]
        if not lim:
            continue
        for w in SWEEP:
            p = critical_count_share(lim, w)
            rows.append({"refraction": ref, "limit_pct": lim, "weight_factor": w,
                         "critical_count_pct": round(p, 2), "shift_pts": round(p - lim, 2)})
    return rows


def virtual_trays(n_trays: int, n_kernels: int = 300, seed: int = 0, config_dir=None) -> list[dict[str, int]]:
    """Virtual trays with defect shares drawn uniformly in [0, 2 x limit] per refraction, so trays
    cluster around the limits where the verdict is decided. Class shares inside a refraction are random."""
    rng = random.Random(seed)
    classes, limits, _ = load_config(config_dir) if config_dir else load_config()
    by_ref: dict[str, list[str]] = {}
    for c, spec in classes.items():
        if spec["refraction"]:
            by_ref.setdefault(spec["refraction"], []).append(c)
    out = []
    for _ in range(n_trays):
        t = {"healthy": 0}
        used = 0
        for ref, cs in by_ref.items():
            if ref in ("foreign_matter", "fungus", "broken"):
                continue
            lim = limits[ref]["limit"] or 0.0
            share = rng.uniform(0, 2 * lim) / 100.0
            k = round(share * n_kernels)
            for _ in range(k):
                c = rng.choice(cs)
                t[c] = t.get(c, 0) + 1
            used += k
        t["healthy"] = n_kernels - used
        out.append(t)
    return out


def flip_rates(trays, class_name: str, config_dir=None) -> list[dict]:
    """One-at-a-time: change only `class_name`'s weight; report share of trays whose verdict flips."""
    kw = {"config_dir": config_dir} if config_dir else {}
    classes, _, _ = load_config(config_dir) if config_dir else load_config()
    ref = classes[class_name]["refraction"]
    base = [grade_counts(t, **kw) for t in trays]
    rows = []
    for w in SWEEP:
        flips = ref_flips = to_pass = to_fail = 0
        for t, b in zip(trays, base):
            g = grade_counts(t, weights={class_name: w}, **kw)
            if g.passed != b.passed:
                flips += 1
                to_pass += g.passed
                to_fail += not g.passed
            if g.refractions[ref].passed != b.refractions[ref].passed:
                ref_flips += 1
        rows.append({"class": class_name, "weight_factor": w, "flip_rate": flips / len(trays),
                     "refraction_flip_rate": ref_flips / len(trays),
                     "fail_to_pass": to_pass, "pass_to_fail": to_fail})
    return rows
