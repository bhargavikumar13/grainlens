# yolo11l_1280_scale1_s0 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.667, mAP50-95 0.496

| class | AP50 |
|---|---|
| healthy | 0.907 |
| FM | 0.970 |
| shriveled | 0.648 |
| fungus | 0.767 |
| broken | 0.930 |
| immature | 0.411 |
| damage | 0.519 |
| weeveled | 0.498 |
| discolored | 0.353 |

## Tray-level grading (count basis)
- verdict agreement: 0.896 [0.840, 0.944]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.245 [0.132, 0.358]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=9): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.371 [0.021, 0.866] |
| damaged | 3.158 [0.065, 6.582] |
| discolored | 0.217 [-0.364, 1.232] |
| shriveled_immature | -0.115 [-3.278, 2.952] |
| weevilled | 0.772 [-1.846, 3.881] |
| broken | 1.468 [0.183, 3.524] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.896 | 0.000 | 0.245 |
| 0.25 | 0.896 | 0.000 | 0.245 |
| 0.4 | 0.912 | 0.000 | 0.208 |
| 0.5 | 0.920 | 0.000 | 0.189 |
| 0.6 | 0.944 | 0.000 | 0.132 |
| 0.7 | 0.976 | 0.000 | 0.057 |
| 0.8 | 0.960 | 0.042 | 0.038 |
| 0.9 | 0.576 | 0.736 | 0.000 |
