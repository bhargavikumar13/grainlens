#!/bin/bash
#SBATCH --account=csci_ga_2271-2026fa
#SBATCH --partition=c12m85-a100-1
#SBATCH --gres=gpu:1
#SBATCH --time=00:30:00
#SBATCH --job-name=grainlens-eval
#SBATCH --output=logs/%x-%j.out
# Usage: sbatch scripts/slurm/eval.sbatch <run_name> <split>
set -euo pipefail
RUN=${1:?run name}
SPLIT=${2:-valid}
source /scratch/$USER/envs/grainlens/bin/activate
cd "${SLURM_SUBMIT_DIR}"
python scripts/predict.py --weights runs/$RUN/weights/best.pt --images data/yolo/$SPLIT/images --out runs/$RUN/preds_$SPLIT.json
python scripts/eval_run.py --preds runs/$RUN/preds_$SPLIT.json --labels data/yolo/$SPLIT/labels --out reports/${RUN}_$SPLIT.md
