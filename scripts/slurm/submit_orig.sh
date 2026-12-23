#!/bin/bash
# Leak check (docs/leak_check_plan.md): build the original-split dataset, train 3 seeds, score each on the original test.
set -euo pipefail
cd /scratch/$USER/grainlens
python scripts/make_original_split.py
python scripts/prepare_yolo.py --originals /scratch/$USER/grainlens-data/originals --splits data/splits_original.csv --out data/yolo_orig
for s in 0 1 2; do
  T=$(sbatch --parsable --time=02:00:00 scripts/slurm/train.sbatch configs/train/yolo11l_1280_orig_s$s.yaml)
  E=$(sbatch --parsable --dependency=afterok:$T scripts/slurm/eval_orig.sbatch yolo11l_1280_orig_s$s test)
  echo "seed $s: train $T, eval $E"
done
