from PIL import Image

from grainlens.data.crops import crop_window
from grainlens.infer.two_stage import reclassify


def test_crop_window_pads_and_clips():
    assert crop_window([0.5, 0.5, 0.1, 0.1], 1000, 1000, pad=0.0) == (450, 450, 550, 550)
    x1, y1, x2, y2 = crop_window([0.02, 0.02, 0.1, 0.1], 1000, 1000, pad=0.5)
    assert x1 == 0 and y1 == 0 and x2 > 70            # clipped at the border
    assert crop_window([0.5, 0.5, 0.001, 0.001], 1000, 1000) is None   # degenerate


def test_reclassify_relabels_but_keeps_detector_confidence():
    im = Image.new("RGB", (400, 400))
    dets = [{"cls": "healthy", "conf": 0.9, "box": [0.5, 0.5, 0.2, 0.2]},
            {"cls": "healthy", "conf": 0.4, "box": [0.1, 0.1, 0.0005, 0.0005]}]   # second box is too small to crop
    out = reclassify(im, dets, lambda crops: [("weeveled", 0.8) for _ in crops])
    assert out[0]["cls"] == "weeveled" and out[0]["det_cls"] == "healthy" and out[0]["conf"] == 0.9 and out[0]["cls_conf"] == 0.8
    assert out[1]["cls"] == "healthy" and out[1]["cls_conf"] is None   # left as the detector had it
