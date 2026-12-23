from grainlens.eval.grading_eval import bootstrap_ci, counts_from_detections, evaluate, floor_sweep
from grainlens.eval.sensitivity import critical_count_share


def dets(cls, n, conf=0.9):
    return [{"cls": cls, "conf": conf}] * n


def test_floor_turns_low_confidence_defects_into_healthy():
    d = dets("healthy", 190) + dets("damage", 10, conf=0.5)
    assert counts_from_detections(d, 0.0)["damage"] == 10
    assert counts_from_detections(d, 0.6) == {"healthy": 200}


def test_floor_creates_missed_fails():
    gts = {"t": {"healthy": 190, "damage": 10}}
    preds = {"t": dets("healthy", 190) + dets("damage", 10, conf=0.5)}
    assert evaluate(preds, gts, 0.0)["verdict_agreement"][0] == 1.0
    assert evaluate(preds, gts, 0.6)["missed_fail_rate"][0] == 1.0
    assert floor_sweep(preds, gts, floors=(0.0, 0.6))[1]["missed_fail_rate"] == 1.0


def test_bootstrap_ci_brackets_the_mean_and_is_deterministic():
    v = [1.0] * 30 + [0.0] * 10
    m, lo, hi = bootstrap_ci(v)
    assert lo <= m <= hi and (m, lo, hi) == bootstrap_ci(v)


def test_critical_count_share_matches_definition():
    assert abs(critical_count_share(3.0, 1.0) - 3.0) < 1e-9
    p = critical_count_share(3.0, 0.5) / 100
    assert abs(0.5 * p / (1 - p + 0.5 * p) - 0.03) < 1e-9
