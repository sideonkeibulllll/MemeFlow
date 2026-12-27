# -*- coding: utf-8 -*-
"""partC040 打标：内嵌全部判定 -> 断言自检 -> labels.json.tmp -> os.replace 原子覆写 -> 重读 parse。
判重已跑（_dedup_part.py）：分区内无重复组。
"""
import os, json, sys
from datetime import datetime, timezone, timedelta

PART = "partC040"
LABELS = os.path.join("Emoji", PART, "labels.json")

def P(p1, p2, p3, p4, p5):
    return {"P1": p1, "P2": p2, "P3": p3, "P4": p4, "P5": p5}

DROP_FIELDS = {"desc": "", "category": "", "tags": [], "symbol": "",
               "intensity": 0, "mood": "",
               "personas": P(0, 0, 0, 0, 0)}

# (file, verdict, negatives, category, symbol, intensity, mood, personas, desc, tags, confidence)
ITEMS = [
    # 01 熊猫头指脸"立马要你了"：Generic 威胁梗，无此人设对话场景，同类回怼图库内已有更好 -> drop
    ("01_4653352b.jpg", "drop", ["可替代"]),
    # 02 纯文字"喵。"：纯文字 logo，装饰性，无增量（喵族由 03/28 覆盖）-> drop
    ("02_0ec5aa6f.jpg", "drop", ["可替代"]),
    # 03 毛绒喵脸"喵。"：软应答，可爱但增量有限
    ("03_1995d565.jpg", "unsure", [], "P1", "regress", 1, "软",
     P(0.68, 0.3, 0.35, 0.1, 0.2), "软软应一声喵，不想多话时发这个", ["应答", "卖萌", "喵"], 0.38),
    # 04 真猪瘫倒地拍：真实动物照片非萌系符号，躺平族已被更好图覆盖 -> drop
    ("04_bced4328.jpg", "drop", ["可替代"]),
    # 05 小孩抱玩偶睡着"我/你/困/晚安"：晚上收尾道晚安，幼态退行
    ("05_0cd34b3a.jpg", "keep", [], "P1", "regress", 2, "犯困",
     P(0.75, 0.35, 0.55, 0.2, 0.25), "抱着玩偶睡倒，晚上到点说晚安时发", ["晚安", "犯困", "收尾"], 0.75),
    # 06 萨摩耶裹菜叶"嗯"：轻松认同，可爱但应答族已覆盖 -> unsure
    ("06_8a078d09.jpg", "unsure", [], "P1", "regress", 1, "软",
     P(0.7, 0.35, 0.3, 0.1, 0.2), "狗子裹菜叶嗯一声，轻松认同时发", ["应答", "认同", "可爱"], 0.38),
    # 07 墨镜熊猫"有趣"：死佬反讽看戏，P5 观察面但同族已有同功能 -> unsure
    ("07_40109ece.gif", "unsure", [], "P5", "rift", 2, "冷淡",
     P(0.3, 0.25, 0.2, 0.3, 0.7), "墨镜一戴说有趣，懒得接话时发", ["冷淡", "看破", "讽刺"], 0.38),
    # 08 线条小狗"是嘎!"：极简线条狗，无增量 -> drop
    ("08_815510eb.jpg", "drop", ["可替代"]),
    # 09 打鼓小女孩"元旦快乐"：节日广播贺卡，非对话场景 -> drop
    ("09_dae823f1.gif", "drop", ["无场景"]),
    # 10 鸭子"啧啧啧"：围观惊叹，P5 观察面看戏出口
    ("10_85059f48.png", "keep", [], "P5", "rift", 2, "看戏",
     P(0.3, 0.35, 0.2, 0.25, 0.75), "围观惊人发言，啧啧啧一声不表态", ["看戏", "围观", "惊叹"], 0.75),
    # 11 鸭子"噢噢。"：同鸭族软应答，与 03/06/15 应答族重叠 -> drop
    ("11_e4173964.jpg", "drop", ["可替代"]),
    # 12 鸭子"布吉岛啊"：谐音烂梗（与 partC030 26 同判低智烂梗）-> drop
    ("12_1c965b1a.png", "drop", ["低智烂梗"]),
    # 13 倒立猫"?"：疑惑猫饱和族 -> drop
    ("13_32f6ebab.gif", "drop", ["可替代"]),
    # 14 小猫毛巾奶瓶"qwq"：委屈卖萌，傲娇式撒娇
    ("14_ad5a650b.jpg", "keep", [], "P1", "regress", 2, "委屈",
     P(0.75, 0.3, 0.5, 0.2, 0.25), "小猫裹毛巾喝奶，委屈卖萌求安慰时发", ["委屈", "卖萌", "求安慰"], 0.75),
    # 15 橘猫星星眼"好的嘞"：愉快答应邀约，P2 场景性兴奋
    ("15_5bba183b.png", "keep", [], "P2", "regress", 2, "期待",
     P(0.6, 0.76, 0.15, 0.1, 0.2), "对方一约就星星眼，好的嘞愉快答应", ["答应", "邀约", "开心"], 0.75),
    # 16 动漫女孩"????"：问号震惊饱和族 -> drop
    ("16_ddafed9b.gif", "drop", ["可替代"]),
    # 17 黄猫"牛休?"：手写体文字认不清，无明确对话场景 -> drop
    ("17_8539f73e.gif", "drop", ["无场景"]),
    # 18 红底"我黑化了(ಥ_ಥ)"：嘴硬狠话实为撒娇，但发疯文字梗同族多 -> unsure
    ("18_c86d2739.gif", "unsure", [], "P1", "rift", 2, "炸毛",
     P(0.68, 0.3, 0.2, 0.35, 0.3), "嘴硬黑化放狠话，其实在撒娇时发", ["黑化", "嘴硬", "炸毛"], 0.35),
    # 19 小人"是的，没错"：尴尬认账，generic 梗 -> drop
    ("19_20e8de82.gif", "drop", ["可替代"]),
    # 20 小女孩"中午好啊"：时段广播问候，开场族已覆盖 -> drop
    ("20_2ab60f07.gif", "drop", ["可替代"]),
    # 21 文字"说什么呢？我一个字也听不懂！"：装傻跳过尴尬，圈层梗但有用 -> unsure
    ("21_f767a44d.jpg", "unsure", [], "P1", "rift", 2, "装傻",
     P(0.65, 0.3, 0.2, 0.3, 0.35), "尴尬话题不想接，装听不懂跳过", ["装傻", "跳过", "尴尬"], 0.35),
    # 22 小女孩"哎~没救了没救了"：无奈看戏，小孩脸有记忆点 -> unsure
    ("22_faa09240.gif", "unsure", [], "P5", "rift", 2, "无奈",
     P(0.35, 0.3, 0.25, 0.2, 0.7), "小孩摇头叹没救了，无奈看戏时发", ["无奈", "看戏", "感慨"], 0.38),
    # 23 模糊人脸"QAQ"：哭脸饱和族且画质糊 -> drop
    ("23_c57d5aa5.jpg", "drop", ["可替代"]),
    # 24 领结猫"吃什么"：饭点邀人，具体小计划开场
    ("24_7dfd0272.png", "keep", [], "P2", "neutral", 2, "期待",
     P(0.55, 0.75, 0.2, 0.1, 0.25), "到饭点想问吃什么，用这只猫开头邀人", ["约饭", "吃什么", "开场"], 0.7),
    # 25 两小人"别叨叨了 赶紧的!"：催/打断，吵闹且催族已有更好 -> drop
    ("25_93885ab5.jpg", "drop", ["可替代"]),
    # 26 云朵睡觉"好梦~"：互道晚安，温柔收尾
    ("26_9a2f7389.gif", "keep", [], "P1", "regress", 2, "温柔",
     P(0.78, 0.4, 0.4, 0.15, 0.3), "云上睡小人，互道晚安时说句好梦", ["晚安", "好梦", "睡前"], 0.8),
    # 27 圆脸"真...真的吗"：震惊求证，圈层梗 -> unsure
    ("27_1c389324.gif", "unsure", [], "P2", "rift", 2, "震惊",
     P(0.4, 0.68, 0.2, 0.15, 0.4), "震惊求证脸，听到意外消息时发", ["求证", "震惊", "惊讶"], 0.38),
    # 28 简笔猫"喵~"：喵族最简版，被 03/06 覆盖 -> drop
    ("28_33b44e32.jpg", "drop", ["可替代"]),
    # 29 小猪"拜拜"：挥手告别，日常退场
    ("29_0949f810.gif", "keep", [], "P1", "regress", 2, "愉快",
     P(0.75, 0.45, 0.35, 0.2, 0.25), "小猪挥手拜拜，日常退场说再见时发", ["拜拜", "退场", "再见"], 0.75),
    # 30 猫"嗷呜~"：打哈欠没电，P3 主动暴露低电量
    ("30_feb7794a.jpg", "keep", [], "P3", "regress", 2, "低耗",
     P(0.4, 0.25, 0.78, 0.2, 0.15), "猫猫打哈欠，自己也没电了的时候发", ["犯困", "打哈欠", "没电"], 0.8),
]

VALID_SYMBOL = {"regress", "rift", "softdef", "neutral", "negative"}
VALID_CAT = {"P1", "P2", "P3", "P4", "P5"}

def build_items():
    out = []
    for t in ITEMS:
        file = t[0]
        verdict = t[1]
        if verdict == "drop":
            it = {"file": file}
            it.update(DROP_FIELDS)
            it["negatives"] = t[2]
            it["confidence"] = 0.8
            it["verdict"] = "drop"
        else:
            _, _, neg, cat, sym, inten, mood, pers, desc, tags, conf = t
            it = {"file": file, "desc": desc, "category": cat, "tags": tags,
                  "symbol": sym, "intensity": inten, "mood": mood,
                  "personas": pers, "negatives": neg, "confidence": conf,
                  "verdict": verdict}
        out.append(it)
    return out

def self_check(items):
    errs = []
    assert len(items) == 30, "not 30 items"
    for it in items:
        f = it["file"]
        p = it["personas"]
        if set(p.keys()) != {"P1", "P2", "P3", "P4", "P5"}:
            errs.append(f + ": personas keys")
        if sum(1 for v in p.values() if v >= 0.8) > 2:
            errs.append(f + ": >2 P>=0.8")
        if it["verdict"] == "keep":
            if max(p.values()) < 0.75:
                errs.append(f + ": keep but max<0.75")
            if it["category"] not in VALID_CAT:
                errs.append(f + ": bad category")
            if max(p, key=p.get) != it["category"]:
                errs.append(f + ": category != argmax")
            if it["symbol"] not in VALID_SYMBOL:
                errs.append(f + ": bad symbol")
            if not (1 <= it["intensity"] <= 3):
                errs.append(f + ": bad intensity")
            if len(it["desc"]) > 40:
                errs.append(f + ": desc>40")
            if not (2 <= len(it["tags"]) <= 5):
                errs.append(f + ": tags count")
        elif it["verdict"] == "unsure":
            mx = max(p.values())
            if not (0.6 <= mx <= 0.74):
                errs.append(f + ": unsure score band %s" % mx)
            if it["confidence"] >= 0.4:
                errs.append(f + ": unsure confidence>=0.4")
            if it["category"] not in VALID_CAT:
                errs.append(f + ": bad category")
            if max(p, key=p.get) != it["category"]:
                errs.append(f + ": category != argmax")
            if len(it["desc"]) > 40:
                errs.append(f + ": desc>40")
            if not (2 <= len(it["tags"]) <= 5):
                errs.append(f + ": tags count")
        elif it["verdict"] == "drop":
            if not it["negatives"]:
                errs.append(f + ": drop without negatives")
            if any(v > 0 for v in p.values()):
                errs.append(f + ": drop but scores>0")
            if it["desc"] or it["category"] or it["tags"] or it["symbol"] or it["intensity"] or it["mood"]:
                errs.append(f + ": drop with extra fields")
        else:
            errs.append(f + ": bad verdict")
    n = len(items)
    nd = sum(1 for i in items if i["verdict"] == "drop")
    if nd / n < 0.30:
        errs.append("drop ratio %.1f%% < 30%%" % (nd / n * 100))
    return errs, nd

def main():
    items = build_items()
    errs, nd = self_check(items)
    if errs:
        print("SELF_CHECK_FAILED:")
        for e in errs:
            print(" -", e)
        sys.exit(1)

    old = json.load(open(LABELS, encoding="utf-8"))
    doc = {
        "part": old["part"],
        "batch": old.get("batch", "2026-10-17"),
        "task": old.get("task", "label"),
        "status": "done",
        "finished_at": datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"),
        "items": items,
    }
    tmp = LABELS + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fp:
        json.dump(doc, fp, ensure_ascii=False, indent=2)
    # 原子覆写前再 parse 一次
    json.load(open(tmp, encoding="utf-8"))
    os.replace(tmp, LABELS)
    # 重读确认
    chk = json.load(open(LABELS, encoding="utf-8"))
    assert chk["status"] == "done" and len(chk["items"]) == 30
    assert all(i["verdict"] for i in chk["items"])

    nk = sum(1 for i in items if i["verdict"] == "keep")
    nu = sum(1 for i in items if i["verdict"] == "unsure")
    cats = {}
    for i in items:
        if i["verdict"] != "drop":
            cats[i["category"]] = cats.get(i["category"], 0) + 1
    print("partC040 | 30 张 | keep %d (%d%%) / unsure %d (%d%%) / drop %d (%d%%) | %s" % (
        nk, round(nk / 30 * 100), nu, round(nu / 30 * 100), nd, round(nd / 30 * 100),
        ", ".join("%s %d" % (k, cats.get(k, 0)) for k in ["P1", "P2", "P3", "P4", "P5"])))
    print("written:", LABELS)

if __name__ == "__main__":
    main()
