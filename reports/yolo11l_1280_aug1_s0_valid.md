# yolo11l_1280_aug1_s0 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.792, mAP50-95 0.545

| class | AP50 |
|---|---|
| healthy | 0.964 |
| FM | 0.963 |
| shriveled | 0.909 |
| fungus | 0.897 |
| broken | 0.900 |
| immature | 0.452 |
| damage | 0.836 |
| weeveled | 0.697 |
| discolored | 0.510 |

## Tray-level grading (count basis)
- verdict agreement: 0.955 [0.910, 0.991]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.143 [0.029, 0.257]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.071 [-0.112, 0.266] |
| damaged | -1.941 [-4.834, 0.419] |
| discolored | -0.147 [-0.312, -0.001] |
| shriveled_immature | 0.450 [0.046, 0.978] |
| weevilled | 0.687 [-1.061, 2.935] |
| broken | 0.922 [0.197, 1.956] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.955 | 0.000 | 0.143 |
| 0.25 | 0.955 | 0.000 | 0.143 |
| 0.4 | 0.955 | 0.000 | 0.143 |
| 0.5 | 0.973 | 0.000 | 0.086 |
| 0.6 | 0.991 | 0.000 | 0.029 |
| 0.7 | 0.973 | 0.026 | 0.029 |
| 0.8 | 0.919 | 0.118 | 0.000 |
| 0.9 | 0.342 | 0.961 | 0.000 |
