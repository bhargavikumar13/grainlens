# yolo11l_1280_aug1_s2 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.797, mAP50-95 0.536

| class | AP50 |
|---|---|
| healthy | 0.967 |
| FM | 0.949 |
| shriveled | 0.851 |
| fungus | 0.861 |
| broken | 0.912 |
| immature | 0.414 |
| damage | 0.899 |
| weeveled | 0.776 |
| discolored | 0.542 |

## Tray-level grading (count basis)
- verdict agreement: 0.973 [0.937, 1.000]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.086 [0.000, 0.200]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.091 [-0.136, 0.323] |
| damaged | -2.045 [-4.337, -0.392] |
| discolored | -0.068 [-0.232, 0.074] |
| shriveled_immature | 0.502 [-0.423, 1.671] |
| weevilled | 0.085 [-0.533, 0.824] |
| broken | 0.374 [0.065, 0.746] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.973 | 0.000 | 0.086 |
| 0.25 | 0.973 | 0.000 | 0.086 |
| 0.4 | 0.982 | 0.000 | 0.057 |
| 0.5 | 1.000 | 0.000 | 0.000 |
| 0.6 | 0.982 | 0.026 | 0.000 |
| 0.7 | 0.964 | 0.053 | 0.000 |
| 0.8 | 0.919 | 0.118 | 0.000 |
| 0.9 | 0.486 | 0.750 | 0.000 |
