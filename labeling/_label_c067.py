# -*- coding: utf-8 -*-
"""Write partC067 labels.json atomically + run section-8 self-check."""
import os, json, sys

PART = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partC067"
LABELS = os.path.join(PART, "labels.json")
TMP = LABELS + ".tmp"
FINISHED_AT = "2026-10-19T00:11:30+08:00"

def drop(file, negatives, conf=0.85):
    return {
        "file": file, "desc": "", "category": "", "tags": [],
        "symbol": "", "intensity": 0, "mood": "",
        "personas": {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0},
        "negatives": negatives, "confidence": conf, "verdict": "drop",
    }

def item(file, desc, category, tags, symbol, intensity, mood, personas, conf, verdict):
    return {
        "file": file, "desc": desc, "category": category, "tags": tags,
        "symbol": symbol, "intensity": intensity, "mood": mood,
        "personas": personas, "negatives": [], "confidence": conf, "verdict": verdict,
    }

items = [
    # 01 黑白口罩照「已黑化 勿扰」- 圈层黑话式社交关机，P3 主场
    item("01_b220517f.jpg", "不想回消息的时候发，用玩笑方式宣布生人勿扰", "P3",
         ["勿扰", "想静静", "不想说话", "社恐"], "rift", 2, "低耗",
         {"P1": 0.5, "P2": 0.15, "P3": 0.75, "P4": 0.55, "P5": 0.1}, 0.75, "keep"),
    # 02 崩坏哭泣「大声哭闹」- 纯噪音索取，太吵
    drop("02_a75a4979.gif", ["太吵"]),
    # 03 长颈鹿歪头「好吗？」- 萌系征求同意，P1 低门槛邀约
    item("03_511d1368.png", "想让对方答应点什么的时候发，歪头杀征求同意", "P1",
         ["撒娇", "征求同意", "歪头", "萌"], "regress", 2, "软萌",
         {"P1": 0.75, "P2": 0.3, "P3": 0.4, "P4": 0.2, "P5": 0.2}, 0.8, "keep"),
    # 04 小狗「无语」- 通用无语图，无增量
    drop("04_22808b32.jpg", ["可替代"]),
    # 05 熊猫头「带不动」- 游戏梗图，无人格主场
    drop("05_c6533caa.jpg", ["可替代"]),
    # 06 卡通「错过一个亿」- 通用夸张梗图，无人格主场
    drop("06_69a195d1.gif", ["可替代"]),
    # 07 团子「元旦快乐」- 节日群发限定，无人格主场
    drop("07_d0162fb1.gif", ["可替代"]),
    # 08 书法「安」- 单字图，说不出具体对话场景
    drop("08_9464ee73.jpg", ["无场景"]),
    # 09 水獭「嘿嘿嘿」- 灵动窃喜，偷笑族保留这张
    item("09_b7f20ec4.gif", "偷着乐的时候发，心里那点小窃喜憋不住", "P2",
         ["窃喜", "偷笑", "暗喜", "开心"], "regress", 2, "暗喜",
         {"P1": 0.4, "P2": 0.75, "P3": 0.15, "P4": 0.15, "P5": 0.2}, 0.8, "keep"),
    # 10 仓鼠「嘻嘻」- 同族已有 09 更有增量
    drop("10_a8b0e09d.jpg", ["可替代"]),
    # 11 团子熊猫「加油加油」单人举球 - 通用打气，增量一般
    item("11_7123ab99.gif", "给对方打气的时候发，举球喊加油的那股热乎劲", "P1",
         ["加油", "打气", "鼓励"], "regress", 2, "鼓劲",
         {"P1": 0.65, "P2": 0.45, "P3": 0.1, "P4": 0.15, "P5": 0.15}, 0.35, "unsure"),
    # 12 摔倒骑车「没时间解释了赶紧上车」- P2 走现在就去的视觉化
    item("12_3fed2238.jpg", "拉人一起搞事的时候发，别问了先上车再说", "P2",
         ["搞事", "上车", "邀约", "冲"], "rift", 2, "起哄",
         {"P1": 0.5, "P2": 0.75, "P3": 0.1, "P4": 0.15, "P5": 0.2}, 0.75, "keep"),
    # 13 海绵宝宝派大星「在啊」- 陪伴回应，IP 梗图属性压分
    item("13_05aa1a4c.gif", "对方问在不在的时候发这个，派大星搭肩说在啊", "P1",
         ["我在", "陪伴", "在啊"], "regress", 2, "陪伴",
         {"P1": 0.7, "P2": 0.25, "P3": 0.35, "P4": 0.2, "P5": 0.2}, 0.35, "unsure"),
    # 14 熊猫头「为啥」- 万能问句梗图
    drop("14_275a45bb.jpg", ["可替代"]),
    # 15 双熊猫跳绳「加油加油」- 双人一起努力，比单人举球场景独立
    item("15_fcb1cb7d.gif", "给对方鼓劲的时候发，双熊猫跳绳比单人喊更有劲", "P1",
         ["加油", "一起努力", "打气", "鼓励"], "regress", 2, "鼓劲",
         {"P1": 0.75, "P2": 0.5, "P3": 0.1, "P4": 0.15, "P5": 0.15}, 0.75, "keep"),
    # 16 猫举爪「喵喵喵」- 泛撒娇，场景弱
    item("16_14620804.jpg", "没话说的时候卖萌糊弄过去，猫举爪喵喵喵", "P1",
         ["卖萌", "撒娇", "喵"], "regress", 2, "卖萌",
         {"P1": 0.6, "P2": 0.3, "P3": 0.3, "P4": 0.15, "P5": 0.2}, 0.35, "unsure"),
    # 17 线条小狗「不要不要」- 可爱版拒绝，P4 柔化划界
    item("17_d9d2eebd.gif", "被强求或者被逗急了的时候发，可爱版的不要不要", "P4",
         ["拒绝", "不要", "傲娇", "划界"], "regress", 2, "傲娇",
         {"P1": 0.5, "P2": 0.15, "P3": 0.2, "P4": 0.75, "P5": 0.2}, 0.75, "keep"),
    # 18 「午安」艺术字 - 时段问候限定
    drop("18_74e0929b.png", ["可替代"]),
    # 19 粉发女孩「可爱」- 卖萌族供给过剩
    item("19_ad911ae9.jpg", "被萌到或者想撒娇的时候发，粉发女孩说可爱", "P1",
         ["可爱", "撒娇", "卖萌", "二次元"], "regress", 2, "卖萌",
         {"P1": 0.7, "P2": 0.3, "P3": 0.15, "P4": 0.2, "P5": 0.15}, 0.35, "unsure"),
    # 20 兔子「不知道」- 呆萌回避
    item("20_3618b0a9.gif", "被问倒或者不想表态的时候发，兔子头顶问号说不知道", "P3",
         ["不知道", "呆萌", "回避", "装傻"], "regress", 2, "呆滞",
         {"P1": 0.3, "P2": 0.2, "P3": 0.6, "P4": 0.25, "P5": 0.2}, 0.35, "unsure"),
    # 21 金毛「真的」- 万能反应图，无人格主场
    drop("21_440c4a10.jpg", ["可替代"]),
    # 22 emoji 举牌「没活路路了」- 自嘲过载，格式存量太大
    item("22_fb5806c3.jpg", "被生活暴击的时候发，举牌自嘲没活路了", "P3",
         ["没活路", "自嘲", "绷不住", "发疯"], "rift", 2, "自嘲",
         {"P1": 0.2, "P2": 0.25, "P3": 0.65, "P4": 0.2, "P5": 0.15}, 0.35, "unsure"),
    # 23 奶龙「看看」- 放大镜催揭秘，P2/P5 双蹭但都没到线
    item("23_a55860df.gif", "催对方揭秘的时候发，奶龙拿放大镜说看看", "P2",
         ["看看", "好奇", "审视", "催更"], "regress", 2, "好奇",
         {"P1": 0.4, "P2": 0.65, "P3": 0.2, "P4": 0.25, "P5": 0.5}, 0.35, "unsure"),
    # 24 柴犬头巾「嘿嘿」- 偷笑族第三张，同族已留 09
    drop("24_736bdd9f.png", ["可替代"]),
    # 25 二哈「嘎吱嘎吱」- 干饭梗，通用狗 meme
    item("25_d4fd6677.gif", "干饭或者馋了的时候发，二哈啃桌角嘎吱嘎吱", "P2",
         ["干饭", "馋", "吃货", "嘎吱"], "rift", 2, "馋",
         {"P1": 0.3, "P2": 0.6, "P3": 0.2, "P4": 0.15, "P5": 0.15}, 0.35, "unsure"),
    # 26 小猫「乖巧」- 顺从卖萌，通用
    item("26_ac0f224a.jpg", "撒娇求放过的时候发，小猫被摸头说乖巧", "P3",
         ["乖巧", "卖萌", "顺从", "撒娇"], "regress", 2, "乖巧",
         {"P1": 0.4, "P2": 0.2, "P3": 0.5, "P4": 0.25, "P5": 0.15}, 0.35, "unsure"),
    # 27 简笔「哼」- 极简傲娇，浓度低
    item("27_7f6d4f2a.gif", "闹小别扭的时候发，简笔小人背身哼一声", "P1",
         ["哼", "傲娇", "闹别扭", "不理你"], "regress", 1, "傲娇",
         {"P1": 0.6, "P2": 0.15, "P3": 0.25, "P4": 0.3, "P5": 0.2}, 0.35, "unsure"),
    # 28 熊猫头「跳楼/死了」长文 - 负能量黑洞雷区
    drop("28_824e4a6f.jpg", ["负能量黑洞"], 0.95),
    # 29 熊猫头「耶」- 通用庆祝，浓度不及锚点④
    item("29_f2040547.jpg", "小事成了的时候发，熊猫头比耶耶一声", "P2",
         ["耶", "庆祝", "开心", "比耶"], "rift", 2, "开心",
         {"P1": 0.45, "P2": 0.65, "P3": 0.1, "P4": 0.15, "P5": 0.15}, 0.35, "unsure"),
    # 30 流泪猫「我选择消失」- 像素风化+消失三合一，P3 强出口
    item("30_504c78bb.jpg", "尴尬到想原地退场的时候发，流泪猫选择消失", "P3",
         ["消失", "退场", "尴尬", "社死"], "rift", 3, "想逃",
         {"P1": 0.15, "P2": 0.2, "P3": 0.8, "P4": 0.25, "P5": 0.3}, 0.85, "keep"),
]

# ---------- self-check (section 8) ----------
errors = []
n = len(items)
keep = [i for i in items if i["verdict"] == "keep"]
unsure = [i for i in items if i["verdict"] == "unsure"]
drops = [i for i in items if i["verdict"] == "drop"]

for it in items:
    p = it["personas"]
    if set(p.keys()) != {"P1", "P2", "P3", "P4", "P5"}:
        errors.append(f"{it['file']}: personas keys incomplete")
    hi = [k for k, v in p.items() if v >= 0.8]
    if len(hi) > 2:
        errors.append(f"{it['file']}: {len(hi)} personas >= 0.8")
    if it["verdict"] == "keep":
        if max(p.values()) < 0.75:
            errors.append(f"{it['file']}: keep but max persona < 0.75")
        if p and it["category"] != max(p, key=p.get):
            errors.append(f"{it['file']}: category != top persona")
        if len(it["desc"]) > 40:
            errors.append(f"{it['file']}: desc too long")
        if not (2 <= len(it["tags"]) <= 5):
            errors.append(f"{it['file']}: tags count {len(it['tags'])}")
        if it["symbol"] == "neutral":
            errors.append(f"{it['file']}: keep uses neutral symbol")
    if it["verdict"] == "unsure" and it["confidence"] >= 0.4:
        errors.append(f"{it['file']}: unsure but confidence >= 0.4")
    if it["verdict"] == "unsure":
        if p and it["category"] != max(p, key=p.get):
            errors.append(f"{it['file']}: unsure category != top persona")
    if it["verdict"] == "drop":
        if not it["negatives"]:
            errors.append(f"{it['file']}: drop without negatives")
        if it["symbol"] == "negative" and any(v != 0 for v in p.values()):
            errors.append(f"{it['file']}: negative symbol but personas not all 0")

drop_pct = len(drops) / n * 100
if drop_pct < 30:
    errors.append(f"drop ratio {drop_pct:.0f}% < 30%, must redo")

# verdict/symbol consistency for negative
for it in items:
    if "负能量黑洞" in it["negatives"] and it["verdict"] != "drop":
        errors.append(f"{it['file']}: negative not dropped")

if errors:
    print("SELF-CHECK FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

# ---------- atomic write ----------
doc = {
    "part": "partC067",
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": FINISHED_AT,
    "items": items,
}
blob = json.dumps(doc, ensure_ascii=False, indent=2)
with open(TMP, "w", encoding="utf-8") as f:
    f.write(blob)
json.loads(blob)  # parse check before rename
os.replace(TMP, LABELS)

# ---------- verify by re-reading ----------
with open(LABELS, "r", encoding="utf-8") as f:
    back = json.load(f)
assert back["status"] == "done" and len(back["items"]) == 30

cat_count = {}
for it in items:
    if it["category"]:
        cat_count[it["category"]] = cat_count.get(it["category"], 0) + 1
cats = ", ".join(f"{k} {cat_count.get(k, 0)}" for k in ["P1", "P2", "P3", "P4", "P5"])
print(f"partC067 | 30 张 | keep {len(keep)} ({len(keep)/n*100:.0f}%) / "
      f"unsure {len(unsure)} ({len(unsure)/n*100:.0f}%) / "
      f"drop {len(drops)} ({drop_pct:.0f}%) | {cats}")
print("self-check passed; labels.json written and re-parsed OK")
