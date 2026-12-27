import os, sys, itertools, json
from PIL import Image, ImageChops

part = sys.argv[1] if len(sys.argv) > 1 else "partD015"
base = os.path.join(r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji", part)
files = sorted(f for f in os.listdir(base) if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif")))
print(f"{part}: {len(files)} files")

# preload normalized versions
norms = {}
for f in files:
    p = os.path.join(base, f)
    try:
        im = Image.open(p)
        im.seek(0) if getattr(im, "is_animated", False) else None
        im = im.convert("RGB").resize((64, 64), Image.LANCZOS)
        norms[f] = im
    except Exception as e:
        print(f"ERR {f}: {e}")

pairs = []
for a, b in itertools.combinations(files, 2):
    if a not in norms or b not in norms:
        continue
    diff = ImageChops.difference(norms[a], norms[b])
    bbox = diff.getbbox()
    if bbox is None:
        pairs.append((a, b, "EXACT-after-resize"))
    else:
        # compute mean diff for near-dup reporting
        import statistics
        stat = ImageChops.difference(norms[a], norms[b])
        h = stat.convert("L").histogram()
        total = sum(i * c for i, c in enumerate(h))
        mean = total / (64 * 64)
        if mean < 12:
            pairs.append((a, b, f"NEAR mean={mean:.1f}"))

print(f"dup-ish pairs: {len(pairs)}")
for a, b, tag in pairs:
    print(f"  {tag}: {a} <-> {b}")
