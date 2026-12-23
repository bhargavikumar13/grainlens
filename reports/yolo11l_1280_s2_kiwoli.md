# External check: Kiwoli 2026 white-maize kernels (test-only, frozen seed 0 model)

300 images (random sample of the 1,149 with >= 5 labelled kernels; seed 20261203), 2502 labelled kernels, 2285 predicted kernels (FM dropped). Plan: docs/external_kiwoli_plan.md.

## Finding kernels (class-agnostic, IoU >= 0.5)
- recall 0.908 [0.892, 0.922]
- precision 0.994 [0.991, 0.997]

## Healthy vs Unhealthy on the 2272 matched kernels
- agreement 0.703 [0.679, 0.727]
- sensitivity for Unhealthy 0.521 [0.455, 0.584]
- specificity 0.815 [0.773, 0.852]
- Cohen's kappa 0.348 [0.294, 0.402]

| | predicted Unhealthy | predicted Healthy |
|---|---|---|
| labelled Unhealthy | 450 | 413 |
| labelled Healthy | 261 | 1148 |

## Image level
- mean absolute difference in unhealthy share per image 0.270 [0.245, 0.293]

## Predicted classes (all predictions, FM dropped)

| class | n |
|---|---|
| healthy | 1567 |
| immature | 395 |
| weeveled | 108 |
| shriveled | 86 |
| broken | 65 |
| damage | 64 |
