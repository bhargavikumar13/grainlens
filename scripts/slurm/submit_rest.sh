#!/bin/bash
# Submit the remaining experiments; each evaluation job waits for its training job to finish OK.
# Run from the repo root:  bash scripts/slurm/submit_rest.sh
set -euo pipefail
mkdir -p logs reports
for cfg in yolo11l_1280_s1 yolo11l_1280_s2 yolo11l_960_s0 yolo11s_1280_s0; do
  tid=$(sbatch --parsable scripts/slurm/train.sbatch configs/train/$cfg.yaml)
  eid=$(sbatch --parsable --dependency=afterok:$tid scripts/slurm/eval.sbatch $cfg valid)
  echo "$cfg: train job $tid, eval job $eid"
done
