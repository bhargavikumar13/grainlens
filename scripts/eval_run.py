"""Score saved predictions: detection mAP (pycocotools) and tray-level FAQ grading with bootstrap CIs.

Usage: python scripts/eval_run.py --preds runs/X/preds_valid.json --labels data/yolo/valid/labels \
           --out reports/X_valid.md [--min-conf 0.25]
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from grainlens.eval.detection import coco_metrics, gt_counts, load_yolo_gt, merge_overlaps  # noqa: E402
from grainlens.eval.grading_eval import evaluate, floor_sweep  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--preds", required=True)
ap.add_argument("--labels", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--min-conf", type=float, default=0.25, help="operating threshold for counting kernels")
ap.add_argument("--merge-iou", type=float, default=0.5)
a = ap.parse_args()

preds = json.loads(Path(a.preds).read_text())
gt = load_yolo_gt(Path(a.labels))
gt = {k: v for k, v in gt.items() if v}            # trays with at least one labeled kernel
det = coco_metrics(gt, preds)

merged = {k: merge_overlaps(v, a.merge_iou, a.min_conf) for k, v in preds.items()}
gts = gt_counts(gt)
fmt = lambda t: f"{t[0]:.3f} [{t[1]:.3f}, {t[2]:.3f}]"
base = evaluate(merged, gts, conf_floor=0.0, min_conf=a.min_conf)
L = [f"# {Path(a.preds).parent.name} on {Path(a.labels).parent.name}", "",
     f"{len(gt)} labeled images. Counting threshold {a.min_conf}, class-agnostic merge IoU {a.merge_iou}.",
     "Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md),"
     " so treat these as optimistic.", "",
     "## Detection (pycocotools)", f"- mAP50 {det['mAP50']:.3f}, mAP50-95 {det['mAP50_95']:.3f}", "",
     "| class | AP50 |", "|---|---|"]
L += [f"| {c} | {v:.3f} |" for c, v in det["AP50_per_class"].items()]
L += ["", "## Tray-level grading (count basis)", f"- verdict agreement: {fmt(base['verdict_agreement'])}"]
L.append(f"- trays whose labeled verdict is FAIL: {base['n_gt_fail']}, PASS: {base['n_gt_pass']} "
         "(agreement is easy on single-class trays; the near-limit rows are the informative ones)")
if "false_fail_rate" in base:
    L.append(f"- false-fail rate (true pass called fail): {fmt(base['false_fail_rate'])}")
if "missed_fail_rate" in base:
    L.append(f"- missed-fail rate (true fail called pass): {fmt(base['missed_fail_rate'])}")
if "verdict_agreement_near_limit" in base:
    L.append(f"- agreement on trays near a limit (n={base['n_near_limit']}): {fmt(base['verdict_agreement_near_limit'])}")
L += ["", "Mean signed error of predicted refraction share (predicted - labeled, percentage points):", "",
      "| refraction | mean error [95% CI] |", "|---|---|"]
L += [f"| {k.replace('mean_err_', '')} | {fmt(v)} |" for k, v in base.items() if k.startswith("mean_err_")]
L += ["", "## Legacy confidence floor (low-confidence detections counted as healthy)", "",
      "| floor | verdict agreement | missed-fail rate | false-fail rate |", "|---|---|---|---|"]
for r in floor_sweep(merged, gts, min_conf=a.min_conf):
    L.append(f"| {r['conf_floor']} | {r['verdict_agreement']:.3f} | {r['missed_fail_rate']:.3f} | {r['false_fail_rate']:.3f} |")
Path(a.out).parent.mkdir(parents=True, exist_ok=True)
Path(a.out).write_text("\n".join(L) + "\n")
print("\n".join(L))
