"""Second stage: keep the detector's kernel boxes, re-label each kernel with a classifier run on a full-resolution crop."""
from __future__ import annotations

import numpy as np

from ..data.crops import crop_window


def reclassify(image, dets: list[dict], classify, pad: float = 0.15, batch: int = 64) -> list[dict]:
    """image: PIL image; dets: merged detections (cls, conf, box); classify: list[np.ndarray] -> list[(cls, prob)].
    Returns new detections with the classifier's class; conf stays the detector's (kernel exists), cls_conf is the classifier's."""
    W, H = image.size
    wins = [crop_window(d["box"], W, H, pad) for d in dets]
    out = [dict(d, det_cls=d["cls"], cls_conf=None) for d in dets]
    idx = [i for i, w in enumerate(wins) if w is not None]
    for s in range(0, len(idx), batch):
        chunk = idx[s:s + batch]
        crops = [np.asarray(image.crop(wins[i])) for i in chunk]
        for i, (c, p) in zip(chunk, classify(crops)):
            out[i]["cls"], out[i]["cls_conf"] = c, float(p)
    return out
