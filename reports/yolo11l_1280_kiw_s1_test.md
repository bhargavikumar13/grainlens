# yolo11l_1280_kiw_s1 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.666, mAP50-95 0.491

| class | AP50 |
|---|---|
| healthy | 0.901 |
| FM | 0.964 |
| shriveled | 0.669 |
| fungus | 0.842 |
| broken | 0.900 |
| immature | 0.234 |
| damage | 0.637 |
| weeveled | 0.335 |
| discolored | 0.509 |

## Tray-level grading (count basis)
- verdict agreement: 0.864 [0.800, 0.920]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.321 [0.208, 0.453]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=9): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 1.134 [0.289, 2.458] |
| damaged | 5.213 [1.696, 9.075] |
| discolored | -0.097 [-0.211, 0.009] |
| shriveled_immature | -1.840 [-4.508, 0.245] |
| weevilled | 0.818 [-1.795, 3.458] |
| broken | 1.483 [-0.079, 3.521] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.864 | 0.000 | 0.321 |
| 0.25 | 0.864 | 0.000 | 0.321 |
| 0.4 | 0.864 | 0.000 | 0.321 |
| 0.5 | 0.880 | 0.000 | 0.283 |
| 0.6 | 0.912 | 0.000 | 0.208 |
| 0.7 | 0.928 | 0.000 | 0.170 |
| 0.8 | 0.904 | 0.083 | 0.113 |
| 0.9 | 0.488 | 0.889 | 0.000 |
