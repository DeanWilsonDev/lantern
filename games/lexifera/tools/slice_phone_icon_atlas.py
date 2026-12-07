import sys, os
import numpy as np
from PIL import Image
source, out = sys.argv[1], sys.argv[2]
names = [
    ["app-messages", "app-social", "app-review"],
    ["back", "send", "like", "comment", "repost", "share"],
    ["feed", "photo", "right", "wrong", "signal", "battery"],
    ["app-camera", "app-calendar", "app-map", "app-bank", "app-train", "app-notes"],
]
image = np.array(Image.open(source).convert("RGBA"))
alpha = image[..., 3].astype(np.float32)
alpha[alpha < 24] = 0
mask = alpha > 0
def runs(profile, minimum_gap):
    spans, start, gap = [], None, 0
    for index, filled in enumerate(profile):
        if filled:
            if start is None: start = index
            gap, end = 0, index
        elif start is not None:
            gap += 1
            if gap > minimum_gap:
                spans.append((start, end)); start = None
    if start is not None: spans.append((start, end))
    return spans
row_spans = runs(mask.sum(axis=1) > 2, 20)
assert len(row_spans) == 4, row_spans
for row_index, (top, bottom) in enumerate(row_spans):
    band = mask[top:bottom + 1]
    column_spans = runs(band.sum(axis=0) > 0, 18)
    assert len(column_spans) == len(names[row_index]), (row_index, column_spans)
    for (left, right), name in zip(column_spans, names[row_index]):
        cell_alpha = alpha[top:bottom + 1, left:right + 1]
        ys, xs = np.nonzero(cell_alpha)
        cell_alpha = cell_alpha[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        height, width = cell_alpha.shape
        side = int(max(height, width) / 0.86)
        canvas = np.zeros((side, side), np.float32)
        y0, x0 = (side - height) // 2, (side - width) // 2
        canvas[y0:y0 + height, x0:x0 + width] = cell_alpha
        icon = np.zeros((side, side, 4), np.uint8)
        icon[..., :3] = 255
        icon[..., 3] = canvas.clip(0, 255).astype(np.uint8)
        Image.fromarray(icon).resize((128, 128), Image.LANCZOS).save(os.path.join(out, name + ".png"))
        print(name, width, height)
