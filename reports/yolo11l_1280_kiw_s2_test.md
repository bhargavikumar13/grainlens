# yolo11l_1280_kiw_s2 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.716, mAP50-95 0.532

| class | AP50 |
|---|---|
| healthy | 0.899 |
| FM | 0.968 |
| shriveled | 0.596 |
| fungus | 0.842 |
| broken | 0.945 |
| immature | 0.389 |
| damage | 0.731 |
| weeveled | 0.673 |
| discolored | 0.403 |

## Tray-level grading (count basis)
- verdict agreement: 0.872 [0.816, 0.928]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.302 [0.189, 0.415]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=9): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 1.098 [0.122, 2.550] |
| damaged | 8.060 [3.010, 13.378] |
| discolored | -0.260 [-0.453, -0.102] |
| shriveled_immature | -0.793 [-4.354, 2.414] |
| weevilled | 0.297 [-1.187, 1.756] |
| broken | 0.572 [0.146, 1.159] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.872 | 0.000 | 0.302 |
| 0.25 | 0.872 | 0.000 | 0.302 |
| 0.4 | 0.872 | 0.000 | 0.302 |
| 0.5 | 0.880 | 0.000 | 0.283 |
| 0.6 | 0.912 | 0.000 | 0.208 |
| 0.7 | 0.912 | 0.014 | 0.189 |
| 0.8 | 0.920 | 0.014 | 0.170 |
| 0.9 | 0.536 | 0.764 | 0.057 |
