#!/bin/bash
# Submit the augmentation-variant experiments (3 seeds); each evaluation (valid and test) waits for its training job.
# Run from the repo root:  bash scripts/slurm/submit_aug.sh
set -euo pipefail
mkdir -p logs reports
for sd in 0 1 2; do
  cfg=yolo11l_1280_aug1_s$sd
  tid=$(sbatch --parsable scripts/slurm/train.sbatch configs/train/$cfg.yaml)
  v=$(sbatch --parsable --dependency=afterok:$tid scripts/slurm/eval.sbatch $cfg valid)
  t=$(sbatch --parsable --dependency=afterok:$tid scripts/slurm/eval.sbatch $cfg test)
  echo "$cfg: train $tid, eval valid $v, eval test $t"
done
