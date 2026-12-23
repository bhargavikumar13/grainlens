# yolo11l_1280_s1 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.777, mAP50-95 0.554

| class | AP50 |
|---|---|
| healthy | 0.972 |
| FM | 0.965 |
| shriveled | 0.894 |
| fungus | 0.799 |
| broken | 0.877 |
| immature | 0.518 |
| damage | 0.783 |
| weeveled | 0.615 |
| discolored | 0.570 |

## Tray-level grading (count basis)
- verdict agreement: 0.982 [0.955, 1.000]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.057 [0.000, 0.143]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.401 [0.159, 0.666] |
| damaged | -0.145 [-3.050, 2.744] |
| discolored | -0.189 [-0.322, -0.069] |
| shriveled_immature | -0.459 [-1.816, 0.332] |
| weevilled | -2.109 [-4.189, -0.430] |
| broken | 0.459 [-0.032, 1.181] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.982 | 0.000 | 0.057 |
| 0.25 | 0.982 | 0.000 | 0.057 |
| 0.4 | 0.991 | 0.000 | 0.029 |
| 0.5 | 0.991 | 0.013 | 0.000 |
| 0.6 | 0.982 | 0.026 | 0.000 |
| 0.7 | 0.964 | 0.053 | 0.000 |
| 0.8 | 0.919 | 0.118 | 0.000 |
| 0.9 | 0.423 | 0.842 | 0.000 |
