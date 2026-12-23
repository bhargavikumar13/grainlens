#!/bin/bash
#SBATCH --account=csci_ga_2271-2026fa
#SBATCH --partition=c12m85-a100-1
#SBATCH --gres=gpu:1
#SBATCH --time=00:20:00
#SBATCH --job-name=grainlens-iou07
#SBATCH --output=logs/%x-%j.out
# Eval-only: re-score a finished run with predict NMS IoU 0.7 (ultralytics default) to test whether it explains
# our mAP50 0.812 vs ultralytics 0.836. Writes new files; existing reports are untouched.
# Usage: sbatch scripts/slurm/eval_iou07.sbatch <run_name> <split>
set -euo pipefail
RUN=${1:?run name}
SPLIT=${2:-valid}
source /scratch/$USER/envs/grainlens/bin/activate
cd "${SLURM_SUBMIT_DIR}"
python scripts/predict.py --weights runs/$RUN/weights/best.pt --images data/yolo/$SPLIT/images --iou 0.7 --out runs/$RUN/preds_${SPLIT}_iou07.json
python scripts/eval_run.py --preds runs/$RUN/preds_${SPLIT}_iou07.json --labels data/yolo/$SPLIT/labels --out reports/${RUN}_${SPLIT}_iou07.md
