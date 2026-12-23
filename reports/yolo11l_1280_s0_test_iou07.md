# yolo11l_1280_s0 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.758, mAP50-95 0.558

| class | AP50 |
|---|---|
| healthy | 0.908 |
| FM | 0.961 |
| shriveled | 0.628 |
| fungus | 0.940 |
| broken | 0.958 |
| immature | 0.408 |
| damage | 0.800 |
| weeveled | 0.771 |
| discolored | 0.452 |

## Tray-level grading (count basis)
- verdict agreement: 0.968 [0.936, 0.992]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.075 [0.019, 0.151]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=9): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.729 [0.026, 2.030] |
| damaged | 2.814 [0.517, 5.906] |
| discolored | -0.197 [-0.370, -0.052] |
| shriveled_immature | -1.357 [-4.698, 1.486] |
| weevilled | -0.619 [-1.574, -0.044] |
| broken | 1.451 [0.055, 3.593] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.968 | 0.000 | 0.075 |
| 0.25 | 0.968 | 0.000 | 0.075 |
| 0.4 | 0.968 | 0.000 | 0.075 |
| 0.5 | 0.976 | 0.000 | 0.057 |
| 0.6 | 0.984 | 0.000 | 0.038 |
| 0.7 | 0.984 | 0.014 | 0.019 |
| 0.8 | 0.944 | 0.083 | 0.019 |
| 0.9 | 0.600 | 0.694 | 0.000 |
