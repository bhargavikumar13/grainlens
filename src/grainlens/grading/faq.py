"""Count-based FAQ grading for maize (first baseline; weight-based grading comes later).

Rules:
- Percent = refraction count / N * 100, N = kernel count excluding foreign matter (FM).
  FM percent uses N + FM so it is a share of everything in the sample.
- Rounded to `rounding_decimals`, then compared inclusively (<=) with the limit.
- Overall result is FAIL if any graded refraction fails (worst parameter).
- Refractions with limit None are reported, not graded.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import functools

import yaml

CONFIG_DIR = Path(__file__).resolve().parents[3] / "configs"


@functools.lru_cache(maxsize=8)
def load_config(config_dir: Path = CONFIG_DIR) -> tuple[dict, dict, int]:
    classes = yaml.safe_load((config_dir / "classes.yaml").read_text())["classes"]
    faq = yaml.safe_load((config_dir / "faq_limits.yaml").read_text())
    return classes, faq["limits"], int(faq["rounding_decimals"])


def round_half_up(x: float, decimals: int) -> float:
    q = Decimal(1).scaleb(-decimals)
    return float(Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP))


@dataclass
class Refraction:
    name: str
    count: int
    percent: float          # rounded
    limit: float | None
    passed: bool | None     # None when not graded


@dataclass
class GradeResult:
    n_kernels: int
    n_foreign: int
    refractions: dict[str, Refraction] = field(default_factory=dict)
    passed: bool = True
    failing: list[str] = field(default_factory=list)


def grade_counts(class_counts: dict[str, int], config_dir: Path = CONFIG_DIR,
                 weights: dict[str, float] | None = None) -> GradeResult:
    """Grade a tray from per-class kernel counts.

    `weights` (optional) are relative per-kernel weights per class (healthy = 1.0). With weights the
    percentages are shares of estimated mass instead of shares of counts; `Refraction.count` stays the
    raw kernel count.
    """
    classes, limits, dec = load_config(config_dir)
    unknown = set(class_counts) - set(classes)
    if unknown:
        raise ValueError(f"unknown classes: {sorted(unknown)}")

    w = weights or {}
    mass = {k: c * w.get(k, 1.0) for k, c in class_counts.items()}
    n_kernels = sum(c for k, c in class_counts.items() if classes[k]["counts_in_N"])
    n_foreign = sum(c for k, c in class_counts.items() if not classes[k]["counts_in_N"])
    m_kernels = sum(m for k, m in mass.items() if classes[k]["counts_in_N"])
    m_foreign = sum(m for k, m in mass.items() if not classes[k]["counts_in_N"])

    per_ref: dict[str, int] = {}
    per_ref_mass: dict[str, float] = {}
    for k, c in class_counts.items():
        ref = classes[k]["refraction"]
        if ref:
            per_ref[ref] = per_ref.get(ref, 0) + c
            per_ref_mass[ref] = per_ref_mass.get(ref, 0.0) + mass[k]

    res = GradeResult(n_kernels=n_kernels, n_foreign=n_foreign)
    for ref, spec in limits.items():
        count = per_ref.get(ref, 0)
        denom = m_kernels + m_foreign if ref == "foreign_matter" else m_kernels
        pct = round_half_up(100.0 * per_ref_mass.get(ref, 0.0) / denom, dec) if denom else 0.0
        lim = spec["limit"]
        ok = None if lim is None else pct <= lim
        res.refractions[ref] = Refraction(ref, count, pct, lim, ok)
        if ok is False:
            res.passed = False
            res.failing.append(ref)
    return res
