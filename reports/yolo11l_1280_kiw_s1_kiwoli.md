# External check: Kiwoli 2026 white-maize kernels (test-only, frozen seed 0 model)

300 images (random sample of the 1,149 with >= 5 labelled kernels; seed 20261203), 2502 labelled kernels, 1869 predicted kernels (FM dropped). Plan: docs/external_kiwoli_plan.md.

## Finding kernels (class-agnostic, IoU >= 0.5)
- recall 0.745 [0.718, 0.770]
- precision 0.997 [0.995, 0.999]

## Healthy vs Unhealthy on the 1864 matched kernels
- agreement 0.625 [0.593, 0.658]
- sensitivity for Unhealthy 0.732 [0.672, 0.783]
- specificity 0.576 [0.524, 0.629]
- Cohen's kappa 0.261 [0.207, 0.315]

| | predicted Unhealthy | predicted Healthy |
|---|---|---|
| labelled Unhealthy | 429 | 157 |
| labelled Healthy | 542 | 736 |

## Image level
- mean absolute difference in unhealthy share per image 0.348 [0.317, 0.378]

## Predicted classes (all predictions, FM dropped)

| class | n |
|---|---|
| healthy | 897 |
| damage | 476 |
| broken | 228 |
| weeveled | 135 |
| immature | 77 |
| shriveled | 54 |
| discolored | 2 |
