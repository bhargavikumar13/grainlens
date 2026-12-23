from PIL import Image

from grainlens.infer.pipeline import draw_overlay, report


def det(cls, conf, x, y):
    return {"cls": cls, "conf": conf, "box": [x, y, 0.04, 0.04]}


def test_report_grades_and_applies_threshold():
    dets = [det("healthy", 0.9, 0.05 + 0.05 * i, 0.5) for i in range(18)] + [det("fungus", 0.6, 0.9, 0.9),
                                                                              det("damage", 0.1, 0.9, 0.1)]
    r = report(dets, min_conf=0.25)
    assert r["counts"] == {"healthy": 18, "fungus": 1}          # low-confidence damage dropped
    assert not r["passed"] and r["failing"] == ["damaged"]      # 1 fungus of 19 kernels = 5.3% damaged
    assert any(row[0] == "Damaged" and row[4] == "FAIL" for row in r["rows"])
    assert r["warnings"] and "mould" in r["warnings"][0]


def test_overlay_scales_large_images_and_keeps_aspect():
    im = Image.new("RGB", (4032, 3024))
    out = draw_overlay(im, [det("damage", 0.8, 0.5, 0.5)], max_side=1600)
    assert out.size == (1600, 1200)
