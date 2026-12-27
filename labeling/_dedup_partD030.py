import os, json
from PIL import Image, ImageChops

part = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD030"
files = sorted(f for f in os.listdir(part) if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif")))

def load(p):
    im = Image.open(p)
    if getattr(im, "is_animated", False):
        im.seek(0)
    return im.convert("RGB")

def norm(im):
    # normalize to 200px wide, fixed square-ish canvas for fair comparison
    w = 200
    h = max(1, int(im.height * w / im.width))
    return im.resize((w, h))

def diffratio(a, b):
    ha, hb = norm(a), norm(b)
    w = min(ha.width, hb.width)
    h = min(ha.height, hb.height)
    ha = ha.crop((0, 0, w, h)); hb = hb.crop((0, 0, w, h))
    diff = ImageChops.difference(ha, hb)
    if diff.getbbox() is None:
        return None  # identical after resize-normalization
    gray = diff.convert("L")
    hist = gray.histogram()
    total = sum(hist)
    nonzero = sum(hist[16:])
    return nonzero / total

out = []
ims = {}
sizes = {}
for f in files:
    im = load(os.path.join(part, f))
    ims[f] = im
    sizes[f] = im.size

report = {"identical": [], "near": []}
for i in range(len(files)):
    for j in range(i + 1, len(files)):
        fa, fb = files[i], files[j]
        # quick aspect check
        sa, sb = sizes[fa], sizes[fb]
        ar_a = sa[0] / sa[1]; ar_b = sb[0] / sb[1]
        if abs(ar_a - ar_b) / min(ar_a, ar_b) > 0.12:
            continue
        r = diffratio(ims[fa], ims[fb])
        if r is None:
            report["identical"].append([fa, fb])
        elif r < 0.02:
            report["near"].append([fa, fb, round(r, 4)])

print(json.dumps(report, ensure_ascii=False))
with open(r"C:\Users\tianming\Desktop\test\picture-awa-manual\_dedup_partD030_result.json", "w", encoding="utf-8") as fh:
    json.dump(report, fh, ensure_ascii=False, indent=1)
for f in files:
    print(f, sizes[f])
