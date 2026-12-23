import csv
from pathlib import Path

from grainlens.data.groups import assign_splits, build_groups, leakage_report


def row(path, name, sha, ts=None, cc=None):
    cc = cc or {"healthy": 5}
    return {"path": path, "orig_name": name, "sha256": sha, "ts": ts, "cc": cc, "n_classes": len(cc), "split": "train"}


def test_exact_and_near_duplicates_share_a_group():
    rows = [row("a", "x1", "h1"), row("b", "x2", "h1"), row("c", "x3", "h2"), row("d", "x4", "h3")]
    g = build_groups(rows, [("c", "d")])
    sets = [set(x) for x in g]
    assert {0, 1} in sets and {2, 3} in sets


def test_camera_counter_and_time_links():
    rows = [row("a", "IMG_5219", "1"), row("b", "IMG_5220", "2"), row("c", "IMG_5300", "3"),
            row("d", "in_x", "4", ts=1000.0), row("e", "in_y", "5", ts=1200.0), row("f", "in_z", "6", ts=9000.0)]
    sets = [set(x) for x in build_groups(rows, [], seq_gap=2, time_gap=300)]
    assert {0, 1} in sets and {2} in sets and {3, 4} in sets and {5} in sets


def test_family_prefix_groups_together():
    rows = [row("a", "fusarium 1", "1"), row("b", "fusarium 9", "2"), row("c", "healthy 1", "3")]
    sets = [set(x) for x in build_groups(rows, [])]
    assert {0, 1} in sets and {2} in sets


def test_groups_never_split_and_no_leakage():
    rows = [row(f"p{i}", f"n{i}", f"h{i // 3}", cc={"healthy": 10, "FM": i % 4}) for i in range(60)]
    groups = build_groups(rows, [])
    asg = assign_splits(rows, groups, seed=1)
    for g in groups:
        assert len({asg[i] for i in g}) == 1
    assert leakage_report(rows, asg, [])["exact_dup_groups_across_splits"] == 0


def test_committed_split_has_no_group_spanning_splits():
    p = Path(__file__).resolve().parents[1] / "data" / "splits.csv"
    if not p.exists():
        return
    seen = {}
    for r in csv.DictReader(open(p)):
        assert seen.setdefault(r["group_id"], r["split"]) == r["split"]


def test_unlabeled_images_are_dropped_from_yolo_dataset(tmp_path):
    import json
    from grainlens.data.convert import build_yolo_dataset
    root = tmp_path / "orig"
    (root / "train").mkdir(parents=True)
    imgs = [{"id": 0, "file_name": "a.jpg", "width": 100, "height": 100},
            {"id": 1, "file_name": "b.jpg", "width": 100, "height": 100}]
    ann = [{"id": 0, "image_id": 0, "category_id": 1, "bbox": [10, 10, 20, 20]}]
    cats = [{"id": 0, "name": "Corn"}, {"id": 1, "name": "FM"}]
    (root / "train" / "_annotations.coco.json").write_text(json.dumps({"images": imgs, "annotations": ann, "categories": cats}))
    for n in ("a.jpg", "b.jpg"):
        (root / "train" / n).write_bytes(b"x")
    sp = tmp_path / "splits.csv"
    sp.write_text("path,orig_name,group_id,split,original_split\ntrain/a.jpg,a,0,train,train\ntrain/b.jpg,b,1,train,train\n")
    st = build_yolo_dataset(root, sp, tmp_path / "yolo")
    assert st["images"] == 1 and st["dropped_unlabeled"] == 1
    assert (tmp_path / "yolo/train/labels/a.txt").read_text().startswith("1 ")
    assert not (tmp_path / "yolo/train/labels/b.txt").exists()
    st2 = build_yolo_dataset(root, sp, tmp_path / "yolo2", drop_unlabeled=False)
    assert st2["images"] == 2
