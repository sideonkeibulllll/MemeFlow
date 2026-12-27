import os, sys, json, itertools
from PIL import Image, ImageChops

part = sys.argv[1] if len(sys.argv) > 1 else "partD022"
base = os.path.dirname(os.path.abspath(__file__))
d = os.path.join(base, "Emoji", part)
files = sorted(f for f in os.listdir(d) if not f.startswith("_") and not f.endswith(".json") and not f.endswith(".csv") and not f.endswith(".md"))

def norm(p):
    im = Image.open(p).convert("RGB")
    return im.resize((128, 128), Image.LANCZOS)

def diff(im1, im2):
    return ImageChops.difference(im1, im2).getbbox()

pairs = []
for a, b in itertools.combinations(files, 2):
    try:
        i1, i2 = norm(os.path.join(d, a)), norm(os.path.join(d, b))
        bb = diff(i1, i2)
        if bb is None:
            pairs.append((a, b, "EXACT(resize-equal)"))
        else:
            # measure mean diff to catch near-identical
            import math
            h = ImageChops.difference(i1, i2).convert("L")
            px = list(h.getdata())
            mean = sum(px) / len(px)
            if mean < 3.0:
                pairs.append((a, b, f"near(mean={mean:.2f})"))
    except Exception as e:
        pairs.append((a, b, f"ERR {e}"))

print(json.dumps({"part": part, "count": len(files), "dup_pairs": pairs}, ensure_ascii=False, indent=2))
