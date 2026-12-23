# yolo11l_1280_aug1_s1 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.793, mAP50-95 0.531

| class | AP50 |
|---|---|
| healthy | 0.973 |
| FM | 0.957 |
| shriveled | 0.882 |
| fungus | 0.764 |
| broken | 0.904 |
| immature | 0.432 |
| damage | 0.915 |
| weeveled | 0.803 |
| discolored | 0.508 |

## Tray-level grading (count basis)
- verdict agreement: 0.991 [0.973, 1.000]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.029 [0.000, 0.086]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | -0.072 [-0.277, 0.091] |
| damaged | -2.013 [-4.059, -0.732] |
| discolored | -0.147 [-0.295, -0.014] |
| shriveled_immature | -0.834 [-1.719, -0.159] |
| weevilled | 0.386 [-0.077, 0.959] |
| broken | 0.341 [0.068, 0.683] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.991 | 0.000 | 0.029 |
| 0.25 | 0.991 | 0.000 | 0.029 |
| 0.4 | 1.000 | 0.000 | 0.000 |
| 0.5 | 1.000 | 0.000 | 0.000 |
| 0.6 | 1.000 | 0.000 | 0.000 |
| 0.7 | 1.000 | 0.000 | 0.000 |
| 0.8 | 0.946 | 0.079 | 0.000 |
| 0.9 | 0.351 | 0.947 | 0.000 |
