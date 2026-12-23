# yolo11l_1280_scale1_s2 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.760, mAP50-95 0.527

| class | AP50 |
|---|---|
| healthy | 0.971 |
| FM | 0.956 |
| shriveled | 0.915 |
| fungus | 0.679 |
| broken | 0.895 |
| immature | 0.438 |
| damage | 0.671 |
| weeveled | 0.756 |
| discolored | 0.558 |

## Tray-level grading (count basis)
- verdict agreement: 0.955 [0.910, 0.991]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.143 [0.029, 0.257]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.365 [0.164, 0.627] |
| damaged | -2.122 [-4.821, 0.083] |
| discolored | -0.148 [-0.291, -0.027] |
| shriveled_immature | 1.209 [-0.256, 3.383] |
| weevilled | -0.107 [-0.507, 0.348] |
| broken | 0.133 [-0.214, 0.682] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.955 | 0.000 | 0.143 |
| 0.25 | 0.955 | 0.000 | 0.143 |
| 0.4 | 0.964 | 0.000 | 0.114 |
| 0.5 | 0.964 | 0.000 | 0.114 |
| 0.6 | 0.982 | 0.000 | 0.057 |
| 0.7 | 0.973 | 0.039 | 0.000 |
| 0.8 | 0.892 | 0.158 | 0.000 |
| 0.9 | 0.315 | 1.000 | 0.000 |
