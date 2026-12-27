# -*- coding: utf-8 -*-
"""partC067 dedup: resize both to same size, ImageChops.difference.
getbbox() is None => identical after scaling (true duplicate).
Small mean diff => same pose different resolution => drop the smaller one.
"""
import os, sys, json
from PIL import Image, ImageChops

PART = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partC067"
SIZE = (128, 128)

def load(fp):
    im = Image.open(fp)
    if getattr(im, "is_animated", False):
        im.seek(0)
    im = im.convert("RGB")
    return im

files = sorted(f for f in os.listdir(PART)
               if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif")))

info = {}
for f in files:
    fp = os.path.join(PART, f)
    try:
        im = load(fp)
        w, h = im.size
        small = im.resize(SIZE, Image.LANCZOS)
        info[f] = {"w": w, "h": h, "px": w * h, "small": small, "kb": os.path.getsize(fp) // 1024}
    except Exception as e:
        print("READ-FAIL", f, e)

names = [f for f in files if f in info]
print("loaded", len(names), "of", len(files))

# print basic info table
for f in names:
    d = info[f]
    print(f"{f}  {d['w']}x{d['h']}  {d['px']}px  {d['kb']}KB")

print("\n--- pairwise similar pairs (mean diff on 128x128) ---")
n = len(names)
for i in range(n):
    for j in range(i + 1, n):
        a, b = info[names[i]]["small"], info[names[j]]["small"]
        diff = ImageChops.difference(a, b)
        bbox = diff.getbbox()
        if bbox is None:
            print(f"IDENTICAL  {names[i]}  ==  {names[j]}")
            continue
        # mean diff
        hist = diff.convert("L").histogram()
        total = sum(k * v for k, v in enumerate(hist))
        mean = total / (SIZE[0] * SIZE[1])
        if mean < 12:
            # bounding box of changed pixels
            px = sum(hist)
            print(f"NEAR-DUP   {names[i]}  {names[j]}  mean={mean:.2f}  changed_px={px}")

print("\n--- done ---")
