# yolo11l_1280_orig_s1 on test

81 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.940, mAP50-95 0.789

| class | AP50 |
|---|---|
| healthy | 0.968 |
| FM | 0.975 |
| shriveled | 0.960 |
| fungus | 0.979 |
| broken | 0.938 |
| immature | 0.943 |
| damage | 0.966 |
| weeveled | 0.960 |
| discolored | 0.769 |

## Tray-level grading (count basis)
- verdict agreement: 0.975 [0.938, 1.000]
- trays whose labeled verdict is FAIL: 54, PASS: 27 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.074 [0.000, 0.185]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=2): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | 0.022 [-0.107, 0.141] |
| damaged | 0.121 [-0.321, 0.723] |
| discolored | 0.027 [-0.022, 0.104] |
| shriveled_immature | 0.895 [-0.011, 2.625] |
| weevilled | 0.012 [-0.101, 0.128] |
| broken | 1.144 [-0.215, 3.678] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.975 | 0.000 | 0.074 |
| 0.25 | 0.975 | 0.000 | 0.074 |
| 0.4 | 1.000 | 0.000 | 0.000 |
| 0.5 | 1.000 | 0.000 | 0.000 |
| 0.6 | 1.000 | 0.000 | 0.000 |
| 0.7 | 1.000 | 0.000 | 0.000 |
| 0.8 | 1.000 | 0.000 | 0.000 |
| 0.9 | 0.543 | 0.685 | 0.000 |
