#!/bin/bash
#SBATCH --account=csci_ga_2271-2026fa
#SBATCH --partition=c12m85-a100-1
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=12
#SBATCH --time=00:40:00
#SBATCH --job-name=grainlens-2stage
#SBATCH --output=logs/%x-%j.out
# Usage: sbatch scripts/slurm/eval_two_stage.sbatch <detector run> <classifier run> <valid|test>
# e.g.   sbatch scripts/slurm/eval_two_stage.sbatch yolo11l_1280_s0 cls_yolo11s_224_s0 test
set -euo pipefail
source "${ENV_ACTIVATE:-/scratch/$USER/envs/grainlens/bin/activate}"
cd "${SLURM_SUBMIT_DIR:-.}"
det=$1; cls=$2; split=$3; name=two_stage_${det}__${cls}
python scripts/eval_two_stage.py --preds runs/$det/preds_$split.json --images data/yolo/$split/images \
  --cls runs/$cls/weights/best.pt --out runs/$name/preds_$split.json
python scripts/eval_run.py --preds runs/$name/preds_$split.json --labels data/yolo/$split/labels --out reports/${name}_$split.md
python scripts/confusion.py --root . --runs $name --split $split > reports/${name}_${split}_confusion.txt
