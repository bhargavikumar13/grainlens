# yolo11l_1280_aug1_s0 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.763, mAP50-95 0.518

| class | AP50 |
|---|---|
| healthy | 0.909 |
| FM | 0.971 |
| shriveled | 0.663 |
| fungus | 0.938 |
| broken | 0.934 |
| immature | 0.396 |
| damage | 0.912 |
| weeveled | 0.759 |
| discolored | 0.389 |

## Tray-level grading (count basis)
- verdict agreement: 0.936 [0.888, 0.976]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.151 [0.057, 0.245]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=9): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.882 [0.060, 2.087] |
| damaged | 1.522 [-1.115, 4.650] |
| discolored | -0.248 [-0.441, -0.092] |
| shriveled_immature | -0.931 [-4.197, 1.734] |
| weevilled | 1.061 [-0.097, 2.822] |
| broken | 0.203 [-0.040, 0.561] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.936 | 0.000 | 0.151 |
| 0.25 | 0.936 | 0.000 | 0.151 |
| 0.4 | 0.936 | 0.000 | 0.151 |
| 0.5 | 0.952 | 0.000 | 0.113 |
| 0.6 | 0.976 | 0.000 | 0.057 |
| 0.7 | 0.992 | 0.000 | 0.019 |
| 0.8 | 0.944 | 0.083 | 0.019 |
| 0.9 | 0.568 | 0.750 | 0.000 |
