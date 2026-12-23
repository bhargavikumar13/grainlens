# yolo11s_1280_s0 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.792, mAP50-95 0.555

| class | AP50 |
|---|---|
| healthy | 0.971 |
| FM | 0.955 |
| shriveled | 0.929 |
| fungus | 0.733 |
| broken | 0.865 |
| immature | 0.440 |
| damage | 0.872 |
| weeveled | 0.800 |
| discolored | 0.564 |

## Tray-level grading (count basis)
- verdict agreement: 0.991 [0.973, 1.000]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.029 [0.000, 0.086]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.375 [0.020, 0.758] |
| damaged | 3.078 [0.644, 6.177] |
| discolored | -0.120 [-0.232, -0.023] |
| shriveled_immature | -1.070 [-2.802, 0.017] |
| weevilled | -0.030 [-0.281, 0.239] |
| fungus | -3.286 [-7.384, 0.280] |
| broken | -0.067 [-0.327, 0.139] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.991 | 0.000 | 0.029 |
| 0.25 | 0.991 | 0.000 | 0.029 |
| 0.4 | 0.991 | 0.000 | 0.029 |
| 0.5 | 0.991 | 0.000 | 0.029 |
| 0.6 | 1.000 | 0.000 | 0.000 |
| 0.7 | 1.000 | 0.000 | 0.000 |
| 0.8 | 0.973 | 0.039 | 0.000 |
| 0.9 | 0.360 | 0.934 | 0.000 |
