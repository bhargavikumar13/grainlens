"""Kernel crops for the second-stage classifier (crop each labeled/detected box from the FULL-resolution photo)."""
from __future__ import annotations


def crop_window(box_xywhn, W: int, H: int, pad: float = 0.15, min_side: int = 12):
    """Normalised YOLO box -> integer pixel window (x1, y1, x2, y2), padded by `pad` of the box size and clipped.
    Returns None for degenerate boxes."""
    xc, yc, w, h = box_xywhn
    bw, bh = w * W, h * H
    side = max(bw, bh)
    x1 = int(round(xc * W - bw / 2 - pad * side))
    y1 = int(round(yc * H - bh / 2 - pad * side))
    x2 = int(round(xc * W + bw / 2 + pad * side))
    y2 = int(round(yc * H + bh / 2 + pad * side))
    x1, y1, x2, y2 = max(0, x1), max(0, y1), min(W, x2), min(H, y2)
    if x2 - x1 < min_side or y2 - y1 < min_side:
        return None
    return x1, y1, x2, y2
