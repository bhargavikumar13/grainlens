# yolo11l_1280_orig_s2 on test

81 labeled images. Counting threshold 0.25, class-agnostic merge IoU 0.5.
Bootstrap 95% CIs resample images; the split shares physical collections with training (see docs/data_audit.md), so treat these as optimistic.

## Detection (pycocotools)
- mAP50 0.941, mAP50-95 0.789

| class | AP50 |
|---|---|
| healthy | 0.959 |
| FM | 0.976 |
| shriveled | 0.946 |
| fungus | 0.979 |
| broken | 0.948 |
| immature | 0.951 |
| damage | 0.980 |
| weeveled | 0.960 |
| discolored | 0.767 |

## Tray-level grading (count basis)
- verdict agreement: 0.988 [0.963, 1.000]
- trays whose labeled verdict is FAIL: 54, PASS: 27 (agreement is easy on single-class trays; the near-limit rows are the informative ones)
- false-fail rate (true pass called fail): 0.037 [0.000, 0.111]
- missed-fail rate (true fail called pass): 0.000 [0.000, 0.000]
- agreement on trays near a limit (n=2): 1.000 [1.000, 1.000]

Mean signed error of predicted refraction share (predicted - labeled, percentage points):

| refraction | mean error [95% CI] |
|---|---|
| foreign_matter | -0.069 [-0.215, 0.047] |
| damaged | 0.189 [-0.157, 0.752] |
| discolored | -0.006 [-0.041, 0.022] |
| shriveled_immature | 0.043 [-0.022, 0.131] |
| weevilled | -0.051 [-0.183, 0.086] |
| broken | -0.036 [-0.133, 0.033] |

## Legacy confidence floor (low-confidence detections counted as healthy)

| floor | verdict agreement | missed-fail rate | false-fail rate |
|---|---|---|---|
| 0.0 | 0.988 | 0.000 | 0.037 |
| 0.25 | 0.988 | 0.000 | 0.037 |
| 0.4 | 0.988 | 0.000 | 0.037 |
| 0.5 | 0.988 | 0.000 | 0.037 |
| 0.6 | 1.000 | 0.000 | 0.000 |
| 0.7 | 1.000 | 0.000 | 0.000 |
| 0.8 | 1.000 | 0.000 | 0.000 |
| 0.9 | 0.630 | 0.556 | 0.000 |
