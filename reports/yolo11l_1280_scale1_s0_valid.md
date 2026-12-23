# yolo11l_1280_scale1_s0 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.743, mAP50-95 0.520

| class | AP50 |
|---|---|
| healthy | 0.964 |
| FM | 0.953 |
| shriveled | 0.925 |
| fungus | 0.658 |
| broken | 0.872 |
| immature | 0.387 |
| damage | 0.718 |
| weeveled | 0.757 |
| discolored | 0.453 |

## Tray-level grading (count basis)
- verdict agreement: 0.928 [0.874, 0.973]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.229 [0.086, 0.371]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.113 [-0.028, 0.263] |
| damaged | -1.505 [-4.743, 1.441] |
| discolored | -0.254 [-0.440, -0.093] |
| shriveled_immature | 1.159 [-1.434, 4.016] |
| weevilled | 0.394 [-0.446, 1.252] |
| broken | 0.174 [-0.199, 0.575] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.928 | 0.000 | 0.229 |
| 0.25 | 0.928 | 0.000 | 0.229 |
| 0.4 | 0.928 | 0.000 | 0.229 |
| 0.5 | 0.946 | 0.000 | 0.171 |
| 0.6 | 0.955 | 0.000 | 0.143 |
| 0.7 | 0.964 | 0.013 | 0.086 |
| 0.8 | 0.937 | 0.079 | 0.029 |
| 0.9 | 0.414 | 0.855 | 0.000 |
