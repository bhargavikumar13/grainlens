#!/bin/bash
#SBATCH --account=csci_ga_2271-2026fa
#SBATCH --partition=c12m85-a100-1
#SBATCH --gres=gpu:1
#SBATCH --time=00:20:00
#SBATCH --job-name=grainlens-eval-orig
#SBATCH --output=logs/%x-%j.out
# Leak check: score a run on the ORIGINAL split. Usage: sbatch scripts/slurm/eval_orig.sbatch <run_name> <split>
set -euo pipefail
RUN=${1:?run name}
SPLIT=${2:-test}
source /scratch/$USER/envs/grainlens/bin/activate
cd "${SLURM_SUBMIT_DIR}"
python scripts/predict.py --weights runs/$RUN/weights/best.pt --images data/yolo_orig/$SPLIT/images --out runs/$RUN/preds_orig_$SPLIT.json
python scripts/eval_run.py --preds runs/$RUN/preds_orig_$SPLIT.json --labels data/yolo_orig/$SPLIT/labels --out reports/${RUN}_${SPLIT}.md
