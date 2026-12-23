"""Test-only external check on Kiwoli 2026 (doi:10.7910/DVN/IWAUTS): Healthy/Unhealthy kernel labels.

Plan fixed before inference: external/kiwoli/PLAN.md. Frozen model, app settings (predict conf 0.05, count >= 0.25,
class-agnostic merge IoU 0.5), FM predictions dropped, healthy -> Healthy, the 8 defect classes -> Unhealthy.
Usage: python scripts/external_kiwoli.py --weights W --images DIR --labels DIR --sample sample300.txt --out reports/external_kiwoli.md
"""
import argparse, json, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from grainlens.eval.detection import iou_xywh, merge_overlaps  # noqa: E402

ap = argparse.ArgumentParser()
for k in ("weights", "images", "labels", "sample", "out"):
    ap.add_argument("--" + k, required=True)
ap.add_argument("--preds-cache", default=None)
a = ap.parse_args()
stems = [s.strip() for s in Path(a.sample).read_text().split() if s.strip()]

def load_gt(stem):
    out = []
    for line in (Path(a.labels) / f"{stem}.txt").read_text().splitlines():
        p = line.split()
        if p:
            out.append({"u": int(p[0]) == 1, "box": [float(x) for x in p[1:5]]})
    return out

cache = Path(a.preds_cache) if a.preds_cache else None
preds = json.loads(cache.read_text()) if cache and cache.exists() else {}
todo = [s for s in stems if s not in preds]
if todo:   # resumable: saves every 10 images
    from PIL import Image, ImageOps
    from ultralytics import YOLO
    from grainlens.infer.pipeline import detect
    m = YOLO(a.weights)
    for i, s in enumerate(todo):
        im = ImageOps.exif_transpose(Image.open(Path(a.images) / f"{s}.jpg")).convert("RGB")
        preds[s] = detect(m, im, imgsz=1280, conf=0.05)
        if cache and (i % 10 == 9 or i == len(todo) - 1):
            cache.write_text(json.dumps(preds))
            print(len(preds), flush=True)

per = []
for s in stems:
    gt = load_gt(s)
    pr = [d for d in merge_overlaps(preds[s], 0.5, 0.25) if d["cls"] != "FM"]
    pairs = sorted(((iou_xywh(g["box"], p["box"]), gi, pi) for gi, g in enumerate(gt) for pi, p in enumerate(pr)), reverse=True)
    ug, up, matched = set(), set(), []
    for o, gi, pi in pairs:
        if o < 0.5:
            break
        if gi in ug or pi in up:
            continue
        ug.add(gi); up.add(pi)
        matched.append((gt[gi]["u"], pr[pi]["cls"] != "healthy"))
    per.append({"stem": s, "n_gt": len(gt), "n_pred": len(pr), "n_match": len(matched), "m": matched,
                "gt_u_share": np.mean([g["u"] for g in gt]),
                "pr_u_share": (np.mean([p["cls"] != "healthy" for p in pr]) if pr else np.nan),
                "pr_cls": [p["cls"] for p in pr]})

def stats(rows):
    ng = sum(r["n_gt"] for r in rows); npd = sum(r["n_pred"] for r in rows); nm = sum(r["n_match"] for r in rows)
    m = [x for r in rows for x in r["m"]]
    tp = sum(1 for g, p in m if g and p); tn = sum(1 for g, p in m if not g and not p)
    fp = sum(1 for g, p in m if not g and p); fn = sum(1 for g, p in m if g and not p)
    n = len(m) or 1
    po = (tp + tn) / n
    pe = ((tp + fp) * (tp + fn) + (tn + fn) * (tn + fp)) / n / n
    d = [abs(r["gt_u_share"] - r["pr_u_share"]) for r in rows if not np.isnan(r["pr_u_share"])]
    return {"recall": nm / ng, "precision": nm / max(npd, 1), "agree": po,
            "sens": tp / max(tp + fn, 1), "spec": tn / max(tn + fp, 1),
            "kappa": (po - pe) / (1 - pe) if pe < 1 else float("nan"), "share_mae": float(np.mean(d)),
            "cm": (tp, fn, fp, tn), "ng": ng, "npd": npd, "nm": nm}

S = stats(per)
rng = np.random.default_rng(0)
boot = {k: [] for k in ("recall", "precision", "agree", "sens", "spec", "kappa", "share_mae")}
for _ in range(2000):
    b = stats([per[i] for i in rng.integers(0, len(per), len(per))])
    for k in boot:
        boot[k].append(b[k])
ci = {k: (np.percentile(v, 2.5), np.percentile(v, 97.5)) for k, v in boot.items()}
f = lambda k: f"{S[k]:.3f} [{ci[k][0]:.3f}, {ci[k][1]:.3f}]"
from collections import Counter
cc = Counter(c for r in per for c in r["pr_cls"])
tp, fn, fp, tn = S["cm"]
L = ["# External check: Kiwoli 2026 white-maize kernels (test-only, frozen seed 0 model)", "",
     f"{len(per)} images (random sample of the 1,149 with >= 5 labelled kernels; seed 20261203), "
     f"{S['ng']} labelled kernels, {S['npd']} predicted kernels (FM dropped). Plan: docs/external_kiwoli_plan.md.", "",
     "## Finding kernels (class-agnostic, IoU >= 0.5)", f"- recall {f('recall')}", f"- precision {f('precision')}", "",
     f"## Healthy vs Unhealthy on the {S['nm']} matched kernels",
     f"- agreement {f('agree')}", f"- sensitivity for Unhealthy {f('sens')}", f"- specificity {f('spec')}",
     f"- Cohen's kappa {f('kappa')}", "",
     "| | predicted Unhealthy | predicted Healthy |", "|---|---|---|",
     f"| labelled Unhealthy | {tp} | {fn} |", f"| labelled Healthy | {fp} | {tn} |", "",
     "## Image level", f"- mean absolute difference in unhealthy share per image {f('share_mae')}", "",
     "## Predicted classes (all predictions, FM dropped)", "", "| class | n |", "|---|---|"]
L += [f"| {c} | {n} |" for c, n in cc.most_common()]
Path(a.out).write_text("\n".join(L) + "\n")
print("\n".join(L))
