import pytest

from grainlens.grading.faq import grade_counts, round_half_up


def tray(**kw):
    return {"healthy": 0, **kw}


def test_all_healthy_passes():
    r = grade_counts(tray(healthy=200))
    assert r.passed and r.failing == []


def test_limit_is_inclusive():
    # 3 damaged of 200 = 1.5% -> exactly at limit -> pass
    assert grade_counts(tray(healthy=197, damage=3)).passed
    # 4 of 200 = 2.0% -> fail
    r = grade_counts(tray(healthy=196, damage=4))
    assert not r.passed and r.failing == ["damaged"]


def test_rounding_half_up_at_one_decimal():
    assert round_half_up(1.45, 1) == 1.5   # float repr of 1.45 must not round down
    assert round_half_up(1.449, 1) == 1.4
    # 3 of 199 = 1.5075% -> 1.5 -> pass (rounding is applied before the comparison)
    assert grade_counts(tray(healthy=196, damage=3)).passed


def test_foreign_matter_excluded_from_N():
    r = grade_counts(tray(healthy=100, FM=1))
    assert r.n_kernels == 100 and r.n_foreign == 1
    # FM share is of everything: 1/101 = 1.0% -> at limit -> pass
    assert r.refractions["foreign_matter"].percent == 1.0
    assert r.passed
    assert not grade_counts(tray(healthy=98, FM=2)).passed


def test_damage_and_discolored_are_separate_refractions():
    # 3 damage (1.5%) + 5 discolored (2.5%) would fail if merged under 1.5, pass if separate
    r = grade_counts(tray(healthy=192, damage=3, discolored=5))
    assert r.passed
    assert r.refractions["damaged"].count == 3
    assert r.refractions["discolored"].count == 5


def test_shriveled_and_immature_combine():
    assert grade_counts(tray(healthy=194, shriveled=3, immature=3)).passed  # 3.0%
    assert not grade_counts(tray(healthy=193, shriveled=4, immature=3)).passed


def test_fungus_counts_as_damaged():
    # 3 fungus of 200 = 1.5% damaged -> at limit; 4 -> fail under "damaged"
    assert grade_counts(tray(healthy=197, fungus=3)).passed
    r = grade_counts(tray(healthy=196, fungus=4))
    assert not r.passed and r.failing == ["damaged"]
    # damage + fungus add up inside the one refraction
    assert not grade_counts(tray(healthy=196, damage=2, fungus=2)).passed


def test_legacy_nil_fungus_variant_is_still_available_for_comparison():
    from pathlib import Path
    v = Path(__file__).resolve().parents[1] / "configs" / "variants" / "fungus_nil"
    r = grade_counts(tray(healthy=999, fungus=1), config_dir=v)
    assert not r.passed and r.failing == ["fungus"]


def test_broken_reported_not_graded():
    r = grade_counts(tray(healthy=50, broken=50))
    assert r.passed and r.refractions["broken"].passed is None


def test_worst_parameter_decides_overall():
    r = grade_counts(tray(healthy=180, damage=10, weeveled=10))
    assert not r.passed and set(r.failing) == {"damaged", "weevilled"}


def test_unknown_class_rejected():
    with pytest.raises(ValueError):
        grade_counts({"banana": 1})


def test_empty_tray_does_not_divide_by_zero():
    assert grade_counts({}).passed


def test_weights_default_is_count_based():
    t = tray(healthy=190, shriveled=4, immature=3)
    assert grade_counts(t).refractions["shriveled_immature"].percent == \
        grade_counts(t, weights={"shriveled": 1.0, "immature": 1.0}).refractions["shriveled_immature"].percent


def test_lighter_defects_can_flip_a_borderline_tray():
    # 7 shriveled of 200 = 3.5% by count (fail); at half weight the mass share is ~1.7% (pass)
    t = tray(healthy=193, shriveled=7)
    assert not grade_counts(t).passed
    assert grade_counts(t, weights={"shriveled": 0.5}).passed
