# -*- coding: utf-8 -*-
"""partD003 标注写回脚本：构建 v2 结构 -> 原子写入 labels.json"""
import json, os, sys

D = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD003"
OUT = os.path.join(D, "labels.json")
TMP = OUT + ".tmp"

def P(p1=0, p2=0, p3=0, p4=0, p5=0):
    return {"P1": p1, "P2": p2, "P3": p3, "P4": p4, "P5": p5}

def drop3q(file, reason, conf=0.85):
    # 三问淘汰：只写 verdict + negatives，其余留空
    return {
        "file": file, "desc": "", "category": "", "tags": [],
        "symbol": "", "intensity": 0, "mood": "",
        "personas": P(), "negatives": [reason],
        "confidence": conf, "verdict": "drop",
    }

items = [
    # 01 橘发猫耳 chibi 趴平装死
    {"file": "01_fed181f2.gif",
     "desc": "趴平装死，撑不住了想结束对话时发这个",
     "category": "P3", "tags": ["躺平", "装死", "低电量", "结束对话"],
     "symbol": "regress", "intensity": 2, "mood": "低耗",
     "personas": P(0.35, 0.15, 0.9, 0.2, 0.1),
     "negatives": [], "confidence": 0.9, "verdict": "keep"},
    # 02 粉发异色瞳 叹气「うへ～」
    {"file": "02_3ed4024b.jpg",
     "desc": "叹气一声うへ，被无语到又懒得解释的时候发",
     "category": "P3", "tags": ["叹气", "无语", "懒得解释", "累"],
     "symbol": "regress", "intensity": 2, "mood": "疲惫",
     "personas": P(0.3, 0.25, 0.75, 0.3, 0.15),
     "negatives": [], "confidence": 0.8, "verdict": "keep"},
    # 03 亚瑟摩根伸手：三问过但五个 P 全 <0.5（索取型求助，没人格主场）
    {"file": "03_60340da8.jpg",
     "desc": "", "category": "", "tags": [],
     "symbol": "rift", "intensity": 2, "mood": "",
     "personas": P(0.3, 0.4, 0.2, 0.1, 0.2),
     "negatives": [], "confidence": 0.5, "verdict": "drop"},
    # 04 紫发少女 轻微笑脸 GIF
    {"file": "04_c650719c.gif",
     "desc": "安安静静笑一下，不知道说啥的时候当个缓冲",
     "category": "P4", "tags": ["微笑", "缓冲", "不知道说啥"],
     "symbol": "regress", "intensity": 1, "mood": "温柔",
     "personas": P(0.5, 0.45, 0.3, 0.6, 0.3),
     "negatives": [], "confidence": 0.38, "verdict": "unsure"},
    # 05 粉 chibi 捂嘴偷乐
    {"file": "05_b882a814.gif",
     "desc": "捂着嘴偷乐，得逞了或者憋笑的时候发",
     "category": "P2", "tags": ["偷乐", "憋笑", "得逞", "使坏"],
     "symbol": "regress", "intensity": 2, "mood": "窃喜",
     "personas": P(0.55, 0.75, 0.15, 0.25, 0.3),
     "negatives": [], "confidence": 0.75, "verdict": "keep"},
    # 06 与 05 同内容不同编码
    drop3q("06_8378a2ee.gif", "可替代"),
    # 07 侦探皮卡丘「你给我等住」
    {"file": "07_0eb580b8.jpg",
     "desc": "侦探皮卡丘放狠话，对方想跑路时拦一下",
     "category": "P4", "tags": ["放狠话", "拦截", "玩笑威胁"],
     "symbol": "softdef", "intensity": 2, "mood": "放狠话",
     "personas": P(0.6, 0.3, 0.15, 0.75, 0.25),
     "negatives": [], "confidence": 0.8, "verdict": "keep"},
    # 08 68x68 糙绘「正经」脸
    drop3q("08_b55259c8.jpg", "可替代"),
    # 09  Minecraft 皮肤扛鱼「摸鱼」
    {"file": "09_9fae31ea.gif",
     "desc": "扛着鱼说摸鱼，上班上课想划水的时候发",
     "category": "P3", "tags": ["摸鱼", "划水", "游戏梗"],
     "symbol": "rift", "intensity": 1, "mood": "摸鱼",
     "personas": P(0.3, 0.55, 0.6, 0.15, 0.2),
     "negatives": [], "confidence": 0.38, "verdict": "unsure"},
    # 10 萌系少女点赞「必须重拳出击」
    {"file": "10_8921ddea.jpg",
     "desc": "笑眯眯放狠话，被离谱事气笑的时候重拳出击",
     "category": "P1", "tags": ["重拳出击", "气笑", "放狠话", "反击"],
     "symbol": "softdef", "intensity": 3, "mood": "炸毛",
     "personas": P(0.9, 0.3, 0.1, 0.85, 0.2),
     "negatives": [], "confidence": 0.9, "verdict": "keep"},
    # 11 白发 chibi 吐舌「咯」
    {"file": "11_708be381.jpg",
     "desc": "吐舌眨眼略一个，逗完对方等反应的时候发",
     "category": "P1", "tags": ["略", "使坏", "逗一下"],
     "symbol": "regress", "intensity": 1, "mood": "使坏",
     "personas": P(0.65, 0.6, 0.15, 0.3, 0.25),
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 12 与 11 同内容不同压缩
    drop3q("12_93956c8c.jpg", "可替代"),
    # 13 糙绘裹被子训斥「还不睡觉」
    {"file": "13_7fc0b924.jpg",
     "desc": "裹着被子训人，催对方睡觉又不好意思直说时发",
     "category": "P4", "tags": ["催睡", "关心", "嘴硬"],
     "symbol": "rift", "intensity": 2, "mood": "训斥",
     "personas": P(0.5, 0.2, 0.25, 0.75, 0.15),
     "negatives": [], "confidence": 0.7, "verdict": "keep"},
    # 14 诡笑猫 + 红晕
    {"file": "14_80d5b61f.jpg",
     "desc": "猫笑成这个样，憋着坏笑不知道接什么时发",
     "category": "P2", "tags": ["诡笑", "憋笑", "使坏"],
     "symbol": "rift", "intensity": 2, "mood": "诡笑",
     "personas": P(0.5, 0.7, 0.2, 0.25, 0.3),
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 15 与 14 同姿势（差 1px 缩放）
    drop3q("15_5c5e744f.jpg", "可替代"),
    # 16 118x73 糙绘点赞
    drop3q("16_bb4d1477.jpg", "可替代"),
    # 17 Doge 聊条截图「打人名字还不会打」：怼人梗，无人格主场且同类海量
    {"file": "17_a19d4b1a.jpg",
     "desc": "", "category": "", "tags": [],
     "symbol": "rift", "intensity": 2, "mood": "",
     "personas": P(0.2, 0.25, 0.15, 0.35, 0.4),
     "negatives": ["可替代"], "confidence": 0.6, "verdict": "drop"},
    # 18 与 17 同内容
    drop3q("18_b65ed30e.jpg", "可替代"),
    # 19 MC 成就弹窗「究极冒泡」
    {"file": "19_22d17507.jpg",
     "desc": "游戏成就弹窗，给自己达成的小事盖章时发",
     "category": "P2", "tags": ["成就", "达成", "游戏梗"],
     "symbol": "rift", "intensity": 1, "mood": "达成",
     "personas": P(0.5, 0.6, 0.3, 0.15, 0.25),
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 20/21/22 与 19 同内容
    drop3q("20_e9350d5a.jpg", "可替代"),
    drop3q("21_91bc5717.jpg", "可替代"),
    drop3q("22_3ac720d4.jpg", "可替代"),
    # 23 大眼猫贴纸（带重影）
    {"file": "23_5fe209a6.jpg",
     "desc": "眼神已经飞了，被掏空又不知道说啥时发这个呆",
     "category": "P3", "tags": ["呆滞", "恍惚", "灵魂出窍", "没电"],
     "symbol": "regress", "intensity": 2, "mood": "恍惚",
     "personas": P(0.4, 0.6, 0.75, 0.15, 0.2),
     "negatives": [], "confidence": 0.75, "verdict": "keep"},
    # 24 棉花娃娃实物 GIF，无聊天场景
    drop3q("24_1a06a4e3.gif", "无场景"),
    # 25 与 26 同内容（26 文件更大更清晰）
    drop3q("25_34bc0831.jpg", "可替代"),
    # 26 黄瓜脸「啊？」
    {"file": "26_6ad8e793.jpg",
     "desc": "黄瓜脸啊？一声，没反应过来或被问住时发",
     "category": "P2", "tags": ["啊？", "懵", "没反应过来"],
     "symbol": "regress", "intensity": 1, "mood": "懵",
     "personas": P(0.35, 0.65, 0.35, 0.15, 0.2),
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 27 像素苹果爱心
    {"file": "27_a3dbecbd.jpg",
     "desc": "像素小爱心，想说喜欢又不想太正式的时候发",
     "category": "P1", "tags": ["比心", "喜欢", "表白", "可爱"],
     "symbol": "regress", "intensity": 1, "mood": "甜",
     "personas": P(0.75, 0.5, 0.2, 0.2, 0.6),
     "negatives": [], "confidence": 0.7, "verdict": "keep"},
    # 28 模糊不可辨识梗图
    drop3q("28_575386d3.jpg", "无场景"),
    # 29 通用猫脸反应图，同类可替代
    drop3q("29_d76eec61.jpg", "可替代"),
    # 30 抽象铅笔草图，无场景
    drop3q("30_ad5f33a8.jpg", "无场景"),
]

assert len(items) == 30, len(items)

# ---- 自检 ----
keep = [i for i in items if i["verdict"] == "keep"]
unsure = [i for i in items if i["verdict"] == "unsure"]
drop = [i for i in items if i["verdict"] == "drop"]
assert len(drop) >= 9, "drop 不足 30%"
for i in keep:
    ps = i["personas"]
    assert max(ps.values()) >= 0.75, i["file"]
    assert sum(1 for v in ps.values() if v >= 0.8) <= 2, i["file"]
    assert i["category"] in ("P1", "P2", "P3", "P4", "P5"), i["file"]
    assert 0 < len(i["desc"]) <= 40, i["file"]
for i in unsure:
    assert i["category"], i["file"]
    assert i["confidence"] < 0.4, i["file"]
    assert 0 < len(i["desc"]) <= 40, i["file"]
for i in items:
    assert set(i["personas"].keys()) == {"P1", "P2", "P3", "P4", "P5"}, i["file"]
    if i["verdict"] == "drop":
        assert i["category"] == "", i["file"]
        if "negative" == i["symbol"]:
            assert all(v == 0 for v in i["personas"].values())

from collections import Counter
cats = Counter(i["category"] for i in keep + unsure)
print("keep %d (%.0f%%) / unsure %d (%.0f%%) / drop %d (%.0f%%)" % (
    len(keep), len(keep) / 30 * 100,
    len(unsure), len(unsure) / 30 * 100,
    len(drop), len(drop) / 30 * 100))
print("category:", dict(sorted(cats.items())))
print("keep category:", dict(sorted(Counter(i["category"] for i in keep).items())))

data = {
    "part": "partD003",
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": "2026-10-19T00:31:34+08:00",
    "items": items,
}

# ---- 原子写回 ----
with open(TMP, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
with open(TMP, "r", encoding="utf-8") as f:
    json.load(f)  # 确认可解析
os.replace(TMP, OUT)

# ---- 重读确认 ----
with open(OUT, "r", encoding="utf-8") as f:
    back = json.load(f)
assert back["status"] == "done"
assert len(back["items"]) == 30
assert all("verdict" in it and it["verdict"] for it in back["items"])
print("OK written:", OUT)
