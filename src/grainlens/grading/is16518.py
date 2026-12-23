"""IS 16518:2018 grade (I-IV) from detector counts, alongside the FAQ pass/fail.

Only the Table 1 characteristics that a photo can speak to are graded (damaged, immature+shriveled, weevilled);
everything else in the standard is listed in the config as not graded. The result is therefore "the best grade
the visible refractions allow", NOT a certificate of grade: foreign matter, moisture, admixture and toxins can
still push a real lot down. Percentages are count shares, a proxy for the by-weight limits (weevilled is by count
in the standard, so that one is on the right basis).
"""
from __future__ import annotations

import functools
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from .faq import CONFIG_DIR, grade_counts


@functools.lru_cache(maxsize=4)
def load_is_config(config_dir: Path = CONFIG_DIR) -> dict:
    return yaml.safe_load((config_dir / "is16518_limits.yaml").read_text())


@dataclass
class ISGrade:
    grade: str | None                         # "I".."IV", or None = worse than Grade IV on a graded refraction
    percents: dict[str, float] = field(default_factory=dict)
    failing_by_grade: dict[str, list[str]] = field(default_factory=dict)   # refractions over the limit, per grade
    n_kernels: int = 0

    @property
    def label(self) -> str:
        return f"Grade {self.grade}" if self.grade else "Below Grade IV"


def grade_is16518(class_counts: dict[str, int], config_dir: Path = CONFIG_DIR,
                  weights: dict[str, float] | None = None) -> ISGrade:
    cfg = load_is_config(config_dir)
    base = grade_counts(class_counts, config_dir, weights)
    pct = {ref: base.refractions[ref].percent for ref in cfg["graded"]}
    failing: dict[str, list[str]] = {}
    best = None
    for g in cfg["grades"]:
        over = [ref for ref, lim in cfg["graded"].items() if pct[ref] > lim[g]]
        failing[g] = over
        if best is None and not over:
            best = g
    return ISGrade(grade=best, percents=pct, failing_by_grade=failing, n_kernels=base.n_kernels)
