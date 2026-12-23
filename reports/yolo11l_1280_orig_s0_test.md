# yolo11l_1280_orig_s0 on test

81 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.940, mAP50-95 0.794

| class | AP50 |
|---|---|
| healthy | 0.963 |
| FM | 0.975 |
| shriveled | 0.959 |
| fungus | 0.987 |
| broken | 0.948 |
| immature | 0.953 |
| damage | 0.950 |
| weeveled | 0.959 |
| discolored | 0.766 |

## Tray-level grading (count basis)
- verdict agreement: 1.000 [1.000, 1.000]
- trays whose labeled verdict is FAIL: 54, PASS: 27 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.000 [0.000, 0.000]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=2): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.077 [0.014, 0.162] |
| damaged | 0.190 [-0.158, 0.756] |
| discolored | 0.012 [-0.028, 0.064] |
| shriveled_immature | -0.052 [-0.205, 0.047] |
| weevilled | -0.123 [-0.256, -0.028] |
| broken | -0.009 [-0.135, 0.127] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 1.000 | 0.000 | 0.000 |
| 0.25 | 1.000 | 0.000 | 0.000 |
| 0.4 | 1.000 | 0.000 | 0.000 |
| 0.5 | 1.000 | 0.000 | 0.000 |
| 0.6 | 1.000 | 0.000 | 0.000 |
| 0.7 | 1.000 | 0.000 | 0.000 |
| 0.8 | 1.000 | 0.000 | 0.000 |
| 0.9 | 0.667 | 0.500 | 0.000 |
