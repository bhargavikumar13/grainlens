"""Train the kernel-crop classifier (ultralytics YOLO11-cls). Usage: python scripts/train_cls.py configs/cls/yolo11s_cls_224.yaml"""
import sys
from pathlib import Path

import yaml

cfg = yaml.safe_load(open(sys.argv[1]))
from ultralytics import YOLO  # noqa: E402

project = Path(cfg["project"]).resolve()
last = project / cfg["name"] / "weights" / "last.pt"
if last.exists():
    YOLO(str(last)).train(resume=True)
else:
    YOLO(cfg["model"]).train(data=cfg["data"], imgsz=cfg["imgsz"], epochs=cfg["epochs"], batch=cfg["batch"], seed=cfg["seed"],
                             patience=cfg["patience"], workers=cfg["workers"], project=str(project), name=cfg["name"],
                             save_period=10, **cfg.get("augment", {}))
(project / cfg["name"]).mkdir(parents=True, exist_ok=True)
(project / cfg["name"] / "config_used.yaml").write_text(yaml.safe_dump(cfg))
