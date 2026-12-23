# External check: Kiwoli 2026 white-maize kernels (test-only, frozen seed 0 model)

300 images (random sample of the 1,149 with >= 5 labelled kernels; seed 20261203), 2502 labelled kernels, 1947 predicted kernels (FM dropped). Plan: docs/external_kiwoli_plan.md.

## Finding kernels (class-agnostic, IoU >= 0.5)
- recall 0.775 [0.746, 0.801]
- precision 0.995 [0.992, 0.998]

## Healthy vs Unhealthy on the 1938 matched kernels
- agreement 0.644 [0.614, 0.675]
- sensitivity for Unhealthy 0.649 [0.586, 0.707]
- specificity 0.642 [0.594, 0.692]
- Cohen's kappa 0.269 [0.208, 0.324]

| | predicted Unhealthy | predicted Healthy |
|---|---|---|
| labelled Unhealthy | 427 | 231 |
| labelled Healthy | 458 | 822 |

## Image level
- mean absolute difference in unhealthy share per image 0.335 [0.305, 0.364]

## Predicted classes (all predictions, FM dropped)

| class | n |
|---|---|
| healthy | 1058 |
| damage | 680 |
| shriveled | 79 |
| immature | 66 |
| weeveled | 42 |
| broken | 22 |
