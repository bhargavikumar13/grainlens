# External check: Kiwoli 2026 white-maize kernels (test-only, frozen seed 0 model)

300 images (random sample of the 1,149 with >= 5 labelled kernels; seed 20261203), 2502 labelled kernels, 1820 predicted kernels (FM dropped). Plan: docs/external_kiwoli_plan.md.

## Finding kernels (class-agnostic, IoU >= 0.5)
- recall 0.725 [0.694, 0.756]
- precision 0.996 [0.993, 0.999]

## Healthy vs Unhealthy on the 1813 matched kernels
- agreement 0.749 [0.724, 0.775]
- sensitivity for Unhealthy 0.617 [0.546, 0.680]
- specificity 0.837 [0.797, 0.874]
- Cohen's kappa 0.465 [0.405, 0.519]

| | predicted Unhealthy | predicted Healthy |
|---|---|---|
| labelled Unhealthy | 447 | 277 |
| labelled Healthy | 178 | 911 |

## Image level
- mean absolute difference in unhealthy share per image 0.272 [0.244, 0.298]

## Predicted classes (all predictions, FM dropped)

| class | n |
|---|---|
| healthy | 1194 |
| damage | 298 |
| broken | 115 |
| weeveled | 93 |
| immature | 88 |
| shriveled | 32 |
