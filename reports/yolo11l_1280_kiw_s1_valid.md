# yolo11l_1280_kiw_s1 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.726, mAP50-95 0.506

| class | AP50 |
|---|---|
| healthy | 0.958 |
| FM | 0.953 |
| shriveled | 0.938 |
| fungus | 0.750 |
| broken | 0.837 |
| immature | 0.397 |
| damage | 0.704 |
| weeveled | 0.458 |
| discolored | 0.537 |

## Tray-level grading (count basis)
- verdict agreement: 0.937 [0.892, 0.982]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.200 [0.086, 0.343]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.217 [0.035, 0.415] |
| damaged | -0.880 [-4.749, 2.695] |
| discolored | 0.016 [-0.159, 0.199] |
| shriveled_immature | -1.587 [-3.103, -0.445] |
| weevilled | -0.360 [-3.344, 2.497] |
| broken | 2.266 [0.983, 3.977] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.937 | 0.000 | 0.200 |
| 0.25 | 0.937 | 0.000 | 0.200 |
| 0.4 | 0.955 | 0.000 | 0.143 |
| 0.5 | 0.955 | 0.000 | 0.143 |
| 0.6 | 0.991 | 0.000 | 0.029 |
| 0.7 | 1.000 | 0.000 | 0.000 |
| 0.8 | 0.865 | 0.197 | 0.000 |
| 0.9 | 0.396 | 0.882 | 0.000 |
