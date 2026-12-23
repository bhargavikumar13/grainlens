#!/bin/bash
#SBATCH --account=csci_ga_2271-2026fa
#SBATCH --partition=c12m85-a100-1
#SBATCH --gres=gpu:1
#SBATCH --time=00:30:00
#SBATCH --job-name=grainlens-kprep
#SBATCH --output=logs/%x-%j.out
set -euo pipefail
source /scratch/$USER/envs/grainlens/bin/activate
cd "${SLURM_SUBMIT_DIR}"
python scripts/prepare_kiwoli_train.py --weights runs/yolo11l_1280_s0/weights/best.pt \
  --images data/ext_kiwoli/train_img --labels data/ext_kiwoli/labels --list docs/train1000.txt
