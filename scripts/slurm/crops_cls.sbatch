#!/bin/bash
#SBATCH --account=csci_ga_2271-2026fa
#SBATCH --partition=c12m85-a100-1
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=12
#SBATCH --time=01:30:00
#SBATCH --requeue
#SBATCH --job-name=grainlens-cls
#SBATCH --output=logs/%x-%j.out
# Usage: sbatch scripts/slurm/crops_cls.sbatch configs/cls/yolo11s_cls_224_s0.yaml
# Cuts the kernel crops (if missing) then trains the crop classifier.
set -euo pipefail
source "${ENV_ACTIVATE:-/scratch/$USER/envs/grainlens/bin/activate}"
cd "${SLURM_SUBMIT_DIR:-.}"
[ -d data/crops/train ] || python scripts/extract_crops.py --yolo data/yolo --out data/crops
python scripts/train_cls.py "$1"
