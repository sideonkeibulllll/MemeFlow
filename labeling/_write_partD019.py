# -*- coding: utf-8 -*-
"""Atomic write-back for Emoji/partD019/labels.json (v2 schema)."""
import json, os, sys, datetime

PART = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD019"
LJ = os.path.join(PART, "labels.json")

def P(p1, p2, p3, p4, p5):
    return {"P1": p1, "P2": p2, "P3": p3, "P4": p4, "P5": p5}

ZERO = P(0, 0, 0, 0, 0)

items = [
    # 01 纯文字「喜欢喜欢」——文字喜欢图泛滥，无增量
    ("01_172e10dc.jpg", "drop", ["可替代"]),
    # 02 锤桌「死刑！」——萌底+暴躁文字 softdef，嗔怪式撒娇
    ("02_683bb544.jpg", "keep", [], {
        "desc": "朋友嘴欠时锤桌宣判死刑，假装生气其实在撒娇",
        "category": "P1", "tags": ["炸毛", "嗔怪", "锤桌", "开玩笑"],
        "symbol": "softdef", "intensity": 2, "mood": "炸毛",
        "personas": P(0.85, 0.3, 0.1, 0.35, 0.2), "confidence": 0.85}),
    # 03 猫耳合十——萌系合掌图同类太多
    ("03_d6efbcca.gif", "drop", ["可替代"]),
    # 04 比中指但脸红——可爱底图+粗鲁手势，视觉反差 softdef
    ("04_e1db5224.jpg", "keep", [], {
        "desc": "比中指但脸红了，被逗狠了假装嫌弃地发",
        "category": "P1", "tags": ["傲娇", "嫌弃", "假装生气", "被逗"],
        "symbol": "softdef", "intensity": 2, "mood": "傲娇",
        "personas": P(0.85, 0.25, 0.1, 0.3, 0.15), "confidence": 0.85}),
    # 05 闭眼笑+星星——开心答应/欢迎，P2 点火
    ("05_aa64bfa0.gif", "keep", [], {
        "desc": "闭眼笑开花带星星，开心答应或欢迎时发",
        "category": "P2", "tags": ["开心", "答应", "闪亮", "欢迎"],
        "symbol": "regress", "intensity": 2, "mood": "兴奋",
        "personas": P(0.55, 0.8, 0.1, 0.1, 0.3), "confidence": 0.8}),
    # 06 双手递甜点——P1 主动给热情（递东西）
    ("06_29a182c4.gif", "keep", [], {
        "desc": "双手递上甜点，想主动分享点什么的时候发",
        "category": "P1", "tags": ["递东西", "分享", "主动", "招待"],
        "symbol": "regress", "intensity": 2, "mood": "开心",
        "personas": P(0.8, 0.4, 0.15, 0.1, 0.2), "confidence": 0.75}),
    # 07 小猪流泪——哭哭萌图同类多，无增量
    ("07_b0492dad.jpg", "drop", ["可替代"]),
    # 08 企鹅歪头——歪头杀图泛滥
    ("08_3de94c0f.gif", "drop", ["可替代"]),
    # 09 被摸头闭眼笑——亲近/安慰场景清楚
    ("09_f36f2be8.jpg", "keep", [], {
        "desc": "被摸头时闭眼笑，亲近或被安慰到的时候发",
        "category": "P1", "tags": ["摸头", "亲近", "安慰", "害羞"],
        "symbol": "regress", "intensity": 2, "mood": "开心",
        "personas": P(0.8, 0.3, 0.3, 0.15, 0.2), "confidence": 0.8}),
    # 10「记录丢人过程」——起哄看乐子，五人格无人主场
    ("10_b5476403.jpg", "drop", ["可替代"]),
    # 11「碎觉碎觉 狗命要紧」——P3 下线自嘲，锚定级
    ("11_e193cffb.gif", "keep", [], {
        "desc": "躺倒说狗命要紧，撑不住了想下线的时候发",
        "category": "P3", "tags": ["躺平", "碎觉", "下线", "没电"],
        "symbol": "regress", "intensity": 2, "mood": "低耗",
        "personas": P(0.3, 0.1, 0.9, 0.15, 0.15), "confidence": 0.9}),
    # 12 大怒 >< 眼——纯失态生气脸，无主场
    ("12_b410dc99.jpg", "drop", ["可替代"]),
    # 13「获得成就！冒泡」——游戏圈层梗，外向性弱
    ("13_d0306796.jpg", "drop", ["可替代"]),
    # 14「你是坏猫」——简笔嗔怪图同类多
    ("14_51f21d3b.jpg", "drop", ["可替代"]),
    # 15 黑猫圆眼盯——黑猫图多，增量不足
    ("15_ae24ee96.jpg", "drop", ["可替代"]),
    # 16 乌云下叼草静坐——安静不说话，P3 低耗
    ("16_bb90a575.gif", "keep", [], {
        "desc": "安静坐着不说话，有点丧但还撑得住的时候发",
        "category": "P3", "tags": ["低落", "安静", "不想说话", "静坐"],
        "symbol": "regress", "intensity": 2, "mood": "低落",
        "personas": P(0.25, 0.15, 0.8, 0.1, 0.55), "confidence": 0.8}),
    # 17 白发脸红闭眼笑——脸红萌图极多
    ("17_1dcb51be.jpg", "drop", ["可替代"]),
    # 18 冷汗裹毯——尴尬焦虑，P3 0.7 落 unsure 区间
    ("18_5bde6d67.gif", "unsure", [], {
        "desc": "冒冷汗缩成一团，尴尬焦虑到不行的时候发",
        "category": "P3", "tags": ["冷汗", "焦虑", "尴尬", "紧张"],
        "symbol": "regress", "intensity": 2, "mood": "焦虑",
        "personas": P(0.3, 0.2, 0.7, 0.1, 0.2), "confidence": 0.35}),
    # 19 黄脸拍手——起哄嘲讽，没人格主场
    ("19_778c84ec.gif", "drop", ["可替代"]),
    # 20 故障猫低清晰版——与 21 判重，保留更清晰的 21
    ("20_3deae88e.jpg", "drop", ["可替代"]),
    # 21 故障猫——rift 崩坏，破防自嘲
    ("21_f80ef9dc.jpg", "unsure", [], {
        "desc": "故障扭曲的猫，破防了或者装哭的时候发",
        "category": "P3", "tags": ["破防", "装哭", "故障", "哭哭猫"],
        "symbol": "rift", "intensity": 2, "mood": "破防",
        "personas": P(0.4, 0.35, 0.65, 0.1, 0.25), "confidence": 0.35}),
    # 22 双笑脸爱心——示爱 emoji，P1 0.7 落 unsure 区间
    ("22_010a06b7.jpg", "unsure", [], {
        "desc": "两个笑脸蹭在一起冒爱心，想主动示好的时候发",
        "category": "P1", "tags": ["示好", "爱心", "暧昧", "主动"],
        "symbol": "regress", "intensity": 2, "mood": "害羞",
        "personas": P(0.7, 0.4, 0.1, 0.2, 0.5), "confidence": 0.35}),
    # 23 迪亚波罗流口水——rift 发癫，圈层限定
    ("23_bb8dc633.jpg", "unsure", [], {
        "desc": "突然发癫的脸，朋友间没由来抽风的时候发",
        "category": "P2", "tags": ["发癫", "抽风", "离谱", "jojo"],
        "symbol": "rift", "intensity": 2, "mood": "发癫",
        "personas": P(0.3, 0.6, 0.1, 0.2, 0.45), "confidence": 0.35}),
    # 24 Bandit 坏笑——使坏起哄梗，替代性强
    ("24_503cd736.jpg", "drop", ["可替代"]),
    # 25 洛天依闪亮笑——元气回应，P2
    ("25_dfcb09af.jpg", "keep", [], {
        "desc": "眼睛亮亮元气笑，积极回应的时候发",
        "category": "P2", "tags": ["元气", "闪亮", "回应", "营业"],
        "symbol": "regress", "intensity": 2, "mood": "兴奋",
        "personas": P(0.6, 0.8, 0.1, 0.1, 0.3), "confidence": 0.8}),
    # 26 叠鸟举剑——简笔层级梗，想不出具体对话场景
    ("26_0a11149c.gif", "drop", ["无场景"]),
    # 27 柴犬「我的刀盾」——阴阳前缀梗，没人格主场
    ("27_9f8c3b56.jpg", "drop", ["可替代"]),
    # 28 wink「早安~」——早上主动打招呼，P1 热情信号
    ("28_5d8d1962.jpg", "keep", [], {
        "desc": "wink 说早安，早上主动打招呼的时候发",
        "category": "P1", "tags": ["早安", "打招呼", "问候", "主动"],
        "symbol": "regress", "intensity": 2, "mood": "开心",
        "personas": P(0.8, 0.4, 0.15, 0.1, 0.3), "confidence": 0.8}),
    # 29 死鱼眼+能量饮料+电脑——熬夜赶工过载，符号浓度高
    ("29_cc19ed69.jpg", "keep", [], {
        "desc": "死鱼眼对着电脑灌能量饮料，熬夜赶工没电时发",
        "category": "P3", "tags": ["熬夜", "赶工", "没电", "死鱼眼"],
        "symbol": "regress", "intensity": 3, "mood": "过载",
        "personas": P(0.3, 0.15, 0.85, 0.2, 0.25), "confidence": 0.85}),
    # 30 粉发忍泪——忍泪萌图多，增量不足
    ("30_726f7511.jpg", "drop", ["可替代"]),
]

out_items = []
for entry in items:
    f = entry[0]
    verdict = entry[1]
    if verdict == "drop":
        neg = entry[2] if len(entry) > 2 else []
        conf = 0.9 if (len(entry) > 3 and isinstance(entry[3], (int, float))) else 0.8
        out_items.append({
            "file": f, "desc": "", "category": "", "tags": [],
            "symbol": "", "intensity": 0, "mood": "",
            "personas": dict(ZERO), "negatives": neg,
            "confidence": conf, "verdict": "drop"})
    else:
        d = entry[3]
        out_items.append({
            "file": f, "desc": d["desc"], "category": d["category"],
            "tags": d["tags"], "symbol": d["symbol"],
            "intensity": d["intensity"], "mood": d["mood"],
            "personas": d["personas"], "negatives": [],
            "confidence": d["confidence"], "verdict": verdict})

# 判重那张（20）confidence 提高，标明是判重淘汰
for it in out_items:
    if it["file"] == "20_3deae88e.jpg":
        it["confidence"] = 0.9
    if it["file"] == "26_0a11149c.gif":
        it["confidence"] = 0.75
    if it["file"] == "27_9f8c3b56.jpg":
        it["confidence"] = 0.75

# sanity checks before writing
assert len(out_items) == 30, len(out_items)
n_keep = sum(1 for i in out_items if i["verdict"] == "keep")
n_unsure = sum(1 for i in out_items if i["verdict"] == "unsure")
n_drop = sum(1 for i in out_items if i["verdict"] == "drop")
assert n_drop / 30 >= 0.30, f"drop ratio too low: {n_drop}/30"
for i in out_items:
    ps = i["personas"]
    assert set(ps.keys()) == {"P1", "P2", "P3", "P4", "P5"}, i["file"]
    assert sum(1 for v in ps.values() if v >= 0.8) <= 2, i["file"]
    if i["verdict"] == "keep":
        assert max(ps.values()) >= 0.75, i["file"]
        assert i["category"] in ("P1", "P2", "P3", "P4", "P5"), i["file"]
        assert len(i["desc"]) <= 40, (i["file"], len(i["desc"]))
        assert 2 <= len(i["tags"]) <= 5, i["file"]
        assert i["negatives"] == [], i["file"]
    if i["verdict"] == "unsure":
        assert i["confidence"] < 0.4, i["file"]
    if i["verdict"] == "drop":
        assert i["symbol"] == "" and i["intensity"] == 0, i["file"]

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
doc = {
    "part": "partD019",
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": now.strftime("%Y-%m-%dT%H:%M:%S+08:00"),
    "items": out_items,
}

tmp = LJ + ".tmp"
with open(tmp, "w", encoding="utf-8") as fp:
    json.dump(doc, fp, ensure_ascii=False, indent=2)

# verify tmp parses
with open(tmp, "r", encoding="utf-8") as fp:
    back = json.load(fp)
assert back == doc
assert len(back["items"]) == 30

os.replace(tmp, LJ)

# re-read final file to confirm
with open(LJ, "r", encoding="utf-8") as fp:
    final = json.load(fp)
assert final["status"] == "done"
assert final["finished_at"]
assert len(final["items"]) == 30

cats = {}
for i in final["items"]:
    if i["category"]:
        cats[i["category"]] = cats.get(i["category"], 0) + 1
print(f"WRITE OK keep={n_keep} unsure={n_unsure} drop={n_drop} cats={cats}")
print("finished_at:", final["finished_at"])
