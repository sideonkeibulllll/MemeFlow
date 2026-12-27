import os, sys, json
from PIL import Image, ImageChops, ImageSequence

PART = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD013"
files = sorted(f for f in os.listdir(PART) if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif")))

def load_rgb(path):
    im = Image.open(path)
    im.seek(0)
    return im.convert("RGB")

def first_frame(path):
    im = Image.open(path)
    try:
        im.seek(0)
    except Exception:
        pass
    return im.convert("RGB")

info = {}
for f in files:
    p = os.path.join(PART, f)
    try:
        im = Image.open(p)
        n = getattr(im, "n_frames", 1)
        fr = first_frame(p)
        info[f] = {"size": im.size, "frames": n, "first": fr}
    except Exception as e:
        info[f] = {"error": str(e)}

print("=== sizes ===")
for f in files:
    d = info[f]
    if "error" in d:
        print(f, "ERROR", d["error"])
    else:
        print(f, d["size"], "frames:", d["frames"])

# pairwise dedup: resize both to 128x128, diff, getbbox
print("\n=== pairwise near-dup (bbox None = identical after scale) ===")
names = [f for f in files if "error" not in info[f]]
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        a = info[names[i]]["first"].resize((128, 128))
        b = info[names[j]]["first"].resize((128, 128))
        diff = ImageChops.difference(a, b)
        bbox = diff.getbbox()
        if bbox is None:
            print("IDENTICAL:", names[i], names[j])
        else:
            # report near-identical: tiny bbox
            area = (bbox[2] - bbox[0]) * (bbox[3] - bbox[1])
            if area < 200:
                print("NEAR-DUP:", names[i], names[j], "bbox", bbox, "area", area)
