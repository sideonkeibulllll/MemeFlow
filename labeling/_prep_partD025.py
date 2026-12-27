# -*- coding: utf-8 -*-
import os
from PIL import Image

PART = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD025"
OUT = r"C:\Users\tianming\Desktop\test\picture-awa-manual\_view_partD025"
os.makedirs(OUT, exist_ok=True)

for f in sorted(os.listdir(PART)):
    if not f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
        continue
    fp = os.path.join(PART, f)
    if f.lower().endswith('.gif'):
        im = Image.open(fp)
        n = getattr(im, "n_frames", 1)
        idxs = sorted(set([0, n // 3, 2 * n // 3, n - 1]))
        for k in idxs:
            im.seek(k)
            fr = im.convert("RGB")
            scale = max(1, int(400 / max(fr.size)))
            fr = fr.resize((fr.size[0] * scale, fr.size[1] * scale), Image.NEAREST)
            fr.save(os.path.join(OUT, f"{f[:-4]}_f{k:03d}.png"))
        print(f, n, "frames ->", idxs)
    else:
        im = Image.open(fp).convert("RGB")
        if max(im.size) < 300:
            scale = max(1, int(600 / max(im.size)))
            im = im.resize((im.size[0] * scale, im.size[1] * scale), Image.LANCZOS)
            im.save(os.path.join(OUT, f"{f[:-4]}_up.png"))
            print(f, "upscaled ->", im.size)
        else:
            im.save(os.path.join(OUT, f))
            print(f, "copied", im.size)
