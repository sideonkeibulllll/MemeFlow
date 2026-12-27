# -*- coding: utf-8 -*-
"""partC055 标注写回：先写 .tmp，JSON.parse 验证通过后 rename 覆盖。"""
import json, os, sys

PART_DIR = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partC055"
TARGET = os.path.join(PART_DIR, "labels.json")
TMP = TARGET + ".tmp"

ZERO = {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0}

def drop(file, reason, conf):
    return {
        "file": file, "desc": "", "category": "", "tags": [],
        "symbol": "", "intensity": 0, "mood": "",
        "personas": dict(ZERO), "negatives": [reason],
        "confidence": conf, "verdict": "drop",
    }

def item(file, desc, category, tags, symbol, intensity, mood, personas, negatives, conf, verdict):
    return {
        "file": file, "desc": desc, "category": category, "tags": tags,
        "symbol": symbol, "intensity": intensity, "mood": mood,
        "personas": personas, "negatives": negatives,
        "confidence": conf, "verdict": verdict,
    }

items = [
    # 01 白猫张嘴「嗷～」打哈欠 → P3 低耗
    item("01_1112551f.jpg", "打哈欠的猫，犯困或者不想说话的时候发", "P3",
         ["犯困", "打哈欠", "回应"], "regress", 2, "低耗",
         {"P1": 0.5, "P2": 0.2, "P3": 0.75, "P4": 0.2, "P5": 0.2}, [], 0.85, "keep"),
    # 02 橘猫被抱「喵！」→ 可替代
    drop("02_f9566e9c.jpg", "可替代", 0.75),
    # 03 元旦快乐艺术字 → 节日图同质化，无主场
    drop("03_1610003f.gif", "可替代", 0.7),
    # 04 简笔画小猫举鱼「啦啦啦啦啦」→ P2 开心分享
    item("04_0b55d9f4.jpg", "开心到转圈，馋了或者有好事的时候发", "P2",
         ["开心", "分享", "庆祝"], "regress", 2, "兴奋",
         {"P1": 0.5, "P2": 0.7, "P3": 0.2, "P4": 0.2, "P5": 0.3}, [], 0.4, "unsure"),
    # 05 初音大哭 → 索取情绪，同类多
    drop("05_e8760363.gif", "可替代", 0.75),
    # 06 动画老头「个小细节」→ 梗图场景弱
    drop("06_71dda1ae.jpg", "可替代", 0.7),
    # 07 晚安 GIF → 中老年风格同质化
    drop("07_b30f9424.gif", "可替代", 0.75),
    # 08 粉毛探头「有意思捏～」→ P2 主动搭话
    item("08_91e8ef48.jpg", "探头搭话，刷到好玩的想分享的时候发", "P2",
         ["凑热闹", "搭话", "感兴趣"], "regress", 2, "兴奋",
         {"P1": 0.5, "P2": 0.75, "P3": 0.2, "P4": 0.2, "P5": 0.3}, [], 0.85, "keep"),
    # 09 卡通猫「嗯」→ 同意类图极多
    drop("09_a054b82d.gif", "可替代", 0.75),
    # 10 小狗歪头「咋了？」→ P1 关心询问
    item("10_c0231cf0.gif", "歪头问咋了，对方话说一半的时候发", "P1",
         ["关心", "询问", "歪头"], "regress", 2, "关心",
         {"P1": 0.6, "P2": 0.4, "P3": 0.2, "P4": 0.2, "P5": 0.3}, [], 0.4, "unsure"),
    # 11 Q版女孩「嘻嘻」→ P2 窃喜
    item("11_4c888727.jpg", "捂着嘴偷笑，偷着乐的时候发", "P2",
         ["窃喜", "偷笑", "开心"], "regress", 2, "窃喜",
         {"P1": 0.5, "P2": 0.65, "P3": 0.2, "P4": 0.2, "P5": 0.3}, [], 0.4, "unsure"),
    # 12 猫猫被窝探头「嗯嗯」→ P3 缩起来
    item("12_896e514e.jpg", "从被窝探头，不想动的时候发", "P3",
         ["不想动", "被窝", "缩起来"], "regress", 2, "低耗",
         {"P1": 0.5, "P2": 0.2, "P3": 0.75, "P4": 0.2, "P5": 0.2}, [], 0.85, "keep"),
    # 13 猫猫跑来「我来啦我来啦」→ P1 主动热情
    item("13_312f907a.gif", "跑过来说我来啦，主动找对方的时候发", "P1",
         ["主动", "赴约", "热情"], "regress", 3, "热情",
         {"P1": 0.8, "P2": 0.5, "P3": 0.1, "P4": 0.1, "P5": 0.3}, [], 0.9, "keep"),
    # 14 熊猫头「呜呜呜 淦」→ 破防图同质化
    drop("14_3d5562ea.jpg", "可替代", 0.75),
    # 15 粉发挥手 → P1 打招呼道别
    item("15_90a98cb8.gif", "笑着挥手，打招呼或者道别的时候发", "P1",
         ["打招呼", "道别", "挥手"], "regress", 1, "平静",
         {"P1": 0.6, "P2": 0.45, "P3": 0.1, "P4": 0.1, "P5": 0.3}, [], 0.4, "unsure"),
    # 16 小女孩「怎么个事？」→ P2 疑惑看热闹
    item("16_df616def.jpg", "歪头问怎么个事，看不懂操作的时候发", "P2",
         ["疑惑", "看热闹", "询问"], "regress", 2, "疑惑",
         {"P1": 0.4, "P2": 0.6, "P3": 0.15, "P4": 0.1, "P5": 0.45}, [], 0.4, "unsure"),
    # 17 明星男「无语」→ 无语图无增量
    drop("17_d8b4f772.jpg", "可替代", 0.8),
    # 18 面罩猫「可以吗」→ P1 试探询问
    item("18_8c6498ea.png", "蒙面问可以吗，试探着征求同意的时候发", "P1",
         ["询问", "试探", "征求同意"], "rift", 2, "试探",
         {"P1": 0.6, "P2": 0.45, "P3": 0.1, "P4": 0.15, "P5": 0.3}, [], 0.4, "unsure"),
    # 19 小埋蜷缩「晚安咯」→ P3 低耗归期
    item("19_5c29907d.gif", "缩成一团说晚安，撑不住去睡觉的时候发", "P3",
         ["晚安", "睡觉", "缩起来"], "regress", 2, "低耗",
         {"P1": 0.4, "P2": 0.1, "P3": 0.8, "P4": 0.2, "P5": 0.2}, [], 0.9, "keep"),
    # 20 动漫女孩「上号了！」→ P2 兴奋召集
    item("20_489217f2.gif", "激动喊上号了，想拉人打游戏的时候发", "P2",
         ["开黑", "游戏", "召集"], "regress", 2, "兴奋",
         {"P1": 0.5, "P2": 0.75, "P3": 0.1, "P4": 0.1, "P5": 0.3}, [], 0.85, "keep"),
    # 21 初音「为什么要这样对我！！」→ 崩溃梗同质化
    drop("21_d1a04714.png", "可替代", 0.75),
    # 22 猫「啊」大叫 → 大叫图同质化
    drop("22_fc90542e.jpg", "可替代", 0.75),
    # 23 白猫委屈流泪 → P3 脆弱可见
    item("23_c2dcbd63.jpg", "小猫委屈流泪，被凶了的时候发", "P3",
         ["委屈", "可怜", "求安慰"], "regress", 2, "委屈",
         {"P1": 0.4, "P2": 0.2, "P3": 0.65, "P4": 0.3, "P5": 0.2}, [], 0.4, "unsure"),
    # 24 动漫女孩握拳「嗯啊」→ P2 打气
    item("24_23f4001f.gif", "握拳嗯啊一声，给自己打气的时候发", "P2",
         ["加油", "打气", "肯定"], "regress", 2, "振奋",
         {"P1": 0.55, "P2": 0.6, "P3": 0.1, "P4": 0.15, "P5": 0.3}, [], 0.4, "unsure"),
    # 25 简笔画哭眼 → 太单薄无场景
    drop("25_22ae3b5d.gif", "无场景", 0.7),
    # 26 小猫「好的」→ P1 乖巧答应
    item("26_13c88c85.gif", "小猫笑着说好的，乖巧答应的时候发", "P1",
         ["答应", "乖巧", "同意"], "regress", 2, "乖巧",
         {"P1": 0.65, "P2": 0.4, "P3": 0.25, "P4": 0.2, "P5": 0.2}, [], 0.4, "unsure"),
    # 27 灯笼「安」→ 祝福图同质化
    drop("27_d967f7c7.gif", "可替代", 0.75),
    # 28 小熊「对！没错！」→ P2 力挺附和
    item("28_51f0f9a3.gif", "抱臂说对没错，力挺对方的时候发", "P2",
         ["赞同", "力挺", "附和"], "regress", 2, "兴奋",
         {"P1": 0.5, "P2": 0.75, "P3": 0.1, "P4": 0.2, "P5": 0.3}, [], 0.85, "keep"),
    # 29 明星女回头 → 惊艳场景泛，无增量
    drop("29_bcb9ef52.gif", "可替代", 0.75),
    # 30 柴犬「好梦」→ P3 缩起来道晚安
    item("30_552f7a88.png", "裹着被子说好梦，去睡觉的时候发", "P3",
         ["晚安", "好梦", "睡觉"], "regress", 2, "低耗",
         {"P1": 0.4, "P2": 0.1, "P3": 0.75, "P4": 0.2, "P5": 0.2}, [], 0.85, "keep"),
]

# ---- 自检 ----
assert len(items) == 30, "item count != 30"
keep = [i for i in items if i["verdict"] == "keep"]
unsure = [i for i in items if i["verdict"] == "unsure"]
drops = [i for i in items if i["verdict"] == "drop"]
assert len(drops) >= 9, "drop < 30%%: %d" % len(drops)
for i in keep:
    hi = max(i["personas"].values())
    assert hi >= 0.75, "%s keep but max %.2f" % (i["file"], hi)
    assert sum(1 for v in i["personas"].values() if v >= 0.8) <= 2, "%s >2 personas >=0.8" % i["file"]
    assert i["category"], "%s keep without category" % i["file"]
    assert len(i["desc"]) <= 40, "%s desc too long" % i["file"]
    assert set(i["personas"].keys()) == {"P1", "P2", "P3", "P4", "P5"}
    top = max(i["personas"], key=i["personas"].get)
    assert i["category"] == top, "%s category %s != top %s" % (i["file"], i["category"], top)
for i in unsure:
    assert 0.6 <= max(i["personas"].values()) <= 0.74, "%s unsure out of band" % i["file"]
    assert i["confidence"] < 0.5
for i in drops:
    assert i["negatives"], "%s drop without negatives" % i["file"]

out = {
    "part": "partC055",
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": "2026-10-18T23:29:25+08:00",
    "items": items,
}

# ---- 原子写 ----
with open(TMP, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
with open(TMP, "r", encoding="utf-8") as f:
    json.load(f)  # 验证可解析
os.replace(TMP, TARGET)

# ---- 报告 ----
cats = {}
for i in keep + unsure:
    cats[i["category"]] = cats.get(i["category"], 0) + 1
print("partC055 | 30 张 | keep %d (%.0f%%) / unsure %d (%.0f%%) / drop %d (%.0f%%) | P1 %d, P2 %d, P3 %d, P4 %d, P5 %d" % (
    len(keep), len(keep) / 30 * 100,
    len(unsure), len(unsure) / 30 * 100,
    len(drops), len(drops) / 30 * 100,
    cats.get("P1", 0), cats.get("P2", 0), cats.get("P3", 0),
    cats.get("P4", 0), cats.get("P5", 0)))
print("WRITE_OK")
