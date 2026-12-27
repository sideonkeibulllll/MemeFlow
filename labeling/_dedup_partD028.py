# -*- coding: utf-8 -*-
"""partD028 判重：同尺寸 resize 后 ImageChops.difference，getbbox() 为 None = 真重复；
bbox 非 None 但极小 = 仅缩放差异（同姿势不同分辨率）→ 保留分辨率高/更清晰的那张。"""
import os, sys, json
from PIL import Image, ImageChops

PART = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Emoji", "partD028")
files = sorted(f for f in os.listdir(PART) if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif")))
files = [f for f in files if f != "labels.json"]

def load(fp):
    im = Image.open(fp)
    if getattr(im, "is_animated", False):
        im.seek(0)
    return im.convert("RGB")

# 两两比较：统一 resize 到 128 宽
def norm(fp):
    im = load(fp)
    w, h = im.size
    nw = 128
    nh = max(1, round(h * nw / w))
    return im.resize((nw, nh), Image.LANCZOS)

normed = {f: norm(os.path.join(PART, f)) for f in files}
sizes = {f: Image.open(os.path.join(PART, f)).size for f in files}
bytes_ = {f: os.path.getsize(os.path.join(PART, f)) for f in files}

results = []
n = len(files)
for i in range(n):
    for j in range(i + 1, n):
        a, b = files[i], files[j]
        na, nb = normed[a], normed[b]
        if na.size != nb.size:
            continue
        diff = ImageChops.difference(na, nb)
        bbox = diff.getbbox()
        if bbox is None:
            results.append({"pair": [a, b], "type": "IDENTICAL", "note": "完全相同（缩放后无差异）"})
        else:
            # 统计差异均值
            hist = diff.convert("L").histogram()
            total = sum(hist)
            mean = sum(k * v for k, v in enumerate(hist)) / max(1, total)
            if mean < 1.2:
                results.append({"pair": [a, b], "type": "NEAR", "mean": round(mean, 3),
                                "sizes": [sizes[a], sizes[b]]})

print(json.dumps(results, ensure_ascii=False, indent=2))
