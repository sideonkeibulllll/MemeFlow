"""partD019 dedup: resize all to same size, pairwise ImageChops.difference.
getbbox() is None  -> true duplicate (same pixels after scale)
bbox not None       -> different content or just different resolution of same pose
"""
import os, sys, itertools, json
from PIL import Image

PART = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD019"
SIZE = (128, 128)

files = sorted(f for f in os.listdir(PART)
               if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif")))

def load(f):
    p = os.path.join(PART, f)
    try:
        im = Image.open(p)
        im.seek(0)
        im = im.convert("RGB").resize(SIZE, Image.LANCZOS)
        return im
    except Exception as e:
        print("ERR", f, e)
        return None

imgs = {}
for f in files:
    im = load(f)
    if im is not None:
        imgs[f] = im

names = list(imgs.keys())
print("loaded", len(names), "of", len(files))

exact = []      # getbbox None -> true duplicate
similar = []    # tiny bbox -> near-duplicate, list details

for a, b in itertools.combinations(names, 2):
    diff = ImageChops_diff = None
    from PIL import ImageChops
    d = ImageChops.difference(imgs[a], imgs[b])
    bbox = d.getbbox()
    if bbox is None:
        exact.append((a, b))
    else:
        # measure mean abs diff to catch near-dups
        hist = d.convert("L").histogram()
        total = sum(hist)
        mean = sum(i * c for i, c in enumerate(hist)) / max(total, 1)
        if mean < 6:
            similar.append((a, b, round(mean, 2)))

print("EXACT DUP (getbbox None):")
for a, b in exact:
    print("  ", a, "==", b)
print("NEAR DUP (mean<6):")
for a, b, m in similar:
    print("  ", a, "~", b, "mean", m)
if not exact and not similar:
    print("  none")
