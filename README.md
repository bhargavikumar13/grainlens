# GrainLens: one-photo maize quality grading

NYU CSCI-GA 2271 (Fall 2026) course project. A YOLO11 detector finds and classifies every kernel in one photo of a
maize tray, and the app checks each defect's share against the FAQ/FCI limits (and an IS 16518:2018 grade mode).
Shares are by kernel **count**; the standards are by weight, so this is a research demo, not a certified grade.
The app returns REVIEW when the verdict depends on low-confidence detections.

Report draft: `docs/report_draft.md`. Data audit and group-aware split: `docs/data_audit.md`.

## Setup
    python3 -m venv .venv && source .venv/bin/activate
    pip install -e . pytest ultralytics gradio
    pytest                                    # 43 tests

## Reproduce
    python scripts/make_split.py              # group-aware split -> data/splits.csv (from data/manifest.csv)
    python scripts/prepare_yolo.py --originals /path/to/originals --out data/yolo
    python scripts/train.py configs/train/yolo11l_1280_s0.yaml      # or scripts/slurm/train.sbatch on the cluster
    python scripts/predict.py --weights runs/yolo11l_1280_s0/weights/best.pt --images data/yolo/test/images \
        --out runs/yolo11l_1280_s0/preds_test.json
    python scripts/eval_run.py --preds runs/yolo11l_1280_s0/preds_test.json --labels data/yolo/test/labels \
        --out reports/yolo11l_1280_s0_test.md

Cluster job chains: `scripts/slurm/submit_*.sh`. External check on Kiwoli 2026 (doi:10.7910/DVN/IWAUTS):
`docs/external_kiwoli_plan.md`, `scripts/external_kiwoli.py`.

## Run the demo
Needs Python 3.10 or newer; a laptop CPU is enough (no GPU). The trained model (baseline YOLO11l, 1280 px, seed 0)
is attached to the v1.0 release, not stored in the repository.

    git clone https://github.com/bhargavikumar13/grainlens.git
    cd grainlens
    python3 -m venv .venv && source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt                          # includes PyTorch via ultralytics; large download
    mkdir -p weights
    curl -L -o weights/grainlens_yolo11l_1280_s0.pt https://github.com/bhargavikumar13/grainlens/releases/download/v1.0/grainlens_yolo11l_1280_s0.pt
    python app/gradio_app.py --weights weights/grainlens_yolo11l_1280_s0.pt

Without curl, download `grainlens_yolo11l_1280_s0.pt` from the repository's Releases page into `weights/`.
Open the printed http://127.0.0.1:7860 link, upload a photo of a maize tray, and press Grade. A photo takes a few
seconds on a laptop CPU. The app warns when it finds fewer than 100 kernels (close-ups are outside what the model
handles) and returns REVIEW when the verdict depends on low-confidence detections.

## Branches
Everything (code, experiments, reports and the paper) is on `main`; the trained model is on the v1.0 release.

## Notes
- Images and weights are not in the repository (see `.gitignore`); the image collection is the 2022 maize kernel
  collection described in `docs/data_audit.md`.
- ultralytics YOLO is AGPL-3.0. Code and analysis were written with an AI agent (Claude); see the report's disclosures.
- `agent_log/` records the agent's working log.
