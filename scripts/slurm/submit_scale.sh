#!/bin/bash
# Submit the scale-variant experiments (3 seeds). Each eval (valid and test) waits for its training job.
# Trainings took about 32 minutes and evals about 1 minute in the previous batch, so limits are set tightly (short jobs backfill sooner).
# Run from the repo root:  bash scripts/slurm/submit_scale.sh
set -euo pipefail
mkdir -p logs reports
for sd in 0 1 2; do
  cfg=yolo11l_1280_scale1_s$sd
  tid=$(sbatch --parsable --time=01:30:00 scripts/slurm/train.sbatch configs/train/$cfg.yaml)
  v=$(sbatch --parsable --time=00:10:00 --dependency=afterok:$tid scripts/slurm/eval.sbatch $cfg valid)
  t=$(sbatch --parsable --time=00:10:00 --dependency=afterok:$tid scripts/slurm/eval.sbatch $cfg test)
  echo "$cfg: train $tid, eval valid $v, eval test $t"
done
