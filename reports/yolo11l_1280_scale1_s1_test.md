# yolo11l_1280_scale1_s1 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.679, mAP50-95 0.502

| class | AP50 |
|---|---|
| healthy | 0.927 |
| FM | 0.955 |
| shriveled | 0.641 |
| fungus | 0.767 |
| broken | 0.935 |
| immature | 0.400 |
| damage | 0.515 |
| weeveled | 0.520 |
| discolored | 0.451 |

## Tray-level grading (count basis)
- verdict agreement: 0.960 [0.920, 0.992]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.094 [0.019, 0.189]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=9): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 1.057 [-0.112, 2.797] |
| damaged | 1.466 [-2.512, 5.594] |
| discolored | -0.211 [-0.375, -0.084] |
| shriveled_immature | -2.370 [-5.893, 0.398] |
| weevilled | 1.354 [-1.258, 4.400] |
| broken | 2.413 [0.380, 4.982] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.960 | 0.000 | 0.094 |
| 0.25 | 0.960 | 0.000 | 0.094 |
| 0.4 | 0.960 | 0.014 | 0.075 |
| 0.5 | 0.960 | 0.014 | 0.075 |
| 0.6 | 0.968 | 0.014 | 0.057 |
| 0.7 | 0.976 | 0.014 | 0.038 |
| 0.8 | 0.928 | 0.111 | 0.019 |
| 0.9 | 0.504 | 0.861 | 0.000 |
