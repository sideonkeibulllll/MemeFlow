# -*- coding: utf-8 -*-
import json, os

part_dir = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD005"
tmp = os.path.join(part_dir, "labels.json.tmp")
final = os.path.join(part_dir, "labels.json")

def keep(f, desc, cat, tags, sym, inten, mood, p, conf):
    return {"file": f, "desc": desc, "category": cat, "tags": tags, "symbol": sym,
            "intensity": inten, "mood": mood,
            "personas": {k: p[i] for i, k in enumerate(["P1", "P2", "P3", "P4", "P5"])},
            "negatives": [], "confidence": conf, "verdict": "keep"}

def unsure(f, desc, cat, tags, sym, inten, mood, p, conf):
    return {"file": f, "desc": desc, "category": cat, "tags": tags, "symbol": sym,
            "intensity": inten, "mood": mood,
            "personas": {k: p[i] for i, k in enumerate(["P1", "P2", "P3", "P4", "P5"])},
            "negatives": [], "confidence": conf, "verdict": "unsure"}

def drop(f, neg, conf):
    return {"file": f, "desc": "", "category": "", "tags": [], "symbol": "", "intensity": 0,
            "mood": "", "personas": {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0},
            "negatives": neg, "confidence": conf, "verdict": "drop"}

items = [
    keep("01_151f7806.jpg", "猫猫凑近睁大眼睛盯人，被逗到或者想撒娇的时候发", "P1",
         ["凑近", "盯人", "撒娇"], "regress", 2, "好奇", [0.75, 0.15, 0.25, 0.1, 0.1], 0.7),
    unsure("02_7405cc88.gif", "龇牙假笑，被整无语了又不想吵起来的时候发", "P2",
           ["假笑", "无语", "糊弄"], "rift", 2, "无语", [0.25, 0.55, 0.3, 0.45, 0.4], 0.35),
    unsure("03_35102b4f.gif", "小黑猫捧碗吃瓜，群里围观热闹不掺和的时候发", "P5",
           ["吃瓜", "围观", "旁观"], "rift", 1, "看戏", [0.2, 0.5, 0.15, 0.3, 0.6], 0.35),
    keep("04_8e9f2aaa.jpg", "猫耳少女死鱼眼，困到没电但还在听的时候发", "P3",
         ["困", "没电", "死鱼眼"], "regress", 2, "低耗", [0.35, 0.15, 0.75, 0.2, 0.2], 0.75),
    drop("05_0824b463.jpg", ["可替代"], 0.7),
    keep("06_a149a6f3.jpg", "头顶系统错误弹窗，脑子当机崩掉的时候发", "P3",
         ["当机", "崩了", "报错"], "rift", 2, "宕机", [0.2, 0.3, 0.75, 0.15, 0.15], 0.8),
    drop("07_2d44a2cc.jpg", ["可替代"], 0.7),
    drop("08_d9fff60b.jpg", ["可替代"], 0.7),
    keep("09_31254b28.jpg", "绿发小女孩 wink 吐舌，干了件小事求表扬的时候发", "P1",
         ["求表扬", "得意", "撒娇"], "regress", 2, "得意", [0.75, 0.6, 0.1, 0.15, 0.3], 0.7),
    drop("10_6f901acf.jpg", ["可替代"], 0.7),
    drop("11_3aa31f60.jpg", ["可替代"], 0.7),
    drop("12_46c6859d.gif", ["可替代"], 0.7),
    unsure("13_e509fed5.jpg", "白发小女孩闭眼满足笑，被夸到心里美的时候发", "P1",
           ["满足", "被夸", "微笑"], "regress", 2, "满足", [0.6, 0.45, 0.2, 0.15, 0.25], 0.35),
    drop("14_dfb05149.jpg", ["可替代"], 0.7),
    unsure("15_fe21f075.jpg", "古装小皇帝张臂登场，进群耍宝宣布自己来了的时候发", "P2",
           ["登场", "耍宝", "宣布"], "regress", 2, "得意", [0.4, 0.6, 0.1, 0.15, 0.2], 0.35),
    drop("16_f0d563b3.jpg", ["可替代"], 0.7),
    keep("17_30e57492.jpg", "红脸萌妹怼屁话，被说中了傲娇发作的时候发", "P1",
         ["傲娇", "红温", "怼人"], "softdef", 3, "炸毛", [0.9, 0.3, 0.1, 0.85, 0.2], 0.8),
    drop("18_3dd45cd4.gif", ["无场景", "可替代"], 0.6),
    drop("19_3822c591.jpg", ["可替代"], 0.7),
    keep("20_b30b8fde.jpg", "从墙后只露一只眼，暗中观察或者窥屏的时候发", "P5",
         ["窥视", "暗中观察", "旁观"], "rift", 2, "冷淡", [0.2, 0.15, 0.25, 0.2, 0.75], 0.65),
    drop("21_0f9fb9ae.gif", ["可替代"], 0.7),
    unsure("22_cd02cb81.gif", "被大手顺毛摸头，求安抚或者被哄的时候发", "P1",
           ["摸头", "求哄", "顺毛"], "regress", 2, "开心", [0.7, 0.2, 0.35, 0.2, 0.25], 0.35),
    drop("23_84514995.jpg", ["无场景", "可替代"], 0.6),
    unsure("24_7e988e1c.gif", "大猫驮着小猫闭眼冒爱心，想撒温柔狗粮的时候发", "P1",
           ["依偎", "满足", "撒糖"], "regress", 2, "满足", [0.55, 0.2, 0.55, 0.2, 0.3], 0.35),
    unsure("25_02e70637.jpg", "头发变成爱心，被戳中心动或者犯花痴的时候发", "P1",
           ["心动", "犯花痴", "喜欢"], "regress", 2, "心动", [0.7, 0.3, 0.1, 0.15, 0.6], 0.35),
    drop("26_2ff44b94.jpg", ["可替代"], 0.7),
    unsure("27_ce979e02.jpg", "举手呐喊咪的天，激动到不敢相信的时候发", "P2",
           ["激动", "惊叹", "失态"], "regress", 2, "兴奋", [0.35, 0.7, 0.15, 0.15, 0.25], 0.35),
    drop("28_c4419e2f.gif", ["无场景", "可替代"], 0.6),
    drop("29_8ca80d16.gif", ["可替代"], 0.7),
    keep("30_9ccf491d.jpg", "线条小动物累到抖成虚影，电量彻底归零的时候发", "P3",
         ["虚脱", "累瘫", "没电"], "regress", 2, "低耗", [0.25, 0.1, 0.78, 0.15, 0.15], 0.75),
]

data = {
    "part": "partD005",
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": "2026-10-19T00:30:02+08:00",
    "items": items,
}

# self-check before write
from collections import Counter
vc = Counter(i["verdict"] for i in items)
n = len(items)
assert n == 30, n
assert vc["drop"] >= n * 0.3, f"drop ratio too low: {vc}"
for i in items:
    p = i["personas"]
    assert set(p.keys()) == {"P1", "P2", "P3", "P4", "P5"}, i["file"]
    over = [k for k, v in p.items() if v >= 0.8]
    assert len(over) <= 2, (i["file"], over)
    if i["verdict"] == "keep":
        assert max(p.values()) >= 0.75, i["file"]
        assert i["category"] == max(p, key=p.get), i["file"]
        assert 1 <= len(i["desc"]) <= 40 and i["desc"]
        assert 2 <= len(i["tags"]) <= 5
        assert i["symbol"] in ("regress", "rift", "softdef", "neutral")
    if i["verdict"] == "unsure":
        assert i["confidence"] < 0.4, i["file"]
    if i["verdict"] == "drop":
        assert i["negatives"] and i["category"] == ""
print("self-check OK:", dict(vc))

with open(tmp, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# validate parse, then atomic rename
with open(tmp, "r", encoding="utf-8") as f:
    back = json.load(f)
assert back["part"] == "partD005" and len(back["items"]) == 30
os.replace(tmp, final)

# re-read final file to confirm
with open(final, "r", encoding="utf-8") as f:
    fin = json.load(f)
print("written OK:", fin["part"], fin["status"], fin["finished_at"], len(fin["items"]), "items")
print("dist:", dict(vc), f"keep {vc['keep']/n:.0%} / drop {vc['drop']/n:.0%}")
cat = Counter(i["category"] for i in items if i["category"])
print("category:", dict(sorted(cat.items())))
