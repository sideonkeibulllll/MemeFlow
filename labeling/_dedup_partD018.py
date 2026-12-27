# -*- coding: utf-8 -*-
"""partD018 开工前判重：
1) 分区内：resize 到同尺寸后 ImageChops.difference
   - getbbox() 为 None        -> 完全重复（真重复）
   - 平均差异极小(<2.5)        -> 同姿势不同分辨率（按可替代处理）
2) 与全库 aHash 比对，发现跨分区近似重复
"""
import os, sys
import numpy as np
from PIL import Image, ImageChops

PART = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD018"
LIB = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji"

def load(fp):
    im = Image.open(fp)
    if getattr(im, "is_animated", False):
        im.seek(0)
    return im.convert("RGB")

def ahash(im, size=8):
    g = im.convert("L").resize((size, size))
    a = np.asarray(g, dtype=np.float32)
    return (a > a.mean()).flatten()

def ahash_lib_path(path, size=8):
    try:
        return ahash(load(path), size)
    except Exception:
        return None

# ---- 分区内 ----
files = sorted(f for f in os.listdir(PART)
               if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif")))
imgs, sizes = {}, {}
for f in files:
    try:
        im = load(os.path.join(PART, f))
        imgs[f] = im
        sizes[f] = im.size
    except Exception as e:
        print("ERR_LOAD", f, e)

names = list(imgs.keys())
SIZE = (64, 64)
small = {f: imgs[f].resize(SIZE) for f in names}

print("=== 分区内判重 ===")
print("files:", len(names))
identical, near = [], []
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        a, b = names[i], names[j]
        diff = ImageChops.difference(small[a], small[b])
        bbox = diff.getbbox()
        if bbox is None:
            identical.append((a, b))
            print("IDENTICAL %s <-> %s  sizes %s/%s" % (a, b, sizes[a], sizes[b]))
        else:
            arr = np.asarray(diff, dtype=np.float32)
            m = arr.mean()
            if m < 2.5:
                near.append((a, b, m))
                print("NEAR(%.2f) %s <-> %s  sizes %s/%s" % (m, a, b, sizes[a], sizes[b]))

# ---- 全库 aHash 比对（跨分区近似重复） ----
print("=== 全库 aHash 比对 ===")
lib_hashes = {}
for root, dirs, fs in os.walk(LIB):
    if os.path.basename(root) == PART or "_inbox" in root:
        continue
    for f in fs:
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif")):
            p = os.path.join(root, f)
            rel = os.path.relpath(p, LIB)
            h = ahash_lib_path(p)
            if h is not None:
                lib_hashes[rel] = h
print("lib hashed:", len(lib_hashes))

for f in names:
    h1 = ahash(imgs[f])
    hits = []
    for rel, h2 in lib_hashes.items():
        d = np.count_nonzero(h1 != h2)
        if d <= 4:
            hits.append((d, rel))
    hits.sort()
    for d, rel in hits[:5]:
        print("XMATCH %s ~ %s (ahash dist %d)" % (f, rel, d))

print("=== 分区图片尺寸 ===")
for f in names:
    print("%s %s" % (f, sizes[f]))
print("DONE")
