# yolo11l_1280_s1 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.718, mAP50-95 0.530

| class | AP50 |
|---|---|
| healthy | 0.913 |
| FM | 0.962 |
| shriveled | 0.748 |
| fungus | 0.843 |
| broken | 0.941 |
| immature | 0.397 |
| damage | 0.541 |
| weeveled | 0.632 |
| discolored | 0.487 |

## Tray-level grading (count basis)
- verdict agreement: 0.944 [0.904, 0.976]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.113 [0.038, 0.208]
- missed-fail rate (true fail called pass): 0.014 [0.000, 0.042]
- agreement on trays near a limit (n=9): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 1.495 [0.333, 3.004] |
| damaged | 1.153 [-1.377, 3.557] |
| discolored | -0.196 [-0.383, -0.027] |
| shriveled_immature | -0.526 [-2.427, 1.067] |
| weevilled | -0.696 [-2.134, 0.328] |
| broken | 0.787 [0.006, 1.930] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.944 | 0.014 | 0.113 |
| 0.25 | 0.944 | 0.014 | 0.113 |
| 0.4 | 0.952 | 0.014 | 0.094 |
| 0.5 | 0.960 | 0.014 | 0.075 |
| 0.6 | 0.968 | 0.014 | 0.057 |
| 0.7 | 0.968 | 0.014 | 0.057 |
| 0.8 | 0.960 | 0.042 | 0.038 |
| 0.9 | 0.600 | 0.694 | 0.000 |
