#!/bin/bash
# Option 2 chain: pseudo-label prep -> 3 trainings -> valid eval + Kiwoli eval for each; Kiwoli eval for baseline seeds.
# Test-split evals are NOT here: they run only after the keep decision (docs/kiwoli_finetune_plan.md).
set -euo pipefail
cd /scratch/$USER/grainlens
P=$(sbatch --parsable scripts/slurm/prep_kiwoli.sbatch); echo "prep $P"
for s in 0 1 2; do
  T=$(sbatch --parsable --dependency=afterok:$P --time=03:00:00 scripts/slurm/train.sbatch configs/train/yolo11l_1280_kiw_s$s.yaml)
  V=$(sbatch --parsable --dependency=afterok:$T --time=00:20:00 scripts/slurm/eval.sbatch yolo11l_1280_kiw_s$s valid)
  K=$(sbatch --parsable --dependency=afterok:$T scripts/slurm/eval_kiwoli.sbatch yolo11l_1280_kiw_s$s)
  B=$(sbatch --parsable scripts/slurm/eval_kiwoli.sbatch yolo11l_1280_s$s)
  echo "seed $s: train $T, valid-eval $V, kiwoli-eval $K, baseline-kiwoli $B"
done
