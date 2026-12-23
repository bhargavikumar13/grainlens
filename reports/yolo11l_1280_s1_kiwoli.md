# External check: Kiwoli 2026 white-maize kernels (test-only, frozen seed 0 model)

300 images (random sample of the 1,149 with >= 5 labelled kernels; seed 20261203), 2502 labelled kernels, 1847 predicted kernels (FM dropped). Plan: docs/external_kiwoli_plan.md.

## Finding kernels (class-agnostic, IoU >= 0.5)
- recall 0.736 [0.708, 0.762]
- precision 0.997 [0.993, 0.999]

## Healthy vs Unhealthy on the 1841 matched kernels
- agreement 0.746 [0.724, 0.770]
- sensitivity for Unhealthy 0.623 [0.549, 0.686]
- specificity 0.823 [0.784, 0.860]
- Cohen's kappa 0.454 [0.401, 0.501]

| | predicted Unhealthy | predicted Healthy |
|---|---|---|
| labelled Unhealthy | 441 | 267 |
| labelled Healthy | 200 | 933 |

## Image level
- mean absolute difference in unhealthy share per image 0.254 [0.229, 0.278]

## Predicted classes (all predictions, FM dropped)

| class | n |
|---|---|
| healthy | 1204 |
| damage | 270 |
| immature | 133 |
| shriveled | 121 |
| weeveled | 94 |
| broken | 23 |
| fungus | 2 |
