import os, sys
from PIL import Image, ImageChops

part = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD016"
files = sorted(f for f in os.listdir(part) if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif")))
print(f"{len(files)} files")

def load(p):
    im = Image.open(p)
    if getattr(im, "is_animated", False):
        im.seek(0)
    return im.convert("RGB")

sizes = {}
thumbs = {}
for f in files:
    im = load(os.path.join(part, f))
    sizes[f] = im.size
    t = im.resize((64, 64))
    thumbs[f] = t

# quick pass: 64x64 RMS to shortlist candidate pairs
cands = []
for i in range(len(files)):
    for j in range(i + 1, len(files)):
        a, b = files[i], files[j]
        diff = ImageChops.difference(thumbs[a], thumbs[b])
        gray = diff.convert("L")
        hist = gray.histogram()
        total = sum(hist)
        # weighted mean abs diff
        s = sum(k * v for k, v in enumerate(hist)) / total
        if s < 12:  # candidate near-duplicate
            cands.append((a, b, s))
print(f"shortlist {len(cands)} pairs")
for a, b, s in cands:
    ia, ib = load(os.path.join(part, a)), load(os.path.join(part, b))
    w = min(ia.width, ib.width, 300)
    ha = ia.resize((w, max(1, int(ia.height * w / ia.width))))
    hb = ib.resize((w, max(1, int(ib.height * w / ib.width))))
    if ha.size != hb.size:
        h = min(ha.height, hb.height)
        ha = ha.crop((0, 0, w, h)); hb = hb.crop((0, 0, w, h))
    diff = ImageChops.difference(ha, hb)
    bbox = diff.getbbox()
    gray = diff.convert("L")
    hist = gray.histogram()
    total = sum(hist)
    nonzero = sum(hist[16:])
    if bbox is None:
        print(f"{a} {sizes[a]}  <->  {b} {sizes[b]}  => IDENTICAL (64px rms={s:.1f})")
    else:
        print(f"{a} {sizes[a]}  <->  {b} {sizes[b]}  => diff (64px rms={s:.1f}, >15: {nonzero/total:.1%})")
