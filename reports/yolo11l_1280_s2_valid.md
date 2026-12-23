# yolo11l_1280_s2 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.765, mAP50-95 0.532

| class | AP50 |
|---|---|
| healthy | 0.972 |
| FM | 0.955 |
| shriveled | 0.897 |
| fungus | 0.823 |
| broken | 0.871 |
| immature | 0.419 |
| damage | 0.885 |
| weeveled | 0.576 |
| discolored | 0.489 |

## Tray-level grading (count basis)
- verdict agreement: 0.946 [0.901, 0.982]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.171 [0.057, 0.286]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.188 [-0.024, 0.448] |
| damaged | -1.955 [-5.512, 1.226] |
| discolored | -0.233 [-0.411, -0.081] |
| shriveled_immature | 0.711 [-0.725, 2.437] |
| weevilled | -1.392 [-3.599, 0.478] |
| broken | 0.013 [-0.235, 0.265] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.946 | 0.000 | 0.171 |
| 0.25 | 0.946 | 0.000 | 0.171 |
| 0.4 | 0.955 | 0.000 | 0.143 |
| 0.5 | 0.991 | 0.000 | 0.029 |
| 0.6 | 0.991 | 0.013 | 0.000 |
| 0.7 | 0.964 | 0.053 | 0.000 |
| 0.8 | 0.928 | 0.105 | 0.000 |
| 0.9 | 0.315 | 1.000 | 0.000 |
