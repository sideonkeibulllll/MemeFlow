import os
from PIL import Image, ImageChops
import numpy as np

PART = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD013"
OUT = r"C:\Users\tianming\Desktop\test\picture-awa-manual\_frames_d013"
os.makedirs(OUT, exist_ok=True)

def stats(a_path, b_path):
    a = Image.open(os.path.join(PART, a_path)).convert("RGB")
    b = Image.open(os.path.join(PART, b_path)).convert("RGB")
    w = min(a.size[0], b.size[0], 512)
    h = min(a.size[1], b.size[1], 512)
    a2 = np.asarray(a.resize((w, h)), dtype=np.int16)
    b2 = np.asarray(b.resize((w, h)), dtype=np.int16)
    d = np.abs(a2 - b2)
    return d.mean(), d.max(), (d.mean(axis=2) > 12).mean()

for pair in [("03_0b39c661.jpg", "04_8a315834.jpg"), ("16_29ab12c7.jpg", "17_a62be36a.jpg"),
             ("06_890d625c.jpg", "26_5de72ff1.jpg")]:
    m, mx, frac = stats(*pair)
    print(pair, "mean=%.3f max=%d frac>12=%.4f" % (m, mx, frac))

# extract GIF frames
gifs = ["01_0d10c77b.gif", "05_ec8e27fa.gif", "14_e7dd5f1b.gif", "20_5589fb0c.gif",
        "22_a9c4e894.gif", "23_d0cdfbc3.gif"]
for g in gifs:
    im = Image.open(os.path.join(PART, g))
    n = getattr(im, "n_frames", 1)
    idxs = sorted(set([0, n // 3, 2 * n // 3, n - 1]))
    for k in idxs:
        im.seek(k)
        fr = im.convert("RGB")
        fr = fr.resize((fr.size[0] * 3, fr.size[1] * 3), Image.NEAREST)
        fr.save(os.path.join(OUT, f"{g[:-4]}_f{k:03d}.png"))
    print(g, n, "frames -> saved", idxs)

# upscale tiny jpgs
for f in ["15_fc6fad64.jpg", "26_5de72ff1.jpg", "29_13bf8750.jpg", "25_0784c4a2.jpg"]:
    im = Image.open(os.path.join(PART, f)).convert("RGB")
    im = im.resize((im.size[0] * 5, im.size[1] * 5), Image.LANCZOS)
    im.save(os.path.join(OUT, f"{f[:-4]}_up.png"))
    print(f, "upscaled saved")
