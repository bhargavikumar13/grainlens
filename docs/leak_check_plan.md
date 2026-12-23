# Leak check: how much does the original split inflate the scores? (plan fixed 2026-12-10, before any run)

## Question
The dataset came with a train/valid/test split that leaks: 27 byte-identical photos sit on both sides, 24 of 27
capture sessions span splits, and 88 of the 99 original test photos come from a physical sample (group) that also
appears in the original training set. How much higher would the scores look if we had used that split?

## Design
- Same recipe as our baseline (`configs/train/yolo11l_1280_s{0,1,2}.yaml`: YOLO11l, 1,280 px, 100 epochs, batch 8,
  patience 30, seeds 0/1/2), trained on the ORIGINAL train split and evaluated on the ORIGINAL test split
  (`data/splits_original.csv`, built by `scripts/make_original_split.py` from the `original_split` column).
- Same scoring: `scripts/predict.py` (NMS IoU 0.6) and `scripts/eval_run.py` (pycocotools mAP, counting threshold 0.25,
  class-agnostic merge IoU 0.5, tray verdicts).
- Compared with our grouped-split baseline on its own test split (already measured: mAP50 0.735 +/- 0.021,
  verdict agreement 0.955 +/- 0.012, false-fail 0.100 +/- 0.022).

## What is reported
Mean +/- SD over the 3 seeds of mAP50, mAP50-95, verdict agreement and false-fail rate on the original test split, and
the difference to the grouped baseline. This is a measurement, not a model choice: nothing is selected or kept, and the
demo model does not change.

## Known limits (stated with the result)
- The two test sets differ (81 vs 125 labelled trays, different photos; the build drops unlabelled photos on both sides), so part of any gap can be difficulty, not leakage.
- Only 11 original test photos have no group in the original training set: too few to score on their own.
