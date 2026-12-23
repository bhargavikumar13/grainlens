"""Gradio demo: upload a maize photo, see detections, per-refraction shares against the FAQ limits, and a verdict.

Usage: python app/gradio_app.py --weights runs/yolo11l_1280_s0/weights/best.pt [--share]
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from grainlens.infer.pipeline import COLORS, detect, draw_overlay  # noqa: E402
from grainlens.infer.review import review_single  # noqa: E402

NOTE = ("**Research demo, not a certified grade.** Shares are computed from kernel **counts**; the FCI limits are "
        "defined by weight, and the weight model is not built yet. Weevilled and discolored kernels are the classes "
        "the detector finds least reliably, so a borderline result on those should be rechecked by eye. "
        "Foreign matter is excluded from the kernel total.")


def build(weights: str, imgsz: int):
    import gradio as gr
    from ultralytics import YOLO

    model = YOLO(weights)

    def run(image, conf):
        if image is None:
            return None, [], "Upload a photo."
        dets = detect(model, image, imgsz=imgsz, conf=0.05)   # keep low-confidence boxes; the slider filters them
        rv = review_single(dets, min_conf=conf, floor_high=0.7)
        rep = rv["low"]
        if rv["status"] == "PASS":
            verdict = "## PASS: all graded refractions within limit"
        elif rv["status"] == "FAIL":
            verdict = "## FAIL: " + ", ".join(rep["failing"])
        else:
            verdict = ("## REVIEW: the verdict depends on low-confidence detections\n\n"
                       f"Fails if every detection is trusted: {', '.join(rv['failing_if_all_trusted']) or 'none'}. "
                       f"Fails if only detections of 0.7 or more are trusted: {', '.join(rv['failing_if_only_confident']) or 'none'}. "
                       f"Disputed: {', '.join(rv['disputed'])}. Check these kernels by eye.")
        verdict += f"\n\n{rep['n_kernels']} kernels counted, {rep['n_foreign']} foreign-matter pieces."
        if rv["is_grade_stable"]:
            g = rep["is16518"]["label"]
        else:
            g = (f"unstable ({rv['is_grade_if_all_trusted'] or 'below IV'} if every detection is trusted, "
                 f"{rv['is_grade_if_only_confident'] or 'below IV'} if only confident ones are)")
        verdict += (f"\n\n**IS 16518:2018 (damaged, immature + shriveled, weevilled only): {g}.** Foreign matter, "
                    "moisture, admixture and toxins are not judged from a photo, and the percentages are count shares, "
                    "so this is the best grade the visible defects allow, not a certificate.")
        if "foreign_matter" in rep["failing"]:
            verdict += ("\n\n**Note:** foreign matter is judged here by piece count; the limit is by weight and husk or cob "
                        "pieces are light, so this refraction is likely overstated.")
        if rep["n_kernels"] < 100:
            verdict += (f"\n\n**Warning:** only {rep['n_kernels']} kernels were detected. The detector was trained on trays "
                        "with a few hundred kernels in a flat layer; a close-up or a very different photo can make it miss "
                        "most kernels, and then this verdict means little.")
        for w in rep["warnings"]:
            verdict += f"\n\n**Warning:** {w}"
        return draw_overlay(image, rep["detections"]), rep["rows"], verdict

    with gr.Blocks(title="GrainLens") as demo:
        gr.Markdown("# GrainLens: one-photo maize grading\n" + NOTE)
        with gr.Row():
            inp = gr.Image(type="pil", label="Maize photo (flat, plain background)")
            out = gr.Image(label="Detections (non-healthy kernels labelled)")
        conf = gr.Slider(0.1, 0.9, value=0.25, step=0.05, label="Confidence threshold for counting")
        btn = gr.Button("Grade", variant="primary")
        verdict = gr.Markdown()
        table = gr.Dataframe(headers=["Refraction", "Kernels", "Share % (count basis)", "Limit %", "Result"],
                             interactive=False)
        gr.Markdown("Legend: " + ", ".join(f"**{k}**" for k in COLORS))
        btn.click(run, [inp, conf], [out, table, verdict])
    return demo


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--weights", required=True)
    ap.add_argument("--imgsz", type=int, default=1280)
    ap.add_argument("--share", action="store_true")
    a = ap.parse_args()
    build(a.weights, a.imgsz).launch(share=a.share)
