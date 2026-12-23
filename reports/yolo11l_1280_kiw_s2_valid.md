# yolo11l_1280_kiw_s2 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.742, mAP50-95 0.515

| class | AP50 |
|---|---|
| healthy | 0.954 |
| FM | 0.954 |
| shriveled | 0.919 |
| fungus | 0.653 |
| broken | 0.882 |
| immature | 0.437 |
| damage | 0.833 |
| weeveled | 0.592 |
| discolored | 0.452 |

## Tray-level grading (count basis)
- verdict agreement: 0.928 [0.874, 0.973]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.229 [0.086, 0.371]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.196 [-0.077, 0.559] |
| damaged | -2.657 [-5.355, -0.454] |
| discolored | -0.280 [-0.474, -0.103] |
| shriveled_immature | -0.238 [-1.646, 0.782] |
| weevilled | 2.241 [0.512, 4.248] |
| broken | 0.590 [-0.062, 1.495] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.928 | 0.000 | 0.229 |
| 0.25 | 0.928 | 0.000 | 0.229 |
| 0.4 | 0.946 | 0.000 | 0.171 |
| 0.5 | 0.955 | 0.000 | 0.143 |
| 0.6 | 0.955 | 0.000 | 0.143 |
| 0.7 | 0.973 | 0.000 | 0.086 |
| 0.8 | 0.928 | 0.092 | 0.029 |
| 0.9 | 0.387 | 0.895 | 0.000 |
