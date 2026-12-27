# -*- coding: utf-8 -*-
"""分区内判重：同姿势不同分辨率也算重复。
做法：两张都 resize 到同尺寸后 ImageChops.difference，getbbox() 为 None 才是真重复；
bbox 非 None 说明只是缩放差异 → 同样按可替代处理（保留分辨率高/更清晰的那张）。
"""
import os, sys, json
from PIL import Image, ImageChops

def main(part_dir):
    files = sorted(f for f in os.listdir(part_dir)
                   if f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp')))
    # 读第一帧（gif 用 seek(0)）
    def load(fp):
        im = Image.open(fp)
        try:
            im.seek(0)
        except Exception:
            pass
        return im.convert('RGB')

    # 用同尺寸缩略图做粗筛（md5 of resized thumb）
    thumbs = {}
    for f in files:
        fp = os.path.join(part_dir, f)
        try:
            im = load(fp)
            im.thumbnail((64, 64))
            thumbs[f] = (im.copy(), os.path.getsize(fp))
        except Exception as e:
            print("READ_FAIL %s %s" % (f, e))
    names = sorted(thumbs.keys())
    groups = []
    used = set()
    for i, a in enumerate(names):
        if a in used:
            continue
        grp = [a]
        for b in names[i+1:]:
            if b in used:
                continue
            ia, ib = thumbs[a][0], thumbs[b][0]
            w = max(ia.width, ib.width); h = max(ia.height, ib.height)
            ra = ia.resize((w, h)); rb = ib.resize((w, h))
            if ImageChops.difference(ra, rb).getbbox() is None:
                grp.append(b)
                used.add(b)
        used.add(a)
        groups.append(grp)

    out = []
    for g in groups:
        if len(g) > 1:
            # 保留分辨率最高的一张（用原图尺寸判）
            sizes = []
            for f in g:
                fp = os.path.join(part_dir, f)
                im = Image.open(fp)
                sizes.append((im.width * im.height, os.path.getsize(fp), f))
            sizes.sort(reverse=True)
            out.append({"group": g, "keep": sizes[0][2], "sizes": [(s[2], s[0]) for s in sizes]})
    print(json.dumps({"part": os.path.basename(part_dir.rstrip('/\\')),
                      "total": len(files), "dup_groups": out}, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    main(sys.argv[1])
