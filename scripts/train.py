"""Train one detector from a config in configs/train/. Resumes automatically after a requeue.

Usage: python scripts/train.py configs/train/yolo11l_1280_s0.yaml
Writes runs/<name>/ (weights, results.csv) plus runs/<name>/config_used.yaml and git/package info.
"""
import platform
import shutil
import sys
from pathlib import Path

import yaml

cfg_path = Path(sys.argv[1])
cfg = yaml.safe_load(cfg_path.read_text())
try:
    from ultralytics import YOLO
    import ultralytics
except ImportError:
    sys.exit("pip install ultralytics  (on the cluster, inside the Singularity/conda environment)")

# Absolute project path: ultralytics nests a relative one under runs/detect/, which broke resume detection.
project = Path(cfg["project"]).resolve()
run_dir = project / cfg["name"]
last = run_dir / "weights" / "last.pt"
if last.exists():                      # --requeue after a node shutdown: continue, don't restart
    print(f"resuming from {last}")
    YOLO(str(last)).train(resume=True)
else:
    model = YOLO(cfg["model"])
    model.train(data=cfg["data"], imgsz=cfg["imgsz"], epochs=cfg["epochs"], batch=cfg["batch"],
                seed=cfg["seed"], patience=cfg["patience"], workers=cfg["workers"], **cfg.get("augment", {}),
                project=str(project), name=cfg["name"], exist_ok=True, save_period=10, deterministic=True)
run_dir.mkdir(parents=True, exist_ok=True)
shutil.copy(cfg_path, run_dir / "config_used.yaml")
(run_dir / "env.txt").write_text(f"ultralytics {ultralytics.__version__}\npython {platform.python_version()}\n")
