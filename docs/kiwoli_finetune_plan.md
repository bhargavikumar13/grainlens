# Option 2: add Kiwoli 2026 photos to training (plan fixed 2026-12-05, before any training)

## Question
Does adding photos from a different maize type, camera and background help the detector find kernels on unfamiliar
photos, without hurting grading on our own trays?

## Leakage check (done before choosing the data)
All Kiwoli multi-kernel images (the kind in our external test) were shot on 13 days in February 2025, and the 300
external test images (`docs/external_kiwoli_plan.md`, seed 20261203) cover nearly every capture session on those days:
with sessions split at a 5-minute gap, only 3 multi-kernel images share no session with a test image. Training on
February 2025 images would leak. The 3,949 single-kernel images were shot on 7 days in July and September 2024, none of
them a test day, so they are the only clean training pool.

## Data
- Our training split, unchanged (712 trays, `data/splits.csv`).
- Plus 1,000 Kiwoli single-kernel images (2024 only), random sample with numpy default_rng(20261205):
  `train1000.txt`. 64% are labelled Unhealthy. Downscaled to 1,600 px on the long side for transfer (training is at
  1,280 px).
- Validation and test splits: ours, unchanged. No Kiwoli image is used for validation.

## Labels for the added images
Kiwoli gives boxes with Healthy/Unhealthy only; our model needs 9 classes.
- Healthy -> healthy.
- Unhealthy -> the class of the frozen baseline seed 0 model's highest-confidence non-healthy, non-FM prediction that
  overlaps the box at IoU >= 0.3 (predict conf 0.05, imgsz 1280); if there is none, damage (IS 16518 counts mould and
  general surface damage as damaged). These are pseudo-labels and are disclosed as such.

## Training
Same as the baseline (`configs/train/yolo11l_1280_s{0,1,2}.yaml`) except the data file and run name: YOLO11l, 1,280 px,
100 epochs, batch 8, patience 30, seeds 0, 1 and 2. Configs: `configs/train/yolo11l_1280_kiw_s{0,1,2}.yaml`.

## Measurements
1. Kiwoli external test (the same 300 images, same script and settings as before): kernel recall and precision,
   healthy/unhealthy agreement, sensitivity, specificity, kappa. Baseline seeds 0-2 are scored on the same files on the
   same machine so the comparison is like-for-like.
2. Our grouped valid split: mAP50, verdict agreement, false-fail rate (`scripts/eval_run.py`).
3. Our grouped test split: run once, only after the decision below, and reported whatever it shows.

## Keep rule (means over 3 seeds, new minus baseline)
Keep only if all hold:
- Kiwoli kernel recall improves by at least 0.05.
- Valid verdict agreement drops by no more than 0.01.
- Valid false-fail rate rises by no more than 0.03.
- Valid mAP50 drops by no more than 0.02.
Otherwise the result is reported as a negative result. The 10 December demo uses the baseline seed 0 model either way.
With 3 seeds, differences within the seed-to-seed spread are noise and are reported as such.
