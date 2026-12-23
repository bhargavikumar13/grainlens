from grainlens.infer.review import consensus_detections, review_consensus, review_single


def det(cls, conf, x, y):
    return {"cls": cls, "conf": conf, "box": [x, y, 0.04, 0.04]}


def tray(n_healthy, defect=None, conf=0.6):
    d = [det("healthy", 0.9, 0.02 + 0.03 * (i % 30), 0.1 + 0.05 * (i // 30)) for i in range(n_healthy)]
    if defect:
        d.append(det(defect, conf, 0.95, 0.95))
    return d


def test_confident_verdicts_stay_pass_or_fail():
    assert review_single(tray(100))["status"] == "PASS"
    assert review_single(tray(10, "fungus", conf=0.95))["status"] == "FAIL"


def test_shaky_defect_gives_review():
    # one weevilled kernel in 80 = 1.25% > 1.0% limit if trusted at 0.5, ignored at floor 0.7
    r = review_single(tray(80, "weeveled", conf=0.5))
    assert r["status"] == "REVIEW" and r["disputed"] == ["weevilled"]


def test_consensus_needs_all_models_to_agree():
    a, b, c = tray(80, "weeveled", 0.8), tray(80), tray(80)
    maj, una = consensus_detections([a, b, c])
    assert sum(1 for d in maj if d["cls"] == "weeveled") == 0   # 1 of 3 votes loses to healthy
    # two of three models flag it: the majority keeps it but it is not unanimous -> REVIEW
    r = review_consensus([tray(80, "weeveled", 0.8), tray(80, "weeveled", 0.7), tray(80)])
    assert r["status"] == "REVIEW"
    assert review_consensus([tray(80, "weeveled", 0.8)] * 3)["status"] == "FAIL"
