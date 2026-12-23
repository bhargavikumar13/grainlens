# yolo11l_1280_scale1_s2 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.736, mAP50-95 0.542

| class | AP50 |
|---|---|
| healthy | 0.924 |
| FM | 0.961 |
| shriveled | 0.652 |
| fungus | 0.831 |
| broken | 0.942 |
| immature | 0.394 |
| damage | 0.813 |
| weeveled | 0.619 |
| discolored | 0.490 |

## Tray-level grading (count basis)
- verdict agreement: 0.968 [0.936, 0.992]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.075 [0.019, 0.151]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=9): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 1.252 [0.318, 2.703] |
| damaged | 2.400 [-0.418, 5.898] |
| discolored | -0.146 [-0.308, -0.004] |
| shriveled_immature | -1.920 [-4.887, 0.356] |
| weevilled | -0.315 [-1.848, 1.505] |
| broken | 1.589 [0.058, 3.660] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.968 | 0.000 | 0.075 |
| 0.25 | 0.968 | 0.000 | 0.075 |
| 0.4 | 0.976 | 0.000 | 0.057 |
| 0.5 | 0.984 | 0.000 | 0.038 |
| 0.6 | 0.984 | 0.000 | 0.038 |
| 0.7 | 0.992 | 0.000 | 0.019 |
| 0.8 | 0.992 | 0.000 | 0.019 |
| 0.9 | 0.504 | 0.861 | 0.000 |
