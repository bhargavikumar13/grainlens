# Model comparison (auto-generated from reports/*_valid.md and *_test.md)

Test split = 125 images, 72 FAIL / 53 PASS trays; near-limit subset only n=7. Valid/test share some physical collections with training (see data_audit.md), so treat as optimistic.

| run | split | mAP50 | mAP50-95 | verdict agr. | false-fail | missed-fail |
|---|---|---|---|---|---|---|
| yolo11l_1280_s0 | valid | 0.812 | 0.577 | 0.982 | 0.057 | 0.0 |
| yolo11l_1280_s1 | valid | 0.776 | 0.554 | 0.982 | 0.057 | 0.0 |
| yolo11l_1280_s2 | valid | 0.765 | 0.532 | 0.946 | 0.171 | 0.0 |
| yolo11l_960_s0 | valid | 0.765 | 0.529 | 0.892 | 0.343 | 0.0 |
| yolo11s_1280_s0 | valid | 0.792 | 0.555 | 0.991 | 0.029 | 0.0 |
| **yolo11l_1280 mean±SD (3 seeds)** | valid | 0.784 ± 0.025 | 0.554 ± 0.023 | 0.970 ± 0.021 | 0.095 ± 0.066 | 0.000 ± 0.000 |
| yolo11l_1280_s0 | test | 0.758 | 0.558 | 0.968 | 0.075 | 0.0 |
| yolo11l_1280_s1 | test | 0.718 | 0.53 | 0.944 | 0.113 | 0.014 |
| yolo11l_1280_s2 | test | 0.729 | 0.532 | 0.952 | 0.113 | 0.0 |
| yolo11l_960_s0 | test | 0.727 | 0.537 | 0.96 | 0.094 | 0.0 |
| yolo11s_1280_s0 | test | 0.701 | 0.491 | 0.928 | 0.17 | 0.0 |
| **yolo11l_1280 mean±SD (3 seeds)** | test | 0.735 ± 0.021 | 0.540 ± 0.016 | 0.955 ± 0.012 | 0.100 ± 0.022 | 0.005 ± 0.008 |
