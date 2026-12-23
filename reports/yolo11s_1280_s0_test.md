# yolo11s_1280_s0 on test

125 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.701, mAP50-95 0.491

| class | AP50 |
|---|---|
| healthy | 0.884 |
| FM | 0.970 |
| shriveled | 0.641 |
| fungus | 0.684 |
| broken | 0.888 |
| immature | 0.301 |
| damage | 0.772 |
| weeveled | 0.674 |
| discolored | 0.500 |

## Tray-level grading (count basis)
- verdict agreement: 0.928 [0.880, 0.968]
- trays whose labeled verdict is FAIL: 72, PASS: 53 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.170 [0.075, 0.264]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=7): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.018 [-1.300, 1.090] |
| damaged | 8.422 [4.247, 13.162] |
| discolored | -0.146 [-0.328, 0.006] |
| shriveled_immature | -3.398 [-8.013, 0.810] |
| weevilled | 1.606 [-0.318, 4.256] |
| fungus | -1.633 [-4.694, 1.171] |
| broken | 0.188 [-1.539, 1.650] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.928 | 0.000 | 0.170 |
| 0.25 | 0.928 | 0.000 | 0.170 |
| 0.4 | 0.936 | 0.000 | 0.151 |
| 0.5 | 0.960 | 0.000 | 0.094 |
| 0.6 | 0.968 | 0.000 | 0.075 |
| 0.7 | 0.968 | 0.014 | 0.057 |
| 0.8 | 0.920 | 0.111 | 0.038 |
| 0.9 | 0.536 | 0.792 | 0.019 |
