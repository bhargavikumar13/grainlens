# yolo11l_1280_scale1_s1 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.722, mAP50-95 0.504

| class | AP50 |
|---|---|
| healthy | 0.964 |
| FM | 0.944 |
| shriveled | 0.911 |
| fungus | 0.712 |
| broken | 0.890 |
| immature | 0.448 |
| damage | 0.604 |
| weeveled | 0.448 |
| discolored | 0.575 |

## Tray-level grading (count basis)
- verdict agreement: 0.919 [0.865, 0.964]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.229 [0.114, 0.371]
- missed-fail rate (true fail called pass): 0.013 [0.000, 0.039]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.185 [-0.119, 0.495] |
| damaged | -2.673 [-8.116, 2.172] |
| discolored | -0.150 [-0.299, -0.011] |
| shriveled_immature | -2.017 [-4.476, -0.105] |
| weevilled | 3.595 [-0.201, 8.115] |
| broken | 0.234 [-0.037, 0.542] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.919 | 0.013 | 0.229 |
| 0.25 | 0.919 | 0.013 | 0.229 |
| 0.4 | 0.937 | 0.013 | 0.171 |
| 0.5 | 0.955 | 0.013 | 0.114 |
| 0.6 | 0.955 | 0.013 | 0.114 |
| 0.7 | 0.973 | 0.013 | 0.057 |
| 0.8 | 0.892 | 0.145 | 0.029 |
| 0.9 | 0.396 | 0.882 | 0.000 |
