# yolo11l_960_s0 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.727, mAP50-95 0.537

| class | AP50 |
|---|---|
| healthy | 0.881 |
| FM | 0.954 |
| shriveled | 0.557 |
| fungus | 0.849 |
| broken | 0.938 |
| immature | 0.361 |
| damage | 0.912 |
| weeveled | 0.586 |
| discolored | 0.507 |

## Tray-level grading (count basis)
- verdict agreement: 0.960 [0.928, 0.992]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.094 [0.019, 0.170]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=7): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 2.178 [0.351, 4.575] |
| damaged | 1.704 [-0.772, 4.741] |
| discolored | -0.103 [-0.209, -0.016] |
| shriveled_immature | -1.399 [-5.003, 1.514] |
| weevilled | -0.890 [-2.481, 0.163] |
| fungus | 0.885 [-1.768, 3.515] |
| broken | 2.449 [0.069, 5.603] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.960 | 0.000 | 0.094 |
| 0.25 | 0.960 | 0.000 | 0.094 |
| 0.4 | 0.968 | 0.000 | 0.075 |
| 0.5 | 0.968 | 0.000 | 0.075 |
| 0.6 | 0.960 | 0.014 | 0.075 |
| 0.7 | 0.976 | 0.014 | 0.038 |
| 0.8 | 0.952 | 0.069 | 0.019 |
| 0.9 | 0.672 | 0.569 | 0.000 |
