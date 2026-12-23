# yolo11l_960_s0 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.765, mAP50-95 0.529

| class | AP50 |
|---|---|
| healthy | 0.948 |
| FM | 0.947 |
| shriveled | 0.904 |
| fungus | 0.842 |
| broken | 0.871 |
| immature | 0.298 |
| damage | 0.855 |
| weeveled | 0.688 |
| discolored | 0.533 |

## Tray-level grading (count basis)
- verdict agreement: 0.892 [0.829, 0.946]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.343 [0.200, 0.486]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.344 [0.050, 0.671] |
| damaged | -0.763 [-2.886, 1.213] |
| discolored | -0.151 [-0.295, -0.023] |
| shriveled_immature | 1.329 [-0.373, 3.463] |
| weevilled | -0.556 [-2.432, 0.932] |
| fungus | -2.092 [-4.417, -0.442] |
| broken | 0.345 [0.041, 0.724] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.892 | 0.000 | 0.343 |
| 0.25 | 0.892 | 0.000 | 0.343 |
| 0.4 | 0.910 | 0.000 | 0.286 |
| 0.5 | 0.928 | 0.000 | 0.229 |
| 0.6 | 0.955 | 0.000 | 0.143 |
| 0.7 | 0.946 | 0.039 | 0.086 |
| 0.8 | 0.919 | 0.118 | 0.000 |
| 0.9 | 0.631 | 0.539 | 0.000 |
