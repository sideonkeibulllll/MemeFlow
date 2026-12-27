# -*- coding: utf-8 -*-
"""Rewrite Emoji/partC061/labels.json per LABELING_PROMPT.md v2 contract.
Atomic write: tmp -> JSON.parse validation -> rename.
"""
import json
import os
import sys

DIR = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partC061"
TARGET = os.path.join(DIR, "labels.json")
TMP = TARGET + ".tmp"
FINISHED_AT = "2026-10-19T00:09:55+08:00"

Z = {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0}


def drop_item(file, reason, conf=0.4):
    return {
        "file": file,
        "desc": "",
        "category": "",
        "tags": [],
        "symbol": "",
        "intensity": 0,
        "mood": "",
        "personas": dict(Z),
        "negatives": [reason],
        "confidence": conf,
        "verdict": "drop",
    }


def keep_item(file, desc, category, tags, symbol, intensity, mood, personas, conf):
    return {
        "file": file,
        "desc": desc,
        "category": category,
        "tags": tags,
        "symbol": symbol,
        "intensity": intensity,
        "mood": mood,
        "personas": personas,
        "negatives": [],
        "confidence": conf,
        "verdict": "keep",
    }


def unsure_item(file, desc, category, tags, symbol, intensity, mood, personas, conf):
    return {
        "file": file,
        "desc": desc,
        "category": category,
        "tags": tags,
        "symbol": symbol,
        "intensity": intensity,
        "mood": mood,
        "personas": personas,
        "negatives": [],
        "confidence": conf,
        "verdict": "unsure",
    }


items = [
    # 01 纯文字「有趣有趣」：附和场景有，但纯文字捧图同类泛滥，并排摆不会主动点 -> 可替代
    drop_item("01_e7311d64.jpg", "可替代"),
    # 02 兔子举胡萝卜喊加油：场景明确形象生动，但加油类图存量极大，没有强到一发入魂 -> unsure
    unsure_item(
        "02_2656e02a.jpg",
        "朋友要撑不住的时候发，比干巴巴的加油有劲",
        "P1", ["加油", "鼓励", "元气"], "regress", 2, "元气",
        {"P1": 0.7, "P2": 0.6, "P3": 0.1, "P4": 0.2, "P5": 0.2}, 0.4,
    ),
    # 03 熊猫头晚安：道别场景被 08（摊睡）/14（贴贴）覆盖 -> 可替代
    drop_item("03_824bd636.jpg", "可替代"),
    # 04 帕恰狗晚安好梦：同上，软道别无增量 -> 可替代
    drop_item("04_883ec6ab.jpg", "可替代"),
    # 05 橘猫被摸头「!!!!!」：平静破裂的摸头杀反应，戏剧性独特 -> keep
    keep_item(
        "05_c515ae94.jpg",
        "被夸或者被摸头的时候发，冷静破裂只在一瞬间",
        "P1", ["摸头杀", "震惊", "害羞"], "regress", 2, "震惊",
        {"P1": 0.78, "P2": 0.5, "P3": 0.1, "P4": 0.2, "P5": 0.2}, 0.85,
    ),
    # 06 熊猫头问号：对离谱言论的经典质疑，P2 反应刚需 -> keep
    keep_item(
        "06_128da0e7.gif",
        "对方说了离谱的话，一个问号全怼回去",
        "P2", ["问号", "离谱", "质疑"], "rift", 2, "无语",
        {"P1": 0.3, "P2": 0.75, "P3": 0.1, "P4": 0.2, "P5": 0.3}, 0.75,
    ),
    # 07 「我他妈黑化」：发癫开玩笑场景成立，但黑化梗常见且略吵 -> unsure
    unsure_item(
        "07_7427d88a.jpg",
        "被气到又不想认真，开玩笑说要黑化的时候发",
        "P2", ["黑化", "发癫", "中二"], "rift", 2, "炸毛",
        {"P1": 0.2, "P2": 0.65, "P3": 0.1, "P4": 0.2, "P5": 0.35}, 0.35,
    ),
    # 08 狗子摊床流口水晚安：P3 低耗主场，睡得死过去的道别 -> keep
    keep_item(
        "08_a0ce3890.jpg",
        "快没电的时候发，睡得死过去就不用回消息了",
        "P3", ["晚安", "摊", "睡死过去"], "regress", 2, "低耗",
        {"P1": 0.3, "P2": 0.1, "P3": 0.82, "P4": 0.2, "P5": 0.15}, 0.8,
    ),
    # 09 「…真是没救了·」死鱼眼吐槽：场景明确，但和五人格契合都弱，P5 观察半句 -> unsure
    unsure_item(
        "09_cf57cfa6.jpg",
        "朋友干了蠢事，无奈吐槽又舍不得重说的时候发",
        "P5", ["吐槽", "没救", "无奈"], "regress", 2, "无语",
        {"P1": 0.5, "P2": 0.3, "P3": 0.2, "P4": 0.3, "P5": 0.68}, 0.4,
    ),
    # 10 小孩咧嘴「嘻～」：开心笑被 23 同族覆盖，表情不如 23 生动 -> 可替代
    drop_item("10_4e72aba3.jpg", "可替代"),
    # 11 张嘴「哇!」：被惊到的反应，和问号（质疑）场景独立 -> keep
    keep_item(
        "11_be0d69d8.jpg",
        "被惊到或者看到厉害的东西，哇出声的时候发",
        "P2", ["惊叹", "哇", "反应"], "regress", 2, "惊叹",
        {"P1": 0.4, "P2": 0.75, "P3": 0.1, "P4": 0.1, "P5": 0.2}, 0.75,
    ),
    # 12 小人举双手欢呼：事情成了的庆祝出口 -> keep
    keep_item(
        "12_604da3ed.gif",
        "事情成了或者开心到跳脚的时候发，比干说耶更有劲",
        "P2", ["欢呼", "庆祝", "开心"], "regress", 2, "兴奋",
        {"P1": 0.5, "P2": 0.8, "P3": 0.1, "P4": 0.1, "P5": 0.3}, 0.75,
    ),
    # 13 白毛张嘴哭哭：委屈外露但不指责，P3 脆弱可见 -> keep
    keep_item(
        "13_0d75d3ac.gif",
        "委屈巴巴又不想解释的时候发，看着就让人心软",
        "P3", ["委屈", "哭哭", "心软"], "regress", 2, "委屈",
        {"P1": 0.3, "P2": 0.1, "P3": 0.75, "P4": 0.3, "P5": 0.2}, 0.7,
    ),
    # 14 双猫贴贴晚安爱心：只对关系近的人发的暧昧道别，场景独立 -> keep
    keep_item(
        "14_0e40e97a.jpg",
        "跟关系近的人说晚安的时候发，贴贴比晚安两个字更软",
        "P1", ["晚安", "贴贴", "亲密"], "regress", 2, "软",
        {"P1": 0.78, "P2": 0.2, "P3": 0.2, "P4": 0.2, "P5": 0.4}, 0.8,
    ),
    # 15 线条兔害羞：害羞族被 19 覆盖，增量不足 -> 可替代
    drop_item("15_d0d5d73f.gif", "可替代"),
    # 16 熊猫头托脸「快乐」：捧场开心和 23 同族，23 更生动 -> unsure
    unsure_item(
        "16_7412a9c5.gif",
        "单纯觉得快乐的时候发，托脸傻笑很传染",
        "P2", ["快乐", "捧场", "傻笑"], "rift", 2, "开心",
        {"P1": 0.45, "P2": 0.7, "P3": 0.1, "P4": 0.1, "P5": 0.3}, 0.4,
    ),
    # 17 线条人「嘿嘿」：暗爽专用，表情全写在脸上 -> keep
    keep_item(
        "17_00886f73.gif",
        "偷偷得意的时候发，不解释但表情全写在脸上",
        "P2", ["嘿嘿", "暗爽", "得意"], "rift", 2, "暗爽",
        {"P1": 0.3, "P2": 0.75, "P3": 0.1, "P4": 0.1, "P5": 0.4}, 0.7,
    ),
    # 18 猫被摸满足眯眼：摸头族已有 05/19，舒适反应增量不足 -> unsure
    unsure_item(
        "18_404b5e7b.jpg",
        "被夸或者被摸头，舒服到眯眼的时候发",
        "P1", ["摸头", "满足", "眯眼"], "regress", 2, "满足",
        {"P1": 0.7, "P2": 0.2, "P3": 0.2, "P4": 0.2, "P5": 0.2}, 0.4,
    ),
    # 19 紫发被贴贴揉脸：脸红受用的亲密反应 -> keep
    keep_item(
        "19_19ad4373.gif",
        "被贴贴或者揉脸的时候发，脸红但很受用",
        "P1", ["贴贴", "揉脸", "害羞"], "regress", 2, "害羞",
        {"P1": 0.75, "P2": 0.2, "P3": 0.2, "P4": 0.2, "P5": 0.3}, 0.7,
    ),
    # 20 猫咪「噢噢」：捧场反应被 06/11 覆盖 -> 可替代
    drop_item("20_0b77fb64.gif", "可替代"),
    # 21 小猪「哼」：傲娇嘴硬和 24 同符号，24 更直白 -> unsure
    unsure_item(
        "21_bed20eb4.jpg",
        "假装不服气的时候发，嘴硬但很好哄",
        "P1", ["哼", "傲娇", "嘴硬"], "regress", 2, "傲娇",
        {"P1": 0.68, "P2": 0.2, "P3": 0.1, "P4": 0.3, "P5": 0.2}, 0.4,
    ),
    # 22 猫比耶「耶~」：庆祝场景被 12 覆盖 -> 可替代
    drop_item("22_a1fa13ca.jpg", "可替代"),
    # 23 小女孩眯眼笑：感染力最强的开心出口 -> keep
    keep_item(
        "23_8477b053.gif",
        "开心到眼睛眯成缝的时候发，笑声都能听见",
        "P2", ["眯眼笑", "开心", "传染"], "regress", 2, "开心",
        {"P1": 0.5, "P2": 0.75, "P3": 0.1, "P4": 0.1, "P5": 0.3}, 0.7,
    ),
    # 24 小熊「好不好嘛~」：祈求撒娇的 P1 出口 -> keep
    keep_item(
        "24_4d30f621.gif",
        "想求人答应的时候发，软乎乎地磨人",
        "P1", ["撒娇", "祈求", "磨人"], "regress", 2, "撒娇",
        {"P1": 0.8, "P2": 0.3, "P3": 0.1, "P4": 0.3, "P5": 0.2}, 0.8,
    ),
    # 25 怪脸「等元旦」：等放假场景成立，但和五人格都弱契合 -> unsure
    unsure_item(
        "25_0fa4de67.jpg",
        "等放假等到麻木的时候发，同款熬节假日脸",
        "P2", ["等放假", "熬", "打工人"], "rift", 2, "麻木",
        {"P1": 0.3, "P2": 0.6, "P3": 0.5, "P4": 0.1, "P5": 0.4}, 0.35,
    ),
    # 26 流泪黄脸「好吧」：无奈妥协的自我消化，P3 内敛出口 -> keep
    keep_item(
        "26_96ac87e5.jpg",
        "无奈妥协又不想计较的时候发，一滴泪全在里面",
        "P3", ["好吧", "无奈", "妥协"], "regress", 2, "无奈",
        {"P1": 0.35, "P2": 0.1, "P3": 0.75, "P4": 0.3, "P5": 0.2}, 0.75,
    ),
    # 27 猫仰头「哦」：冷淡回应的冷场工具，P5 观察弱契合 -> unsure
    unsure_item(
        "27_4d063faa.png",
        "知道了但懒得接话的时候发，一个哦把天聊完",
        "P5", ["哦", "冷淡", "知道了"], "rift", 1, "冷淡",
        {"P1": 0.2, "P2": 0.3, "P3": 0.3, "P4": 0.2, "P5": 0.65}, 0.4,
    ),
    # 28 灰发「嗷~」：撒娇大叫被 24 覆盖 -> 可替代
    drop_item("28_269d5587.jpg", "可替代"),
    # 29 线条人点赞：比赞手势泛滥，无增量 -> 可替代
    drop_item("29_17c990cf.jpg", "可替代"),
    # 30 游戏赛季吐槽长图：场景限游戏圈层，和五人格都不契合 -> 可替代
    drop_item("30_a19905f4.jpg", "可替代"),
]

# ---------- self-check before write ----------
assert len(items) == 30, "item count != 30"
orig = json.load(open(TARGET, encoding="utf-8"))
orig_files = [it["file"] for it in orig["items"]]
new_files = [it["file"] for it in items]
assert orig_files == new_files, "file list mismatch with original order"

keep = [it for it in items if it["verdict"] == "keep"]
unsure = [it for it in items if it["verdict"] == "unsure"]
drops = [it for it in items if it["verdict"] == "drop"]

for it in items:
    p = it["personas"]
    assert set(p.keys()) == {"P1", "P2", "P3", "P4", "P5"}, "personas keys incomplete: " + it["file"]
    highs = [k for k, v in p.items() if v >= 0.8]
    assert len(highs) <= 2, "more than two P >= 0.8: " + it["file"]
    assert len(it["desc"]) <= 40, "desc too long: " + it["file"]
    if it["verdict"] == "keep":
        assert max(p.values()) >= 0.75, "keep without a P >= 0.75: " + it["file"]
        assert it["category"] in ("P1", "P2", "P3", "P4", "P5"), "keep missing category: " + it["file"]
        assert 2 <= len(it["tags"]) <= 5, "tags count out of range: " + it["file"]
        assert it["symbol"] in ("regress", "rift", "softdef", "neutral"), "bad symbol: " + it["file"]
        assert it["negatives"] == [], "keep with negatives: " + it["file"]
    if it["verdict"] == "unsure":
        assert it["confidence"] < 0.5, "unsure confidence too high: " + it["file"]
    if it["verdict"] == "drop":
        assert it["negatives"] and all(n in ("无场景", "可替代", "太吵", "爹味说教", "油腻撩拨", "卑微讨好", "负能量黑洞", "低智烂梗", "黏人索取", "优越感鄙视链", "浪漫绑架") for n in it["negatives"]), "drop needs a reason: " + it["file"]
        assert max(p.values()) < 0.5, "drop with a high persona score: " + it["file"]

drop_ratio = len(drops) / len(items)
assert drop_ratio >= 0.30, "drop ratio below 30%%: %.1f%%" % (drop_ratio * 100)

cat_count = {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0}
for it in keep:
    cat_count[it["category"]] += 1

out = {
    "part": "partC061",
    "batch": orig.get("batch", "2026-10-17"),
    "task": orig.get("task", "label"),
    "status": "done",
    "finished_at": FINISHED_AT,
    "items": items,
}

with open(TMP, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
    f.write("\n")

# verify tmp parses
json.load(open(TMP, encoding="utf-8"))
os.replace(TMP, TARGET)

# re-read final file and verify again
final = json.load(open(TARGET, encoding="utf-8"))
assert final["status"] == "done"
assert len(final["items"]) == 30

n = len(items)
print("partC061 | %d 张 | keep %d (%.0f%%) / unsure %d (%.0f%%) / drop %d (%.0f%%) | P1 %d, P2 %d, P3 %d, P4 %d, P5 %d"
      % (n, len(keep), len(keep) / n * 100, len(unsure), len(unsure) / n * 100,
         len(drops), len(drops) / n * 100,
         cat_count["P1"], cat_count["P2"], cat_count["P3"], cat_count["P4"], cat_count["P5"]))
