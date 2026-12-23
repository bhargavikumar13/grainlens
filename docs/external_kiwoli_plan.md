# External check on Kiwoli 2026 (Harvard Dataverse doi:10.7910/DVN/IWAUTS), written before any inference

License: LICENSE.txt in the download says CC BY 4.0 (the Dataverse page shows CC0 1.0); we follow CC BY 4.0 and cite it.
Labels: 0 = Healthy, 1 = Unhealthy (expert visual labels). No defect sub-classes, no trays, no weights.

Use: test-only. The GrainLens model is frozen (baseline YOLO11l 1280, seed 0, the demo model). No training, no tuning,
no threshold changes. Run once; report whatever comes out.

Images: those with >= 5 labelled kernels (1,149 of 5,143). Random sample of 300 with seed 20261203 (numpy default_rng),
fixed before inference.

Settings: same as the app: predict conf 0.05, then counting threshold 0.25, class-agnostic merge IoU 0.5.
Our FM predictions are dropped (not kernels). Every other class is mapped: healthy -> Healthy, all eight
defect classes -> Unhealthy.

Metrics (kernel level, match predicted to labelled boxes greedily at IoU >= 0.5, class-agnostic):
1. Kernel finding: recall (labelled kernels matched) and precision (predictions matched).
2. On matched kernels: binary agreement, sensitivity for Unhealthy, specificity (Healthy called Healthy), Cohen's kappa.
3. Image level: unhealthy share per image, ours vs labels (mean absolute difference).
CIs: bootstrap over images, 2,000 resamples.

Known mismatch to state in the report: close-up photos of 5-31 white maize kernels (10-30 cm) versus our trays of a few
hundred yellow kernels; "Unhealthy" mixes classes we split and may include things we would call healthy, or the reverse.
