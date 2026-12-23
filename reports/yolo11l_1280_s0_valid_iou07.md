# yolo11l_1280_s0 on valid

111 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.812, mAP50-95 0.577

| class | AP50 |
|---|---|
| healthy | 0.971 |
| FM | 0.960 |
| shriveled | 0.849 |
| fungus | 0.903 |
| broken | 0.910 |
| immature | 0.484 |
| damage | 0.940 |
| weeveled | 0.722 |
| discolored | 0.573 |

## Tray-level grading (count basis)
- verdict agreement: 0.982 [0.955, 1.000]
- trays whose labeled verdict is FAIL: 76, PASS: 35 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.057 [0.000, 0.143]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=16): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.043 [-0.123, 0.191] |
| damaged | 0.759 [-1.829, 3.193] |
| discolored | -0.159 [-0.286, -0.045] |
| shriveled_immature | 0.317 [-0.094, 0.819] |
| weevilled | -1.992 [-3.776, -0.480] |
| broken | 0.124 [-0.059, 0.304] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.982 | 0.000 | 0.057 |
| 0.25 | 0.982 | 0.000 | 0.057 |
| 0.4 | 0.982 | 0.000 | 0.057 |
| 0.5 | 0.982 | 0.000 | 0.057 |
| 0.6 | 0.991 | 0.000 | 0.029 |
| 0.7 | 1.000 | 0.000 | 0.000 |
| 0.8 | 0.946 | 0.079 | 0.000 |
| 0.9 | 0.414 | 0.855 | 0.000 |
