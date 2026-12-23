# yolo11l_1280_aug1_s1 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.783, mAP50-95 0.477

| class | AP50 |
|---|---|
| healthy | 0.933 |
| FM | 0.975 |
| shriveled | 0.792 |
| fungus | 0.829 |
| broken | 0.945 |
| immature | 0.436 |
| damage | 0.883 |
| weeveled | 0.786 |
| discolored | 0.466 |

## Tray-level grading (count basis)
- verdict agreement: 0.952 [0.912, 0.984]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.113 [0.038, 0.208]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=9): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.516 [-0.014, 1.497] |
| damaged | 0.257 [-1.490, 2.391] |
| discolored | -0.141 [-0.286, -0.024] |
| shriveled_immature | -1.066 [-3.091, 0.330] |
| weevilled | 1.892 [0.004, 4.570] |
| broken | 1.270 [0.053, 3.008] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.952 | 0.000 | 0.113 |
| 0.25 | 0.952 | 0.000 | 0.113 |
| 0.4 | 0.968 | 0.000 | 0.075 |
| 0.5 | 0.976 | 0.000 | 0.057 |
| 0.6 | 0.984 | 0.000 | 0.038 |
| 0.7 | 0.976 | 0.014 | 0.038 |
| 0.8 | 0.984 | 0.028 | 0.000 |
| 0.9 | 0.488 | 0.889 | 0.000 |
