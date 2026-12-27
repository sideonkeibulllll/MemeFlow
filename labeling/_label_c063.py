# -*- coding: utf-8 -*-
"""partC063 标注写回：整份覆写 labels.json，先写 tmp 再 rename（原子写入）。"""
import json, os

PART_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Emoji", "partC063")

def P(p1, p2, p3, p4, p5):
    return {"P1": p1, "P2": p2, "P3": p3, "P4": p4, "P5": p5}

Z = P(0, 0, 0, 0, 0)

# (file, desc, category, tags, symbol, intensity, mood, personas, negatives, confidence, verdict)
ITEMS = [
    # ---- drop：替代问淘汰（网络常见模板/同族已有更好/同姿势低清版）----
    ("01_59ebde59.jpg", "", "", [], "", 0, "", Z, ["可替代"], 0.8, "drop"),
    ("02_794f6f1a.png", "", "", [], "", 0, "", Z, ["可替代"], 0.8, "drop"),
    # ---- keep ----
    ("03_1bdccc7d.gif",
     "委屈撒娇的时候发，小孩呜呜哭，比真说难过省事",
     "P1", ["撒娇", "委屈", "假哭", "求安慰"], "regress", 2, "委屈",
     P(0.7, 0.2, 0.35, 0.25, 0.15), [], 0.35, "unsure"),
    ("04_0116e99f.jpg",
     "饭点喊饿专用，大嘴一个饿字，约饭气氛拉满",
     "P2", ["饿", "约饭", "干饭", "饭点"], "rift", 2, "兴奋",
     P(0.3, 0.65, 0.1, 0.15, 0.2), [], 0.35, "unsure"),
    ("05_40ada4c6.jpg",
     "不想听唠叨的时候发，捂耳朵装听不见，软软地堵回去",
     "P3", ["逃避", "装听不见", "不想听", "屏蔽"], "regress", 2, "逃避",
     P(0.2, 0.15, 0.6, 0.55, 0.15), [], 0.38, "unsure"),
    ("06_ccbfabfb.png",
     "求人答应的时候发，双手合十好不好，硬的心也软一半",
     "P1", ["请求", "撒娇", "答应我", "求人"], "regress", 2, "撒娇",
     P(0.7, 0.45, 0.1, 0.3, 0.15), [], 0.35, "unsure"),
    ("07_c0acf9e8.jpg", "", "", [], "", 0, "", Z, ["可替代"], 0.8, "drop"),
    ("08_e1f56bea.jpg",
     "不想做选择的时候发，摊手说随便，摆烂摆得明明白白",
     "P3", ["摆烂", "随便", "无所谓", "不选"], "regress", 2, "摆烂",
     P(0.2, 0.2, 0.65, 0.3, 0.2), [], 0.35, "unsure"),
    ("09_0fb97472.jpg", "", "", [], "", 0, "", Z, ["可替代"], 0.8, "drop"),
    ("10_a628aeb9.jpg",
     "晚上道晚安的时候发，小猪帽猫眯眼笑，比打字说晚安更暖",
     "P1", ["晚安", "道晚安", "睡前", "收尾"], "regress", 2, "温柔",
     P(0.7, 0.15, 0.25, 0.2, 0.45), [], 0.35, "unsure"),
    ("11_927727fb.png", "", "", [], "", 0, "", Z, ["可替代"], 0.8, "drop"),
    ("12_eccf77f8.jpg", "", "", [], "", 0, "", Z, ["可替代"], 0.85, "drop"),
    ("13_bc2cb603.jpg",
     "夸对方办事地道的时候发，竖大拇指说讲究，捧场不尴尬",
     "P2", ["捧场", "称赞", "讲究", "夸人"], "rift", 2, "捧场",
     P(0.35, 0.6, 0.1, 0.25, 0.3), [], 0.35, "unsure"),
    ("14_2a2ca604.jpg",
     "认真道谢的时候发，小狗捧心比干说两声谢谢更软",
     "P1", ["道谢", "感谢", "谢谢", "正式"], "regress", 1, "感激",
     P(0.6, 0.25, 0.15, 0.25, 0.4), [], 0.38, "unsure"),
    ("15_9741083b.png", "", "", [], "", 0, "", Z, ["可替代"], 0.8, "drop"),
    ("16_2c4892a6.jpg",
     "撑不下去开玩笑告退时发，上吊熊把丧话说成梗，退场不沉重",
     "P3", ["退场", "下线", "告辞", "撑不住"], "rift", 2, "荒诞",
     P(0.15, 0.2, 0.75, 0.25, 0.4), [], 0.75, "keep"),
    ("17_2525c2d0.png",
     "对方喊你的时候发，团子坐着说在呀，回应得快又软",
     "P1", ["秒回", "在吗", "回应", "报到"], "regress", 1, "乖巧",
     P(0.6, 0.2, 0.45, 0.25, 0.2), [], 0.35, "unsure"),
    ("18_85d938f5.png", "", "", [], "", 0, "", Z, ["可替代"], 0.8, "drop"),
    ("19_e422beab.jpg", "", "", [], "", 0, "", Z, ["可替代"], 0.8, "drop"),
    ("20_f48beddc.jpg", "", "", [], "", 0, "", Z, ["可替代"], 0.8, "drop"),
    ("21_bb1a6670.gif",
     "撒娇求摸的时候发，猫猫蹭蹭嗷呜叫，软到对方没法拒绝",
     "P1", ["撒娇", "求蹭", "软萌", "亲密"], "regress", 2, "撒娇",
     P(0.7, 0.2, 0.3, 0.2, 0.15), [], 0.35, "unsure"),
    ("22_103da934.jpg", "", "", [], "", 0, "", Z, ["可替代"], 0.8, "drop"),
    ("23_e96abcb1.jpg",
     "发现对方细节的时候发，一句哦~看破不说破，留半句",
     "P5", ["看破", "细节", "磕到", "留半句"], "rift", 2, "看破",
     P(0.25, 0.35, 0.2, 0.25, 0.7), [], 0.35, "unsure"),
    ("24_4df55491.jpg", "", "", [], "", 0, "", Z, ["可替代"], 0.8, "drop"),
    ("25_397fc4b4.jpg",
     "看到迷惑内容的时候发，少女脸配什么玩意，嫌弃得刚刚好",
     "P2", ["吐槽", "嫌弃", "迷惑", "无语"], "rift", 2, "嫌弃",
     P(0.5, 0.6, 0.1, 0.3, 0.25), [], 0.35, "unsure"),
    ("26_4b5ce3ff.jpg",
     "中午打招呼的时候发，捏脸猫说午好，问候带点小主动",
     "P1", ["午安", "问候", "中午", "打招呼"], "regress", 1, "温暖",
     P(0.6, 0.2, 0.2, 0.2, 0.4), [], 0.38, "unsure"),
    ("27_a879c915.jpg",
     "被气到又不想真发火时发，怒熊一句我操，火发得收得住",
     "P1", ["破防", "气急", "炸毛", "收住"], "softdef", 2, "炸毛",
     P(0.75, 0.2, 0.1, 0.4, 0.25), [], 0.7, "keep"),
    ("28_74877c36.jpg",
     "忙完回来报到的时候发，狗子说我回来了，回归得不尴尬",
     "P1", ["回归", "报到", "回来了", "打招呼"], "regress", 2, "回归",
     P(0.65, 0.2, 0.55, 0.2, 0.25), [], 0.35, "unsure"),
    ("29_01dd9799.jpg", "", "", [], "", 0, "", Z, ["可替代"], 0.8, "drop"),
    ("30_4f84a143.jpg",
     "不想回消息的时候发，兔子趴着说不不在，装死理直气壮",
     "P3", ["装死", "不在", "逃避", "已读不回"], "regress", 2, "装死",
     P(0.2, 0.15, 0.7, 0.3, 0.15), [], 0.35, "unsure"),
]

# 自检
keep = [i for i in ITEMS if i[10] == "keep"]
drops = [i for i in ITEMS if i[10] == "drop"]
assert len(ITEMS) == 30, len(ITEMS)
assert len(drops) >= 9, "drop < 30%%: %d" % len(drops)
for it in ITEMS:
    pers = it[7]
    over08 = [k for k, v in pers.items() if v >= 0.8]
    assert len(over08) <= 2, it[0]
    if it[10] == "keep":
        assert max(pers.values()) >= 0.75, it[0]
        assert it[2] in ("P1", "P2", "P3", "P4", "P5"), it[0]
        assert it[1] and len(it[1]) <= 40, it[0]
        assert 2 <= len(it[3]) <= 5, it[0]
    if it[10] == "unsure":
        assert it[9] < 0.4, ("unsure confidence must be <0.4", it[0], it[9])
        hi = max(pers.values())
        assert 0.6 <= hi < 0.75, it[0]
    if it[10] == "drop":
        assert it[8] and it[8][0] in ("无场景", "可替代", "太吵") or it[10] != "drop"
print("keep %d / drop %d (%.0f%%)" % (len(keep), len(drops), 100.0 * len(drops) / 30))

data = {
    "part": "partC063",
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": "2026-10-19T00:11:53+08:00",
    "items": [
        {
            "file": f,
            "desc": desc,
            "category": cat,
            "tags": tags,
            "symbol": sym,
            "intensity": inten,
            "mood": mood,
            "personas": pers,
            "negatives": negs,
            "confidence": conf,
            "verdict": verdict,
        }
        for (f, desc, cat, tags, sym, inten, mood, pers, negs, conf, verdict) in ITEMS
    ],
}

tmp = os.path.join(PART_DIR, "labels.json.tmp")
out = os.path.join(PART_DIR, "labels.json")
with open(tmp, "w", encoding="utf-8") as fp:
    json.dump(data, fp, ensure_ascii=False, indent=2)
with open(tmp, "r", encoding="utf-8") as fp:
    json.load(fp)  # 验证可解析
os.replace(tmp, out)
with open(out, "r", encoding="utf-8") as fp:
    back = json.load(fp)
assert back["status"] == "done" and len(back["items"]) == 30
print("written & verified:", out)

# 统计
from collections import Counter
c = Counter(i["category"] for i in back["items"] if i["verdict"] in ("keep", "unsure"))
print("category counts:", dict(sorted(c.items())))
