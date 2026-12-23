"""Physical-group linkage and group-aware splitting from manifest.csv.

Images are linked into one group when any of these hold (conservative: over-linking only makes
groups bigger, which makes the held-out sets harder to leak into, never easier):
  1. identical bytes (sha256)
  2. near-duplicate pairs (dHash Hamming distance <= threshold, listed in near_duplicate_pairs.csv)
  3. consecutive camera counters (IMG_5219, IMG_5220, ...) within `seq_gap`
  4. timestamped captures within `time_gap` seconds of the previous one
  5. same numbered family prefix ("fusarium 12", "healthy 3", "pulses 44", "dal 7", "S3_1")
Filenames are a proxy for physical samples; they are not proof. See docs/data_audit.md.
"""
from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

CLASSES = ["healthy", "FM", "shriveled", "fungus", "broken", "immature", "damage", "weeveled", "discolored"]


class _UF:
    def __init__(self, n: int):
        self.p = list(range(n))

    def find(self, x: int) -> int:
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[rb] = ra


def _counts(s: str) -> dict[str, int]:
    out = {}
    for part in filter(None, s.split(";")):
        k, v = part.rsplit(":", 1)
        out[k] = int(v)
    return out


def load_manifest(path: Path) -> list[dict]:
    rows = list(csv.DictReader(open(path)))
    for r in rows:
        r["ts"] = float(r["ts"]) if r["ts"] else None
        r["cc"] = _counts(r["class_counts"])
        r["n_classes"] = int(r["n_classes"] or 0)
    return rows


def load_pairs(path: Path) -> list[tuple[str, str]]:
    return [(r["image_a"], r["image_b"]) for r in csv.DictReader(open(path))]


def camera_counter(name: str):
    m = re.match(r"^(IMG_|DSC_)(\d{3,5})(?!\d)", name)
    return (m.group(1), int(m.group(2))) if m else None


def family_prefix(name: str):
    m = re.match(r"^(fusarium|healthy|pulses|dal)\s*\d+$", name, re.I)
    if m:
        return m.group(1).lower()
    m = re.match(r"^(S\d+)_\d+$", name)
    return m.group(1) if m else None


def build_groups(rows, pairs, seq_gap=2, time_gap=300) -> list[list[int]]:
    uf = _UF(len(rows))
    idx = {r["path"]: i for i, r in enumerate(rows)}

    by_hash = defaultdict(list)
    for i, r in enumerate(rows):
        by_hash[r["sha256"]].append(i)
    for g in by_hash.values():
        for j in g[1:]:
            uf.union(g[0], j)

    for a, b in pairs:
        if a in idx and b in idx:
            uf.union(idx[a], idx[b])

    seq = sorted((camera_counter(r["orig_name"]), i) for i, r in enumerate(rows) if camera_counter(r["orig_name"]))
    for (ka, a), (kb, b) in zip(seq, seq[1:]):
        if ka[0] == kb[0] and kb[1] - ka[1] <= seq_gap:
            uf.union(a, b)

    stamped = sorted((i for i, r in enumerate(rows) if r["ts"] is not None), key=lambda i: rows[i]["ts"])
    for a, b in zip(stamped, stamped[1:]):
        if rows[b]["ts"] - rows[a]["ts"] <= time_gap:
            uf.union(a, b)

    fam = defaultdict(list)
    for i, r in enumerate(rows):
        f = family_prefix(r["orig_name"])
        if f:
            fam[f].append(i)
    for g in fam.values():
        for j in g[1:]:
            uf.union(g[0], j)

    groups = defaultdict(list)
    for i in range(len(rows)):
        groups[uf.find(i)].append(i)
    return sorted(groups.values(), key=lambda g: (-len(g), g[0]))


def assign_splits(rows, groups, fractions=(("train", 0.70), ("valid", 0.15), ("test", 0.15)), seed=0):
    """Greedy stratified assignment of whole groups. Deterministic for a given seed.

    Balances per-class kernel totals (rare classes weighted more) and image counts.
    """
    import random

    rng = random.Random(seed)
    totals = Counter()
    for r in rows:
        totals.update(r["cc"])
    weight = {c: 1.0 / max(totals[c], 1) for c in totals}

    def gvec(g):
        v = Counter()
        for i in g:
            v.update(rows[i]["cc"])
        return v

    order = sorted(groups, key=lambda g: (-sum(gvec(g).values()), rng.random()))
    names = [n for n, _ in fractions]
    frac = dict(fractions)
    have = {n: Counter() for n in names}
    n_img = {n: 0 for n in names}
    out = {}
    for g in order:
        v = gvec(g)

        def cost(n):
            c = 0.0
            for k, x in v.items():
                tgt = frac[n] * totals[k]
                c += weight[k] * (max(0.0, have[n][k] + x - tgt) - max(0.0, have[n][k] - tgt))
            c += 0.05 * max(0.0, (n_img[n] + len(g)) / (frac[n] * len(rows)) - 1)
            return c

        best = min(names, key=lambda n: (cost(n), -frac[n]))
        for i in g:
            out[i] = best
        have[best].update(v)
        n_img[best] += len(g)
    return out


def leakage_report(rows, assignment, pairs) -> dict:
    idx = {r["path"]: i for i, r in enumerate(rows)}
    h = defaultdict(set)
    for i, r in enumerate(rows):
        h[r["sha256"]].add(assignment[i])
    exact = sum(1 for s in h.values() if len(s) > 1)
    near = sum(1 for a, b in pairs if a in idx and b in idx and assignment[idx[a]] != assignment[idx[b]])
    return {"exact_dup_groups_across_splits": exact, "near_dup_pairs_across_splits": near}
