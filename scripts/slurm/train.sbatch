#!/bin/bash
#SBATCH --account=csci_ga_2271-2026fa
#SBATCH --partition=c12m85-a100-1      # 1x A100 40GB. Use g2-standard-12 (1x L4) for smoke tests.
#SBATCH --gres=gpu:1
#SBATCH --time=08:00:00
#SBATCH --requeue                       # required by course: pair with train.py auto-resume
#SBATCH --job-name=grainlens
#SBATCH --output=logs/%x-%j.out
# Usage: sbatch scripts/slurm/train.sbatch configs/train/yolo11l_1280_s0.yaml
#
# Paths: The repo and data live under /scratch/$USER (checkpoints too).
# ENV_ACTIVATE: fill in after scripts/slurm/setup_env.md steps (Singularity+overlay or a plain venv).
set -euo pipefail
mkdir -p logs
CONFIG=${1:?config path required}
ENV_ACTIVATE=${ENV_ACTIVATE:-/scratch/$USER/envs/grainlens/bin/activate}   # TODO confirm after env setup
source "$ENV_ACTIVATE"
cd "${SLURM_SUBMIT_DIR}"
python scripts/train.py "$CONFIG"
