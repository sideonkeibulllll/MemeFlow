import json, os

part = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD016"
target = os.path.join(part, "labels.json")

def drop_item(f, reason, conf):
    return {
        "file": f, "desc": "", "category": "", "tags": [],
        "symbol": "", "intensity": 0, "mood": "",
        "personas": {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0},
        "negatives": [reason], "confidence": conf, "verdict": "drop",
    }

def neg_item(f, reason, conf):
    d = drop_item(f, reason, conf)
    d["symbol"] = "negative"
    d["intensity"] = 1
    return d

def unsure_blank(f, conf):
    return {
        "file": f, "desc": "", "category": "", "tags": [],
        "symbol": "", "intensity": 0, "mood": "",
        "personas": {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0},
        "negatives": [], "confidence": conf, "verdict": "unsure",
    }

items = [
    drop_item("01_3bb9757d.jpg", "可替代", 0.7),  # 冒泡文字梗，同类极多
    {  # 02 死鱼眼垂头线条女孩
        "file": "02_b7625f00.jpg",
        "desc": "死鱼眼垂头没劲，社恐营业结束、电量见底时发",
        "category": "P3", "tags": ["没电", "麻了", "垂头"],
        "symbol": "regress", "intensity": 2, "mood": "低耗",
        "personas": {"P1": 0.3, "P2": 0.1, "P3": 0.78, "P4": 0.25, "P5": 0.15},
        "negatives": [], "confidence": 0.8, "verdict": "keep",
    },
    drop_item("03_52c55147.jpg", "可替代", 0.6),  # 糊小狗作揖
    drop_item("04_6d3b98ea.jpg", "可替代", 0.6),  # 淤青emoji
    {  # 05 被大手捏脸脸红
        "file": "05_966e861a.jpg",
        "desc": "被捏脸揉脸还脸红，暧昧期撒娇或者逗对方时发",
        "category": "P5", "tags": ["害羞", "暧昧", "撒娇"],
        "symbol": "regress", "intensity": 2, "mood": "害羞",
        "personas": {"P1": 0.6, "P2": 0.25, "P3": 0.1, "P4": 0.15, "P5": 0.72},
        "negatives": [], "confidence": 0.5, "verdict": "unsure",
    },
    drop_item("06_695569d7.jpg", "可替代", 0.6),  # 闪光开心团子
    {  # 07 线条小猫叼东西
        "file": "07_7104e45d.jpg",
        "desc": "线条小猫叼着东西笑，给你带了好东西或分享开心事时发",
        "category": "P2", "tags": ["分享", "开心", "投喂"],
        "symbol": "regress", "intensity": 2, "mood": "开心",
        "personas": {"P1": 0.55, "P2": 0.7, "P3": 0.1, "P4": 0.1, "P5": 0.2},
        "negatives": [], "confidence": 0.5, "verdict": "unsure",
    },
    {  # 08 想妈妈
        "file": "08_31619133.jpg",
        "desc": "闭眼喊妈妈，累到想撒娇或者委屈上头的时候发",
        "category": "P3", "tags": ["委屈", "想撒娇", "累了"],
        "symbol": "regress", "intensity": 2, "mood": "委屈",
        "personas": {"P1": 0.3, "P2": 0.2, "P3": 0.72, "P4": 0.1, "P5": 0.25},
        "negatives": [], "confidence": 0.5, "verdict": "unsure",
    },
    {  # 09 乐乐
        "file": "09_bcd7d522.jpg",
        "desc": "淡定脸说乐乐，被逗乐了或者看到乐事时发",
        "category": "P2", "tags": ["乐了", "淡定", "开心"],
        "symbol": "regress", "intensity": 2, "mood": "平静",
        "personas": {"P1": 0.45, "P2": 0.7, "P3": 0.2, "P4": 0.1, "P5": 0.2},
        "negatives": [], "confidence": 0.5, "verdict": "unsure",
    },
    drop_item("10_265ae674.jpg", "可替代", 0.6),  # 疑问Q版医生
    drop_item("11_a080271d.jpg", "可替代", 0.6),  # 动漫大喊截图
    drop_item("12_a81123bb.jpg", "可替代", 0.5),  # 像素惊恐小人
    drop_item("13_c15de444.jpg", "可替代", 0.6),  # 萌新求带带
    drop_item("14_661f751c.jpg", "可替代", 0.6),  # 你是笨蛋
    neg_item("15_1376ef25.jpg", "负能量黑洞", 0.85),  # 骂人截图
    unsure_blank("16_b6d1880a.jpg", 0.1),  # 过糊读不出
    {  # 17 人类文明凶多吉少
        "file": "17_4b248c03.jpg",
        "desc": "人类文明凶多吉少，看到离谱新闻或者事件时发",
        "category": "P5", "tags": ["发疯", "吐槽", "离谱"],
        "symbol": "rift", "intensity": 3, "mood": "无语",
        "personas": {"P1": 0.3, "P2": 0.55, "P3": 0.4, "P4": 0.2, "P5": 0.68},
        "negatives": [], "confidence": 0.5, "verdict": "unsure",
    },
    drop_item("18_79a2ec74.jpg", "可替代", 0.9),  # 与17为同一张图
    {  # 19 国家一级保护废物
        "file": "19_84f9f3d6.jpg",
        "desc": "自称一级保护废物，摆烂自嘲或者累到不想动时发",
        "category": "P3", "tags": ["躺平", "摆烂", "自嘲"],
        "symbol": "regress", "intensity": 2, "mood": "低耗",
        "personas": {"P1": 0.25, "P2": 0.15, "P3": 0.8, "P4": 0.2, "P5": 0.2},
        "negatives": [], "confidence": 0.75, "verdict": "keep",
    },
    drop_item("20_ef36122a.jpg", "可替代", 0.6),  # 比心
    neg_item("21_e071f3a4.jpg", "低智烂梗", 0.8),  # 我要跟你装逼
    drop_item("22_aba2749f.jpg", "可替代", 0.6),  # 企鹅拍摄暗调大片
    unsure_blank("23_9f581f38.jpg", 0.25),  # 过糊
    {  # 24 哈尽了
        "file": "24_476d00d9.jpg",
        "desc": "眼神死还吐舌，被榨干电量、哈尽了的时候发",
        "category": "P3", "tags": ["没电", "累瘫", "眼神死"],
        "symbol": "regress", "intensity": 2, "mood": "低耗",
        "personas": {"P1": 0.2, "P2": 0.1, "P3": 0.78, "P4": 0.15, "P5": 0.15},
        "negatives": [], "confidence": 0.75, "verdict": "keep",
    },
    drop_item("25_3023a6c2.jpg", "可替代", 0.6),  # 美团外卖梗
    drop_item("26_b5093a5c.jpg", "可替代", 0.5),  # 木头人脸猎奇P图
    unsure_blank("27_5dcdc005.gif", 0.3),  # 粉色符号动图无信息
    {  # 28 Q版流泪咬牙哭
        "file": "28_0e320ad6.gif",
        "desc": "Q版流泪咬牙哭，委屈但不想说重话的时候发",
        "category": "P3", "tags": ["委屈", "流泪", "忍哭"],
        "symbol": "regress", "intensity": 2, "mood": "委屈",
        "personas": {"P1": 0.3, "P2": 0.15, "P3": 0.75, "P4": 0.2, "P5": 0.25},
        "negatives": [], "confidence": 0.7, "verdict": "keep",
    },
    drop_item("29_cb0fe1fb.gif", "无场景", 0.8),  # 纯粉色块
    drop_item("30_1afaad79.gif", "可替代", 0.6),  # 拜托手势
]

# sanity checks before writing
assert len(items) == 30, len(items)
for it in items:
    ps = it["personas"]
    assert set(ps) == {"P1", "P2", "P3", "P4", "P5"}, it["file"]
    over8 = [k for k, v in ps.items() if v >= 0.8]
    assert len(over8) <= 2, (it["file"], over8)
    if it["verdict"] == "keep":
        assert max(ps.values()) >= 0.75, it["file"]
        assert it["category"] in ("P1", "P2", "P3", "P4", "P5")
        assert len(it["desc"]) <= 40, it["file"]
    if it["verdict"] == "drop":
        assert it["negatives"], it["file"]
    if it["symbol"] == "negative":
        assert it["verdict"] == "drop" and all(v == 0 for v in ps.values())
    if it["confidence"] < 0.4:
        assert it["verdict"] == "unsure", it["file"]

counts = {"keep": 0, "unsure": 0, "drop": 0}
for it in items:
    counts[it["verdict"]] += 1
print("dist:", counts, f"drop={counts['drop']/30:.0%}")
assert counts["drop"] / 30 >= 0.30

out = {
    "part": "partD016",
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": "2026-10-19T00:40:00+08:00",
    "items": items,
}

tmp = target + ".tmp"
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
with open(tmp, "r", encoding="utf-8") as f:
    json.load(f)  # verify parseable
os.replace(tmp, target)
print("written:", target)
