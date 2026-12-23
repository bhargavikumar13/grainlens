# yolo11l_1280_s2 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.729, mAP50-95 0.532

| class | AP50 |
|---|---|
| healthy | 0.918 |
| FM | 0.972 |
| shriveled | 0.569 |
| fungus | 0.891 |
| broken | 0.926 |
| immature | 0.387 |
| damage | 0.734 |
| weeveled | 0.748 |
| discolored | 0.413 |

## Tray-level grading (count basis)
- verdict agreement: 0.952 [0.912, 0.984]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.113 [0.038, 0.208]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=9): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.731 [0.010, 2.042] |
| damaged | 1.850 [-0.753, 5.151] |
| discolored | -0.257 [-0.438, -0.106] |
| shriveled_immature | -1.770 [-5.076, 0.964] |
| weevilled | 0.823 [-0.386, 2.837] |
| broken | 1.018 [0.062, 2.191] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.952 | 0.000 | 0.113 |
| 0.25 | 0.952 | 0.000 | 0.113 |
| 0.4 | 0.952 | 0.000 | 0.113 |
| 0.5 | 0.960 | 0.000 | 0.094 |
| 0.6 | 0.960 | 0.000 | 0.094 |
| 0.7 | 0.968 | 0.014 | 0.057 |
| 0.8 | 0.944 | 0.069 | 0.038 |
| 0.9 | 0.552 | 0.778 | 0.000 |
