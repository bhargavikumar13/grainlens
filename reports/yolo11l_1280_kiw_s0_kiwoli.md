# External check: Kiwoli 2026 white-maize kernels (test-only, frozen seed 0 model)

300 images (random sample of the 1,149 with >= 5 labelled kernels; seed 20261203), 2502 labelled kernels, 2223 predicted kernels (FM dropped). Plan: docs/external_kiwoli_plan.md.

## Finding kernels (class-agnostic, IoU >= 0.5)
- recall 0.885 [0.865, 0.904]
- precision 0.996 [0.993, 0.999]

## Healthy vs Unhealthy on the 2215 matched kernels
- agreement 0.563 [0.533, 0.593]
- sensitivity for Unhealthy 0.778 [0.731, 0.821]
- specificity 0.436 [0.390, 0.485]
- Cohen's kappa 0.186 [0.140, 0.233]

| | predicted Unhealthy | predicted Healthy |
|---|---|---|
| labelled Unhealthy | 641 | 183 |
| labelled Healthy | 785 | 606 |

## Image level
- mean absolute difference in unhealthy share per image 0.381 [0.347, 0.414]

## Predicted classes (all predictions, FM dropped)

| class | n |
|---|---|
| damage | 1317 |
| healthy | 791 |
| broken | 35 |
| shriveled | 26 |
| fungus | 20 |
| immature | 15 |
| weeveled | 13 |
| discolored | 6 |
