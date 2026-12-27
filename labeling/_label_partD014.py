# -*- coding: utf-8 -*-
"""partD014 打标写回：整份覆写 labels.json，原子写入。"""
import os, json, tempfile
from datetime import datetime, timezone, timedelta

PART = "partD014"
BASE = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji"
TARGET = os.path.join(BASE, PART, "labels.json")

def P(p1, p2, p3, p4, p5):
    return {"P1": p1, "P2": p2, "P3": p3, "P4": p4, "P5": p5}

def drop_item(f, reason, conf=0.75):
    return {
        "file": f, "desc": "", "category": "", "tags": [], "symbol": "",
        "intensity": 0, "mood": "", "personas": P(0, 0, 0, 0, 0),
        "negatives": [reason], "confidence": conf, "verdict": "drop",
    }

items = []

# 01 Cage 点烟（火灾废墟背景）—— 郑重应战，P2 主动发起
items.append({
    "file": "01_bddc8c40.jpg",
    "desc": "接大活开搞前发这个，郑重其事地说看我表演",
    "category": "P2",
    "tags": ["开搞", "郑重", "应承", "整活"],
    "symbol": "rift", "intensity": 3, "mood": "郑重",
    "personas": P(0.3, 0.78, 0.05, 0.2, 0.3),
    "negatives": [], "confidence": 0.8, "verdict": "keep",
})
items.append(drop_item("02_2138c690.jpg", "可替代"))          # 潜水成就黑话横幅
items.append(drop_item("03_fa9508f0.jpg", "可替代"))          # Keanu 点烟，与 01 同梗同功能
# 04 bla!有蚊子 —— 被小事实力破防，P3 沾边
items.append({
    "file": "04_6d9d5d1c.gif",
    "desc": "被蚊子和小事实力破防的瞬间，抓狂但好笑",
    "category": "P3",
    "tags": ["破防", "抓狂", "蚊子", "小事"],
    "symbol": "rift", "intensity": 2, "mood": "抓狂",
    "personas": P(0.3, 0.35, 0.65, 0.1, 0.15),
    "negatives": [], "confidence": 0.35, "verdict": "unsure",
})
# 05 金发从枕头后探头 —— 偷感+得逞，P1 柔和入口
items.append({
    "file": "05_76dc2d20.jpg",
    "desc": "从枕头后探头偷看，被发现了就发这个将一军",
    "category": "P1",
    "tags": ["偷看", "探头", "被发现", "暧昧"],
    "symbol": "regress", "intensity": 2, "mood": "窃喜",
    "personas": P(0.68, 0.3, 0.1, 0.15, 0.6),
    "negatives": [], "confidence": 0.45, "verdict": "unsure",
})
items.append(drop_item("06_5b8f0c9d.jpg", "可替代"))          # 何意味杯面猫，通用困惑图无主场
# 07 极简线条躺平 —— P3 低耗出口
items.append({
    "file": "07_1f1fe56f.jpg",
    "desc": "累到不想动的时候发这个，瘫成线条比打字更轻",
    "category": "P3",
    "tags": ["躺平", "没电", "瘫倒", "省电"],
    "symbol": "regress", "intensity": 2, "mood": "低耗",
    "personas": P(0.35, 0.1, 0.8, 0.2, 0.1),
    "negatives": [], "confidence": 0.85, "verdict": "keep",
})
items.append(drop_item("08_12c01181.jpg", "可替代"))          # 与 09 为同图低分辨率副本
# 09 miku Q 版大哭（960x960，保留清晰版）—— 萌化大哭缓冲
items.append({
    "file": "09_7238bba4.jpg",
    "desc": "破防大哭收不住的时候发，夸张哭相代替真崩溃",
    "category": "P3",
    "tags": ["大哭", "破防", "哭了", "夸张"],
    "symbol": "regress", "intensity": 2, "mood": "大哭",
    "personas": P(0.3, 0.1, 0.62, 0.15, 0.1),
    "negatives": [], "confidence": 0.4, "verdict": "unsure",
})
# 10 持枪白猫探头 —— P4 可爱但有刀
items.append({
    "file": "10_433470a0.jpg",
    "desc": "探头小猫暗处持枪，玩笑式划边界的时候发",
    "category": "P4",
    "tags": ["划界", "持枪", "拒绝", "可爱有刀"],
    "symbol": "rift", "intensity": 3, "mood": "平静",
    "personas": P(0.2, 0.4, 0.2, 0.85, 0.3),
    "negatives": [], "confidence": 0.85, "verdict": "keep",
})
# 11 寿司 miku —— 分享离谱可爱，P2 能用
items.append({
    "file": "11_fb435a4d.jpg",
    "desc": "饭团捏成美少女，看到离谱可爱的东西时分享",
    "category": "P2",
    "tags": ["好可爱", "分享", "美食", "手办"],
    "symbol": "regress", "intensity": 2, "mood": "可爱",
    "personas": P(0.55, 0.7, 0.1, 0.1, 0.35),
    "negatives": [], "confidence": 0.45, "verdict": "unsure",
})
items.append(drop_item("12_84da48ac.jpg", "可替代"))          # 纯美少女侧脸特写
items.append(drop_item("13_6b521884.jpg", "可替代"))          # 猫耳星星眼，同质化严重
# 14 黑猫闭眼喝茶 zzz —— 安静低耗
items.append({
    "file": "14_3dafc6c0.jpg",
    "desc": "安静喝东西不说话，人在但低耗的时候发这个",
    "category": "P3",
    "tags": ["安静", "喝茶", "低耗", "不说话"],
    "symbol": "regress", "intensity": 1, "mood": "低耗",
    "personas": P(0.4, 0.2, 0.7, 0.25, 0.45),
    "negatives": [], "confidence": 0.45, "verdict": "unsure",
})
items.append(drop_item("15_0a8d2f65.jpg", "可替代"))          # 淡定脸无文字
items.append(drop_item("16_4ee96fa2.jpg", "可替代"))          # 红发盯人特写
# 17 胖猫想抱抱 —— 撒娇但自嘲缓冲
items.append({
    "file": "17_6d6a56ee.jpg",
    "desc": "想抱抱但先自嘲肚子，撒娇不伸手的时候发",
    "category": "P1",
    "tags": ["撒娇", "想抱抱", "自嘲", "亲近"],
    "symbol": "regress", "intensity": 2, "mood": "撒娇",
    "personas": P(0.68, 0.2, 0.15, 0.1, 0.5),
    "negatives": [], "confidence": 0.45, "verdict": "unsure",
})
items.append(drop_item("18_c0978c40.jpg", "可替代"))          # 粉发温柔托腮，同质萌图
items.append(drop_item("19_3506e919.png", "可替代"))          # 竖大拇指点赞图
# 20 可爱底图+红温脏字 —— softdef 核心出口
items.append({
    "file": "20_a5184f67.jpg",
    "desc": "可爱底图配红温脏字，被整无语炸毛但不真气",
    "category": "P1",
    "tags": ["红温", "炸毛", "服了", "傲娇"],
    "symbol": "softdef", "intensity": 3, "mood": "红温",
    "personas": P(0.82, 0.2, 0.1, 0.5, 0.2),
    "negatives": [], "confidence": 0.85, "verdict": "keep",
})
items.append(drop_item("21_9339862b.gif", "可替代"))          # 喝奶茶悠闲图，与 14 同族
items.append(drop_item("22_ee96f021.jpg", "可替代"))          # 大哥太坑了，通用吐槽无主场
items.append(drop_item("23_fe5a291f.gif", "可替代"))          # 震惊猫喊叫，同质化
# 24 简笔小猫跑路 —— 轻快溜了，P2 边缘
items.append({
    "file": "24_ccd50b82.jpg",
    "desc": "小步跑路赶去赴约，溜了的时候发这个",
    "category": "P2",
    "tags": ["跑路", "溜了", "赴约", "轻快"],
    "symbol": "regress", "intensity": 1, "mood": "轻快",
    "personas": P(0.45, 0.55, 0.15, 0.1, 0.2),
    "negatives": [], "confidence": 0.35, "verdict": "unsure",
})
# 25 蓝猫星星眼吐舌 —— P2 好喜欢出口
items.append({
    "file": "25_663429f6.jpg",
    "desc": "眼睛发光嘴巴大张，看到好喜欢的东西就发",
    "category": "P2",
    "tags": ["好喜欢", "星星眼", "兴奋", "发光"],
    "symbol": "regress", "intensity": 2, "mood": "兴奋",
    "personas": P(0.5, 0.78, 0.05, 0.1, 0.3),
    "negatives": [], "confidence": 0.8, "verdict": "keep",
})
items.append(drop_item("26_d795b08f.jpg", "可替代"))          # 像素 wink，同质化
# 27 安静坐群里背影 —— P5 观察面出口
items.append({
    "file": "27_3d94da5f.jpg",
    "desc": "一个人安静坐群里当背景板，潜水不冒泡时发",
    "category": "P5",
    "tags": ["潜水", "安静", "旁观", "背景板"],
    "symbol": "neutral", "intensity": 2, "mood": "平静",
    "personas": P(0.2, 0.15, 0.45, 0.15, 0.78),
    "negatives": [], "confidence": 0.75, "verdict": "keep",
})
items.append(drop_item("28_78f40f18.jpg", "可替代"))          # 问号脸，海量同款
items.append(drop_item("29_fb6d0120.jpg", "可替代"))          # 不解剪影，与 28 同功能
# 30 托腮注视 —— 在听，P1 边缘
items.append({
    "file": "30_ff0a54e1.jpg",
    "desc": "手托腮安静盯着你看，认真听对方说话时发",
    "category": "P1",
    "tags": ["在听", "注视", "托腮", "认真"],
    "symbol": "regress", "intensity": 2, "mood": "平静",
    "personas": P(0.5, 0.3, 0.2, 0.25, 0.45),
    "negatives": [], "confidence": 0.35, "verdict": "unsure",
})

now = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%dT%H:%M:%S+08:00")
doc = {
    "part": PART,
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": now,
    "items": items,
}

# 原子写入：tmp -> 校验 -> rename
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(TARGET), suffix=".tmp")
with os.fdopen(fd, "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
    f.write("\n")
with open(tmp, encoding="utf-8") as f:
    json.load(f)  # 校验可解析
os.replace(tmp, TARGET)

# 统计
from collections import Counter
vc = Counter(i["verdict"] for i in items)
cc = Counter(i["category"] for i in items if i["verdict"] != "drop")
n = len(items)
print("total", n)
print("keep", vc["keep"], "%.0f%%" % (100.0 * vc["keep"] / n))
print("unsure", vc["unsure"], "%.0f%%" % (100.0 * vc["unsure"] / n))
print("drop", vc["drop"], "%.0f%%" % (100.0 * vc["drop"] / n))
print("cats", dict(sorted(cc.items())))
print("written", TARGET)
