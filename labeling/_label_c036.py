# -*- coding: utf-8 -*-
"""partC036 打标结果 -> 原子写入 labels.json"""
import json, os, datetime

BASE = os.path.dirname(os.path.abspath(__file__))
PART = os.path.join(BASE, "Emoji", "partC036")
LB = os.path.join(PART, "labels.json")

KEEP, UNSURE, DROP = "keep", "unsure", "drop"


def it(desc, cat, tags, sym, inten, mood, p, verdict, neg=None, conf=0.6):
    return {
        "desc": desc, "category": cat, "tags": tags, "symbol": sym,
        "intensity": inten, "mood": mood, "personas": p,
        "negatives": neg or [], "confidence": conf, "verdict": verdict,
    }


def dr(neg):
    return {"desc": "", "category": "", "tags": [], "symbol": "", "intensity": 0,
            "mood": "", "personas": {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0},
            "negatives": neg, "confidence": None, "verdict": DROP}


L = {}

L["01_7053c8f3.gif"] = it(
    "被生活锤完想自嘲一句，累到不想解释的时候发",
    "P3",
    ["自嘲", "疲惫", "被打断热情", "二次元"],
    "rift", 2, "疲惫",
    {"P1": 0.62, "P2": 0.15, "P3": 0.65, "P4": 0.15, "P5": 0.3},
    UNSURE, conf=0.55)

L["02_b07bdb8d.gif"] = dr(["无场景"])
L["03_a473b529.gif"] = it(
    "要说睡了的时候发，缩进被窝比说晚安更快",
    "P3",
    ["晚安", "睡觉", "收场", "兔子"],
    "regress", 2, "安顿",
    {"P1": 0.3, "P2": 0.2, "P3": 0.72, "P4": 0.15, "P5": 0.3},
    UNSURE, conf=0.55)
L["04_0c83bd45.png"] = it(
    "对方选什么都行的那种宠，发它比自己挑更快",
    "P3",
    ["都可以", "不费脑", "宠着", "白猫"],
    "regress", 1, "随意",
    {"P1": 0.55, "P2": 0.2, "P3": 0.58, "P4": 0.25, "P5": 0.2},
    UNSURE, conf=0.45)
L["05_a7ed9eaa.jpg"] = dr(["低智烂梗"])
L["06_c8f1405a.jpg"] = dr(["可替代"])
L["07_9b8fcb7a.jpg"] = dr(["可替代"])
L["08_5fa84fa4.jpg"] = dr(["无场景"])
L["09_5e989101.jpg"] = dr(["可替代"])
L["10_963c2a33.jpg"] = dr(["无场景"])
L["11_6497fbdd.jpg"] = it(
    "对方说了句不想接的话，用它代替已读不回",
    "P3",
    ["无语", "不想接话", "看淡", "灰猫"],
    "neutral", 2, "死心",
    {"P1": 0.15, "P2": 0.2, "P3": 0.62, "P4": 0.4, "P5": 0.35},
    UNSURE, conf=0.5)
L["12_b8c410c0.png"] = it(
    "喊人一起打游戏的时候发，比说三句快上线省事",
    "P2",
    ["上号", "召集", "打游戏", "Q版"],
    "regress", 2, "来劲",
    {"P1": 0.5, "P2": 0.76, "P3": 0.15, "P4": 0.45, "P5": 0.1},
    KEEP, conf=0.7)
L["13_5b9e20d6.png"] = dr(["爹味说教"])
L["14_e332cb24.jpg"] = dr(["可替代"])
L["15_2b890475.gif"] = dr(["可替代"])
L["16_960a7b79.gif"] = dr(["可替代"])
L["17_4b05be7d.jpg"] = dr(["可替代"])
L["18_4f48dc27.jpg"] = it(
    "周末躺平摆烂但还挺开心的那种，发出来不用解释",
    "P3",
    ["周末", "摆烂", "荡秋千", "低耗快乐"],
    "regress", 2, "懒洋洋",
    {"P1": 0.35, "P2": 0.4, "P3": 0.62, "P4": 0.1, "P5": 0.35},
    UNSURE, conf=0.5)
L["19_598ee012.jpg"] = it(
    "想求对方一件事又不太好意思直说，先拿它试探",
    "P1",
    ["试探", "求东西", "期待", "橘猫"],
    "regress", 2, "试探",
    {"P1": 0.68, "P2": 0.2, "P3": 0.25, "P4": 0.15, "P5": 0.2},
    UNSURE, conf=0.55)
L["20_f98a5027.jpg"] = dr(["低智烂梗"])
L["21_5174fe38.jpg"] = dr(["太吵"])
L["22_9235cb3a.gif"] = dr(["无场景"])
L["23_315fccff.gif"] = it(
    "今天什么都不想干的时候发，一句不想动就够交代",
    "P3",
    ["不想动", "瘫", "低耗", "团子"],
    "regress", 2, "低耗",
    {"P1": 0.3, "P2": 0.15, "P3": 0.78, "P4": 0.15, "P5": 0.2},
    KEEP, conf=0.68)
L["24_d8ed287e.gif"] = dr(["无场景"])
L["25_728a58aa.gif"] = dr(["可替代"])
L["26_18ec22b1.gif"] = it(
    "对方提了不想接受的要求，软着声音也说不行",
    "P4",
    ["划界", "不行", "温柔拒绝", "团子"],
    "regress", 2, "温和",
    {"P1": 0.25, "P2": 0.2, "P3": 0.3, "P4": 0.76, "P5": 0.15},
    KEEP, conf=0.68)
L["27_4ad4b4aa.gif"] = dr(["低智烂梗"])
L["28_796af62c.gif"] = dr(["无场景"])
L["29_be7ecdb4.jpg"] = dr(["可替代"])
L["30_34838c96.jpg"] = dr(["优越感鄙视链"])

with open(LB, "r", encoding="utf-8") as f:
    doc = json.load(f)

n = 0
for item in doc["items"]:
    fn = item["file"]
    assert fn in L, "缺少判定: " + fn
    item.update(L[fn])
    item["name"] = ""
    n += 1

assert n == 30, n
doc["status"] = "done"
doc["finished_at"] = datetime.datetime.now().replace(
    microsecond=0).isoformat() + "+08:00"

tmp = LB + ".tmp"
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
    f.flush()
    os.fsync(f.fileno())

with open(tmp, "r", encoding="utf-8") as f:
    chk = json.load(f)
assert chk["status"] == "done" and len(chk["items"]) == 30
os.replace(tmp, LB)

# 报告
from collections import Counter
c = Counter(i["verdict"] for i in chk["items"])
cat = Counter(i["category"] for i in chk["items"] if i["category"])
tot = len(chk["items"])
print("partC036 | %d 张 | keep %d (%d%%) / unsure %d (%d%%) / drop %d (%d%%)" % (
    tot, c[KEEP], round(c[KEEP] / tot * 100), c[UNSURE],
    round(c[UNSURE] / tot * 100), c[DROP], round(c[DROP] / tot * 100)))
print("分类:", ", ".join("%s %d" % (k, cat[k]) for k in ["P1", "P2", "P3", "P4", "P5"]))
print("字段校验: personas 键数异常 =", sum(
    1 for i in chk["items"] if len(i["personas"]) != 5))
print(">=0.8 超过两个的项 =", sum(
    1 for i in chk["items"] if sum(1 for v in i["personas"].values() if v >= 0.8) > 2))
print("keep 缺 >=0.75 的项 =", sum(
    1 for i in chk["items"] if i["verdict"] == KEEP and max(i["personas"].values()) < 0.75))
print("非 drop 却缺 category/desc 的项 =", sum(
    1 for i in chk["items"] if i["verdict"] != DROP and (not i["category"] or not i["desc"])))
print("negative 全 drop 校验 =", sum(
    1 for i in chk["items"] if i["symbol"] == "negative" and i["verdict"] != DROP))
