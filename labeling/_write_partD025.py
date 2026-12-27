# -*- coding: utf-8 -*-
"""写入 partD025 labels.json（先 .tmp 再 rename），顶层 status 改 done。"""
import json, os

PART = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD025"

KEEP = {
    "01_1d69f18a.gif": ("先干饭，天大的事往后排", "P1", "regress", "幸福", 2, ["干饭", "吃面", "幸福"]),
    "03_8559fa03.gif": ("已经爽到了", "P1", "regress", "满足", 2, ["满足", "眯眼", "得意"]),
    "05_6b7afd51.jpg": ("被生活磨去妙脆角", "P3", "regress", "疲惫", 2, ["疲惫", "摆烂", "生活"]),
    "08_33c1d22d.jpg": ("别管我，让我疯一会", "P4", "regress", "暴躁", 2, ["发疯", "暴躁", "别管我"]),
    "09_23ff8d8a.jpg": ("朕乏了，都退下", "P3", "regress", "疲惫", 2, ["退场", "摆烂", "驾崩"]),
    "10_a2623d2a.jpg": ("汗流浃背了……", "P3", "neutral", "紧张", 2, ["紧张", "冒汗", "慌了"]),
    "11_faa33450.jpg": ("挪一次五块，懂？", "P2", "regress", "搞事", 2, ["搞事", "挡路", "无理取闹"]),
    "12_9826b875.gif": ("融化成一滩了", "P3", "regress", "委屈", 2, ["累瘫", "哭哭", "融化"]),
    "13_31d72faa.gif": ("我先眯一会", "P3", "regress", "困", 2, ["困", "睡", "回血"]),
    "14_b26bb081.jpg": ("一起躺平吧", "P3", "regress", "躺平", 2, ["躺平", "摆烂", "一起"]),
    "15_15853032.jpg": ("我瞳孔地震了", "P2", "neutral", "震惊", 2, ["震惊", "瞳孔地震", "啊"]),
    "16_8a51b560.jpg": ("哈哈哈哈哈", "P2", "regress", "爆笑", 2, ["爆笑", "哈哈哈", "乐"]),
    "18_43405697.jpg": ("已上车，坐稳了", "P2", "neutral", "搞事", 2, ["上车", "搞事", "all in"]),
    "22_80f7fedf.gif": ("就让这大雨全部落下", "P3", "regress", "委屈", 2, ["大哭", "摆烂", "雨"]),
    "23_50027f2f.jpg": ("脑子要炸了", "P3", "regress", "崩溃", 3, ["崩溃", "抱头", "要炸"]),
    "24_ac5acd01.jpg": ("露出没有b数的笑容", "P4", "neutral", "阴阳", 2, ["阴阳", "假笑", "看戏"]),
    "25_3587b006.png": ("满头问号", "P2", "regress", "懵", 2, ["问号", "懵", "疑惑"]),
    "26_a005dbc8.jpg": ("谁的一辈子", "P2", "neutral", "搞事", 2, ["接龙", "谐音", "玩梗"]),
    "30_99a27be1.jpg": ("来，抱一下", "P1", "regress", "温暖", 2, ["抱抱", "温暖", "贴贴"]),
}

DROP = {
    "02_ca0825bd.gif": "不值得发",   # 与01同角色同场景族（进食/饮品+热气），被覆盖
    "04_4ca0ae64.jpg": "显得廉价",   # 游戏截图+性暗示文案
    "06_f2a0d1d4.jpg": "不值得发",   # 双玩偶震惊，功能被15/25覆盖，构图杂
    "07_179fc0a7.jpg": "显得廉价",   # 亲密度↑，索取感
    "17_269fec67.gif": "不值得发",   # generic 温柔笑脸，说不出好在哪
    "19_5b4f1f26.jpg": "不值得发",   # 只是双眼睛特写，没有可说的台词
    "20_5d482e26.gif": "不是我的东西",  # 语音消息UI截图
    "21_362aaf8a.jpg": "不是我的东西",  # 糊且认不出
    "27_b1e43e4a.jpg": "不值得发",   # 与26同一张图（JPEG重压缩），冗余
    "28_944fcb40.jpg": "不值得发",   # 思考doge，全库已有partD021「嗯……让我想想」+partD022「让我想想……」同台词keep，增量不足
    "29_47bf43bb.gif": "不是我的东西",  # 真人直播切片+弹幕
}

items = []
for f in sorted(os.listdir(PART)):
    if not f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
        continue
    if f in KEEP:
        desc, cat, sym, mood, inten, tags = KEEP[f]
        items.append({
            "file": f, "verdict": "keep", "desc": desc, "category": cat,
            "symbol": sym, "mood": mood, "intensity": inten, "tags": tags,
        })
    else:
        items.append({"file": f, "verdict": "drop", "why": DROP[f]})

assert len(items) == 30, len(items)
descs = [x["desc"] for x in items if x["verdict"] == "keep"]
assert len(descs) == len(set(descs)), "desc 重复"
for x in items:
    if x["verdict"] == "keep":
        assert len(x["desc"]) <= 20, x

# 跨分区撞车自检：不与全库任何 done 分区的 keep 台词相同或互相包含
import glob
for lp in sorted(glob.glob(os.path.join(os.path.dirname(PART), "part*", "labels.json"))):
    if os.path.basename(os.path.dirname(lp)) == "partD025":
        continue
    try:
        d = json.load(open(lp, encoding="utf-8"))
    except Exception:
        continue
    if d.get("status") != "done":
        continue
    for x in d.get("items", []):
        ld = x.get("desc") or ""
        if x.get("verdict") != "keep" or not ld:
            continue
        for m in descs:
            assert m != ld and m not in ld and ld not in m, "跨分区撞车: %s <-> %s (%s)" % (m, ld, lp)

out = {
    "part": "partD025",
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": "2026-10-19T21:04:49+08:00",
    "items": items,
}
tmp = os.path.join(PART, "labels.json.tmp")
with open(tmp, "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
os.replace(tmp, os.path.join(PART, "labels.json"))
print("keep %d / drop %d / total %d" % (
    sum(1 for x in items if x["verdict"] == "keep"),
    sum(1 for x in items if x["verdict"] == "drop"), len(items)))
