#!/bin/bash
# Six short eval-only jobs: baseline seeds 0-2 on valid and test at NMS IoU 0.7.
cd /scratch/$USER/grainlens
for s in 0 1 2; do for sp in valid test; do
  sbatch --time=00:20:00 scripts/slurm/eval_iou07.sbatch yolo11l_1280_s$s $sp
done; done
