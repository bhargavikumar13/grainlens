# yolo11l_1280_aug1_s2 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.782, mAP50-95 0.515

| class | AP50 |
|---|---|
| healthy | 0.908 |
| FM | 0.966 |
| shriveled | 0.834 |
| fungus | 0.880 |
| broken | 0.952 |
| immature | 0.367 |
| damage | 0.916 |
| weeveled | 0.785 |
| discolored | 0.433 |

## Tray-level grading (count basis)
- verdict agreement: 0.936 [0.888, 0.976]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.151 [0.057, 0.245]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=9): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 1.130 [0.082, 2.627] |
| damaged | -0.062 [-1.742, 1.285] |
| discolored | -0.203 [-0.390, -0.050] |
| shriveled_immature | 1.159 [-0.390, 3.197] |
| weevilled | 0.445 [-0.220, 1.540] |
| broken | 1.358 [0.141, 3.460] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.936 | 0.000 | 0.151 |
| 0.25 | 0.936 | 0.000 | 0.151 |
| 0.4 | 0.936 | 0.000 | 0.151 |
| 0.5 | 0.968 | 0.000 | 0.075 |
| 0.6 | 0.960 | 0.014 | 0.075 |
| 0.7 | 0.976 | 0.014 | 0.038 |
| 0.8 | 0.952 | 0.069 | 0.019 |
| 0.9 | 0.576 | 0.736 | 0.000 |
