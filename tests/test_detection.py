import random

from grainlens.eval.detection import coco_metrics, merge_overlaps


def box(x, y):
    return [x, y, 0.05, 0.05]


def test_perfect_predictions_give_map_one():
    gt = {"a": [{"cls": "healthy", "box": box(0.2, 0.2)}, {"cls": "FM", "box": box(0.7, 0.7)}]}
    preds = {"a": [{"cls": b["cls"], "conf": 0.9, "box": b["box"]} for b in gt["a"]]}
    m = coco_metrics(gt, preds)
    assert abs(m["mAP50"] - 1.0) < 1e-6 and abs(m["AP50_per_class"]["healthy"] - 1.0) < 1e-6
    assert abs(m["mAP50_95"] - 1.0) < 1e-6   # regression: used to return -1 after the maxDets change


def test_wrong_class_scores_zero_for_that_class():
    gt = {"a": [{"cls": "healthy", "box": box(0.2, 0.2)}]}
    preds = {"a": [{"cls": "FM", "box": box(0.2, 0.2), "conf": 0.9}]}
    m = coco_metrics(gt, preds)
    assert m["AP50_per_class"]["healthy"] == 0.0


def test_merge_keeps_highest_confidence_per_kernel():
    d = [{"cls": "damage", "conf": 0.4, "box": box(0.5, 0.5)}, {"cls": "healthy", "conf": 0.8, "box": box(0.5, 0.5)},
         {"cls": "FM", "conf": 0.9, "box": box(0.1, 0.1)}, {"cls": "FM", "conf": 0.05, "box": box(0.9, 0.9)}]
    out = merge_overlaps(d, 0.5, min_conf=0.25)
    assert sorted((x["cls"] for x in out)) == ["FM", "healthy"]


def test_shuffling_detections_does_not_change_map():
    rng = random.Random(0)
    gt = {"a": [{"cls": "healthy", "box": box(0.1 * i + 0.05, 0.3)} for i in range(8)]}
    preds = [{"cls": "healthy", "conf": rng.random(), "box": b["box"]} for b in gt["a"]]
    m1 = coco_metrics(gt, {"a": preds})["mAP50"]
    rng.shuffle(preds)
    assert coco_metrics(gt, {"a": preds})["mAP50"] == m1


def test_crowded_image_over_100_kernels_is_not_capped():
    gt = {"a": [{"cls": "healthy", "box": [0.05 + 0.06 * (i % 15), 0.05 + 0.06 * (i // 15), 0.04, 0.04]} for i in range(150)]}
    preds = {"a": [{"cls": "healthy", "conf": 0.9, "box": b["box"]} for b in gt["a"]]}
    assert abs(coco_metrics(gt, preds)["mAP50"] - 1.0) < 1e-6
