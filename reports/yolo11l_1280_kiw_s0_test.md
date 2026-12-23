# yolo11l_1280_kiw_s0 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.722, mAP50-95 0.542

| class | AP50 |
|---|---|
| healthy | 0.923 |
| FM | 0.950 |
| shriveled | 0.744 |
| fungus | 0.877 |
| broken | 0.914 |
| immature | 0.373 |
| damage | 0.746 |
| weeveled | 0.479 |
| discolored | 0.487 |

## Tray-level grading (count basis)
- verdict agreement: 0.840 [0.776, 0.904]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.377 [0.245, 0.509]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=9): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 1.152 [0.070, 2.706] |
| damaged | 6.703 [3.032, 10.654] |
| discolored | -0.125 [-0.271, -0.001] |
| shriveled_immature | -0.006 [-1.734, 1.954] |
| weevilled | -1.042 [-2.948, 0.311] |
| broken | -0.615 [-1.531, -0.008] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.840 | 0.000 | 0.377 |
| 0.25 | 0.840 | 0.000 | 0.377 |
| 0.4 | 0.856 | 0.000 | 0.340 |
| 0.5 | 0.864 | 0.014 | 0.302 |
| 0.6 | 0.888 | 0.014 | 0.245 |
| 0.7 | 0.928 | 0.014 | 0.151 |
| 0.8 | 0.896 | 0.111 | 0.094 |
| 0.9 | 0.560 | 0.750 | 0.019 |
