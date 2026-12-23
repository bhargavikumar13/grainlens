# First-time setup on HPC Cloud Bursting (NetID <netid>)

NYU's Singularity/Miniconda guide is behind an NYU sign-in, so these steps are NOT copied from it.
Run Step 0 first and compare with that page before using Step 2.

## Step 0: look around (read-only)
    ls /share/apps/overlay-fs-ext3 /share/apps/images
    which python3 module conda 2>&1; python3 --version
    echo $SCRATCH; ls -ld /scratch/<netid>

## Step 1: get the code and data onto scratch
    mkdir -p /scratch/<netid>/grainlens-data
    # upload originals (1.8 GB) via the OOD file browser into /scratch/<netid>/grainlens-data/originals
    # upload the repo tarball into /scratch/<netid> and: tar xzf grainlens-v3.tar.gz

## Step 2a (simplest, try first): plain venv on a GPU node
    srun --account=csci_ga_2271-2026fa --partition=g2-standard-12 --gres=gpu:1 --time=01:00:00 --pty /bin/bash
    python3 -m venv /scratch/<netid>/envs/grainlens && source /scratch/<netid>/envs/grainlens/bin/activate
    pip install ultralytics pyyaml pytest pycocotools
    python -c "import torch;print(torch.cuda.is_available())"

## Step 2b (if 2a fails, e.g. no python3/pip or no CUDA): Singularity + overlay
Follow the NYU guide with the overlay template and image names printed by Step 0, then set
ENV_ACTIVATE or wrap the python call in `singularity exec --nv --overlay ... <image> ...`.

## Step 3: build the YOLO dataset and smoke-test
    cd /scratch/<netid>/grainlens
    python scripts/prepare_yolo.py --originals /scratch/<netid>/grainlens-data/originals --out /scratch/<netid>/grainlens-data/yolo
    # then set `data:` in configs/train/*.yaml to that data.yaml and run 1 epoch (epochs: 1) on the L4 partition
