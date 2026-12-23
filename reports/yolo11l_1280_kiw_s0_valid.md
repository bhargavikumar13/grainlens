# yolo11l_1280_kiw_s0 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.707, mAP50-95 0.498

| class | AP50 |
|---|---|
| healthy | 0.964 |
| FM | 0.947 |
| shriveled | 0.879 |
| fungus | 0.726 |
| broken | 0.792 |
| immature | 0.422 |
| damage | 0.692 |
| weeveled | 0.381 |
| discolored | 0.563 |

## Tray-level grading (count basis)
- verdict agreement: 0.928 [0.874, 0.973]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.229 [0.114, 0.371]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | -0.028 [-0.200, 0.130] |
| damaged | 1.053 [-3.028, 5.403] |
| discolored | 0.038 [-0.117, 0.186] |
| shriveled_immature | 1.830 [-0.050, 4.022] |
| weevilled | -3.360 [-6.505, -0.752] |
| broken | -0.380 [-1.523, 0.697] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.928 | 0.000 | 0.229 |
| 0.25 | 0.928 | 0.000 | 0.229 |
| 0.4 | 0.937 | 0.000 | 0.200 |
| 0.5 | 0.937 | 0.000 | 0.200 |
| 0.6 | 0.928 | 0.013 | 0.200 |
| 0.7 | 0.928 | 0.053 | 0.114 |
| 0.8 | 0.856 | 0.184 | 0.057 |
| 0.9 | 0.315 | 1.000 | 0.000 |
