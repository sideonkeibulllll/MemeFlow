# -*- coding: utf-8 -*-
import os, json, datetime

part = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD020"

def item(file, desc, category, tags, symbol, intensity, mood, personas, negatives, confidence, verdict):
    return {
        "file": file,
        "desc": desc,
        "category": category,
        "tags": tags,
        "symbol": symbol,
        "intensity": intensity,
        "mood": mood,
        "personas": personas,
        "negatives": negatives,
        "confidence": confidence,
        "verdict": verdict,
    }

def drop(file, reason):
    return {
        "file": file,
        "desc": "",
        "category": "",
        "tags": [],
        "symbol": "",
        "intensity": 0,
        "mood": "",
        "personas": {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0},
        "negatives": [reason],
        "confidence": 0,
        "verdict": "drop",
    }

items = [
    item("01_a5137a27.gif",
         "被逗了又不想承认，撇嘴脸红的时候发这个",
         "P1", ["傲娇", "嘴硬", "被逗了"],
         "regress", 2, "嘴硬",
         {"P1": 0.85, "P2": 0.15, "P3": 0.2, "P4": 0.55, "P5": 0.1},
         [], 0.85, "keep"),
    item("02_7b77f7e8.jpg",
         "心里软了一下，想发点温柔的时候发这个",
         "P4", ["温柔", "抱一下", "被治愈"],
         "regress", 2, "温柔",
         {"P1": 0.55, "P2": 0.2, "P3": 0.6, "P4": 0.7, "P5": 0.3},
         [], 0.35, "unsure"),
    item("03_1abf5173.jpg",
         "知道点什么但不说，捂着嘴偷笑的时候发这个",
         "P5", ["偷笑", "看破不说破", "吃瓜"],
         "regress", 2, "窃喜",
         {"P1": 0.35, "P2": 0.4, "P3": 0.15, "P4": 0.2, "P5": 0.7},
         [], 0.35, "unsure"),
    item("04_5a7a09de.jpg",
         "朋友说了逆天言论，开玩笑判个刑的时候发这个",
         "P2", ["判刑", "逆天言论", "整活"],
         "rift", 2, "整活",
         {"P1": 0.2, "P2": 0.5, "P3": 0.1, "P4": 0.2, "P5": 0.45},
         [], 0.38, "unsure"),
    item("05_c39848e6.jpg",
         "整个人呆住，不知道说什么好的时候发这个",
         "P3", ["呆住", "无语", "懵"],
         "regress", 2, "懵",
         {"P1": 0.4, "P2": 0.3, "P3": 0.7, "P4": 0.15, "P5": 0.25},
         [], 0.35, "unsure"),
    item("06_905a6e5e.png",
         "比心，好喜欢或者想表白的时候发这个",
         "P2", ["比心", "好喜欢", "爱心眼"],
         "regress", 2, "喜欢",
         {"P1": 0.6, "P2": 0.85, "P3": 0.1, "P4": 0.2, "P5": 0.5},
         [], 0.8, "keep"),
    drop("07_e084d516.jpg", "可替代"),
    drop("08_3aa94e4d.jpg", "可替代"),
    drop("09_a6e9f474.jpg", "无场景"),
    item("10_e6d018ad.jpg",
         "从门后探头，吃瓜或者暗中观察的时候发这个",
         "P5", ["探头", "吃瓜", "暗中观察"],
         "regress", 2, "观察",
         {"P1": 0.15, "P2": 0.25, "P3": 0.35, "P4": 0.1, "P5": 0.85},
         [], 0.85, "keep"),
    item("11_91ccaa0c.gif",
         "被秀到了或者被扎心，装作受到重创的时候发这个",
         "P3", ["扎心", "受伤", "自嘲"],
         "rift", 2, "受伤",
         {"P1": 0.3, "P2": 0.2, "P3": 0.6, "P4": 0.15, "P5": 0.25},
         [], 0.38, "unsure"),
    item("12_23216020.jpg",
         "挥手打招呼，想主动热一下或者喊人快来的时候发这个",
         "P1", ["打招呼", "主动", "招手"],
         "regress", 2, "热情",
         {"P1": 0.8, "P2": 0.65, "P3": 0.1, "P4": 0.2, "P5": 0.25},
         [], 0.75, "keep"),
    drop("13_9d8d4af4.jpg", "可替代"),
    drop("14_a9f3abc8.jpg", "可替代"),
    drop("15_8b7b790b.jpg", "可替代"),
    item("16_6af848a7.jpg",
         "被逗急了但拉不下脸，气鼓鼓的时候发这个",
         "P1", ["急眼", "气鼓鼓", "傲娇"],
         "regress", 3, "炸毛",
         {"P1": 0.85, "P2": 0.2, "P3": 0.15, "P4": 0.6, "P5": 0.15},
         [], 0.85, "keep"),
    drop("17_03382af7.jpg", "无场景"),
    drop("18_15cdf7d1.jpg", "无场景"),
    drop("19_2ff0c6b9.gif", "无场景"),
    item("20_9be7158c.jpg",
         "心寒到笑出声，冷冷的时候发这个",
         "P3", ["心寒", "冷笑", "无语"],
         "rift", 2, "心寒",
         {"P1": 0.35, "P2": 0.2, "P3": 0.65, "P4": 0.2, "P5": 0.35},
         [], 0.35, "unsure"),
    drop("21_6feb9fd3.jpg", "无场景"),
    item("22_64c43880.jpg",
         "急了但不知道怎么说，张嘴急眼的时候发这个",
         "P1", ["急了", "急眼", "不要啊"],
         "regress", 2, "着急",
         {"P1": 0.75, "P2": 0.2, "P3": 0.25, "P4": 0.5, "P5": 0.15},
         [], 0.7, "keep"),
    drop("23_d381e2df.jpg", "可替代"),
    item("24_a2125a53.jpg",
         "看到离谱组合被涨知识了，截图感慨的时候发这个",
         "P2", ["涨知识", "离谱", "截图"],
         "rift", 2, "惊奇",
         {"P1": 0.2, "P2": 0.6, "P3": 0.1, "P4": 0.15, "P5": 0.35},
         [], 0.38, "unsure"),
    drop("25_25b4d6a4.gif", "可替代"),
    item("26_dd1fe5f1.jpg",
         "递玫瑰，想认真说点什么或者给点小浪漫的时候发",
         "P5", ["玫瑰", "告白", "浪漫"],
         "regress", 3, "浪漫",
         {"P1": 0.55, "P2": 0.3, "P3": 0.1, "P4": 0.25, "P5": 0.9},
         [], 0.85, "keep"),
    drop("27_cb3acba3.jpg", "可替代"),
    drop("28_02edf52c.gif", "可替代"),
    drop("29_70d7de20.jpg", "可替代"),
    drop("30_3b9c9aa9.jpg", "可替代"),
]

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
data = {
    "part": "partD020",
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": now.isoformat(timespec="seconds"),
    "items": items,
}

# sanity: item count must match file count
disk = sorted(f for f in os.listdir(part) if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif")))
assert sorted(i["file"] for i in items) == disk, "file list mismatch!"

# stats
k = sum(1 for i in items if i["verdict"] == "keep")
u = sum(1 for i in items if i["verdict"] == "unsure")
d = sum(1 for i in items if i["verdict"] == "drop")
assert d / len(items) >= 0.30, "drop ratio below 30%"
for i in items:
    if i["verdict"] == "keep":
        assert max(i["personas"].values()) >= 0.75, i["file"]
        assert sum(1 for v in i["personas"].values() if v >= 0.8) <= 2, i["file"]
        assert i["category"] and len(i["desc"]) <= 40, i["file"]
        assert set(i["personas"].keys()) == {"P1", "P2", "P3", "P4", "P5"}, i["file"]
        assert len(i["tags"]) >= 2, i["file"]
    if i["verdict"] == "drop":
        assert i["negatives"], i["file"]
    if i["verdict"] == "unsure":
        assert i["confidence"] < 0.4, i["file"]
        assert 0.5 <= max(i["personas"].values()) <= 0.74, i["file"]

cats = {}
for i in items:
    if i["verdict"] in ("keep", "unsure") and i["category"]:
        cats[i["category"]] = cats.get(i["category"], 0) + 1
print(f"keep {k} ({k/30:.0%}) / unsure {u} ({u/30:.0%}) / drop {d} ({d/30:.0%})")
print("category dist:", cats)

# atomic write
tmp = os.path.join(part, "labels.json.tmp")
with open(tmp, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=2)
# verify parse
with open(tmp, "r", encoding="utf-8") as fh:
    json.load(fh)
os.replace(tmp, os.path.join(part, "labels.json"))
print("written OK ->", data["finished_at"])
