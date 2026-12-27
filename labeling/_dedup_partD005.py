import os, sys, json
from PIL import Image, ImageChops

part = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD005"
files = sorted(f for f in os.listdir(part) if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif")))

def load(p):
    im = Image.open(p)
    if getattr(im, "is_animated", False):
        im.seek(0)
    return im.convert("RGB")

# candidate pairs to check (1-indexed)
pairs = [(10, 11), (10, 12), (11, 12), (13, 14), (1, 8), (4, 13), (4, 22), (22, 24)]

for a, b in pairs:
    fa = files[a-1]; fb = files[b-1]
    ia, ib = load(os.path.join(part, fa)), load(os.path.join(part, fb))
    print(f"{fa} {ia.size}  |  {fb} {ib.size}")
    # resize to same size (smaller of the two), compare
    w = min(ia.width, ib.width, 300)
    ha = ia.resize((w, max(1, int(ia.height * w / ia.width))))
    hb = ib.resize((w, max(1, int(ib.height * w / ib.height))))
    if ha.size != hb.size:
        h = min(ha.height, hb.height)
        ha = ha.crop((0, 0, w, h)); hb = hb.crop((0, 0, w, h))
    diff = ImageChops.difference(ha, hb)
    bbox = diff.getbbox()
    if bbox is None:
        print("  => IDENTICAL (resize-normalized)")
    else:
        # rough diff magnitude
        gray = diff.convert("L")
        hist = gray.histogram()
        total = sum(hist)
        nonzero = sum(hist[16:])
        print(f"  => different (bbox={bbox}, diff pixels>15: {nonzero}/{total} = {nonzero/total:.1%})")
