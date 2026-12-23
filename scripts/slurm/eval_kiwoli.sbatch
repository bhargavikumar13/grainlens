#!/bin/bash
#SBATCH --account=csci_ga_2271-2026fa
#SBATCH --partition=c12m85-a100-1
#SBATCH --gres=gpu:1
#SBATCH --time=00:30:00
#SBATCH --job-name=grainlens-kev
#SBATCH --output=logs/%x-%j.out
# External Kiwoli test (300 images) for one run. Usage: sbatch scripts/slurm/eval_kiwoli.sbatch <run_name>
set -euo pipefail
RUN=${1:?run}
source /scratch/$USER/envs/grainlens/bin/activate
cd "${SLURM_SUBMIT_DIR}"
python scripts/external_kiwoli.py --weights runs/$RUN/weights/best.pt --images data/ext_kiwoli/test_img \
  --labels data/ext_kiwoli/labels --sample docs/sample300.txt --out reports/${RUN}_kiwoli.md \
  --preds-cache runs/$RUN/preds_kiwoli.json
