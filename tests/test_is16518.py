from grainlens.grading.is16518 import grade_is16518


def tray(**kw):
    return {"healthy": 0, **kw}


def test_clean_tray_is_grade_i():
    r = grade_is16518(tray(healthy=300))
    assert r.grade == "I" and r.label == "Grade I"


def test_limits_are_inclusive_and_best_grade_wins():
    # 2 damaged of 200 = 1.0% -> at Grade I limit (1.0) -> still Grade I
    assert grade_is16518(tray(healthy=198, damage=2)).grade == "I"
    # 3 of 200 = 1.5% -> over I (1.0), within II (2.0)
    r = grade_is16518(tray(healthy=197, damage=3))
    assert r.grade == "II" and r.failing_by_grade["I"] == ["damaged"]


def test_worst_refraction_sets_the_grade():
    # damaged 1.0% (I ok) but weevilled 5.0% (over II 4.0, within III 6.0) -> III
    r = grade_is16518(tray(healthy=188, damage=2, weeveled=10))
    assert r.grade == "III"


def test_shriveled_and_immature_share_one_refraction():
    # 5 shriveled + 5 immature of 200 = 5.0% -> over II (4.0), within III (6.0)
    assert grade_is16518(tray(healthy=190, shriveled=5, immature=5)).grade == "III"


def test_fungus_counts_as_damaged():
    assert grade_is16518(tray(healthy=197, fungus=3)).grade == "II"


def test_below_grade_iv():
    r = grade_is16518(tray(healthy=190, damage=10))     # 5.0% damaged > 4.0
    assert r.grade is None and r.label == "Below Grade IV"


def test_ungraded_classes_do_not_change_the_grade():
    # broken, discolored and FM are not in the graded set
    assert grade_is16518(tray(healthy=100, broken=30, discolored=30, FM=20)).grade == "I"
