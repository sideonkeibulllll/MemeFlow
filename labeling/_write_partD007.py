# -*- coding: utf-8 -*-
"""原子写回 partD007/labels.json（v2 schema）。先写 tmp，JSON.parse 验证后 rename。"""
import json, os, sys

PART_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Emoji', 'partD007')

def item(file, desc="", category="", tags=None, symbol="", intensity=0,
         mood="", personas=None, negatives=None, confidence=0.6, verdict="drop"):
    return {
        "file": file,
        "desc": desc,
        "category": category,
        "tags": tags or [],
        "symbol": symbol,
        "intensity": intensity,
        "mood": mood,
        "personas": personas or {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0},
        "negatives": negatives or [],
        "confidence": confidence,
        "verdict": verdict,
    }

items = [
    item("01_f417ecd8.jpg", "戴上墨镜装酷躺平，对方说累的时候发这个一起摆烂", "P3",
         ["躺平", "摆烂", "装酷", "累"], "regress", 2, "摆烂",
         {"P1": 0.2, "P2": 0.15, "P3": 0.8, "P4": 0.1, "P5": 0.2}, [], 0.8, "keep"),
    item("02_e7871b54.jpg", negatives=["可替代"], confidence=0.6),
    item("03_28c7d8cb.jpg", negatives=["可替代"], confidence=0.6),
    item("04_4f22e1a2.jpg", negatives=["可替代"], confidence=0.6),
    item("05_743295b8.jpg", "靠咖啡续命的日子，低电量自嘲时发这个", "P3",
         ["续命", "咖啡", "没电", "自嘲"], "neutral", 2, "平静",
         {"P1": 0.2, "P2": 0.3, "P3": 0.7, "P4": 0.1, "P5": 0.2}, [], 0.45, "unsure"),
    item("06_580e555e.jpg", "看到别人有好东西，起哄我也要的时候发这个", "P2",
         ["起哄", "我也要", "好东西", "兴奋"], "regress", 3, "兴奋",
         {"P1": 0.4, "P2": 0.8, "P3": 0.1, "P4": 0.1, "P5": 0.2}, [], 0.75, "keep"),
    item("07_1703ae87.jpg", negatives=["可替代"], confidence=0.6),
    item("08_ae64d120.gif", negatives=["可替代"], confidence=0.5),
    item("09_0015cb2f.gif", "搬好小板凳准备看戏，期待投喂时发这个", "P2",
         ["看戏", "期待", "投喂", "呆萌"], "regress", 2, "期待",
         {"P1": 0.3, "P2": 0.7, "P3": 0.2, "P4": 0.1, "P5": 0.3}, [], 0.5, "unsure"),
    item("10_1301ebda.jpg", "对方喋喋不休时装傻，摸摸猫不接话", "P3",
         ["装傻", "不听", "挠挠", "无语"], "rift", 3, "无语",
         {"P1": 0.4, "P2": 0.3, "P3": 0.6, "P4": 0.3, "P5": 0.5}, [], 0.45, "unsure"),
    item("11_48da63f0.gif", negatives=["可替代"], confidence=0.5),
    item("12_0d91e01f.jpg", "对方秀操作的时候发这个，捧场式惊叹", "P2",
         ["高手", "捧场", "惊叹", "佩服"], "regress", 3, "兴奋",
         {"P1": 0.3, "P2": 0.8, "P3": 0.1, "P4": 0.1, "P5": 0.2}, [], 0.7, "keep"),
    item("13_54e2ce8b.jpg", "被问到不想答的，先发个思考狗拖时间", "P5",
         ["思考", "拖延", "装傻", "不想答"], "rift", 2, "沉思",
         {"P1": 0.2, "P2": 0.3, "P3": 0.4, "P4": 0.2, "P5": 0.6}, [], 0.45, "unsure"),
    item("14_bcff7c59.jpg", negatives=["可替代"], confidence=0.6),
    item("15_9265b8ca.jpg", "越界请求一口回绝，萌脸咆哮 NO 不失态", "P4",
         ["拒绝", "不行", "边界", "越界"], "softdef", 3, "拒绝",
         {"P1": 0.4, "P2": 0.2, "P3": 0.1, "P4": 0.85, "P5": 0.2}, [], 0.8, "keep"),
    item("16_b71406b3.jpg", "想跟人贴贴的时候发，暧昧又不过界", "P1",
         ["贴贴", "亲密", "暧昧", "温柔"], "regress", 2, "温柔",
         {"P1": 0.6, "P2": 0.3, "P3": 0.2, "P4": 0.2, "P5": 0.55}, [], 0.45, "unsure"),
    item("17_645b5034.jpg", negatives=["可替代"], confidence=0.6),
    item("18_05b182a3.jpg", "电量耗尽要下线，发这个代替说晚安", "P3",
         ["下线", "没电", "趴平", "晚安"], "regress", 2, "低耗",
         {"P1": 0.2, "P2": 0.15, "P3": 0.85, "P4": 0.2, "P5": 0.3}, [], 0.8, "keep"),
    item("19_e9721947.jpg", "被对方逗急了，笑着怼一句你是傻逼吧", "P1",
         ["互怼", "炸毛", "玩笑", "傲娇"], "softdef", 3, "炸毛",
         {"P1": 0.8, "P2": 0.3, "P3": 0.1, "P4": 0.4, "P5": 0.1}, [], 0.7, "keep"),
    item("20_681456ec.jpg", "不好意思直说，用排行榜形式偷偷夸对方萌", "P5",
         ["暗夸", "暧昧", "第一名", "害羞"], "rift", 2, "温柔",
         {"P1": 0.5, "P2": 0.2, "P3": 0.1, "P4": 0.2, "P5": 0.65}, [], 0.45, "unsure"),
    item("21_2569e556.gif", "乖乖坐好的玩偶，温柔陪伴的时候发这个", "P1",
         ["乖巧", "陪伴", "玩偶", "温柔"], "regress", 2, "温柔",
         {"P1": 0.6, "P2": 0.2, "P3": 0.5, "P4": 0.4, "P5": 0.4}, [], 0.45, "unsure"),
    item("22_be358ec3.jpg", "被逗到笑出声的时候，发这个代替哈哈哈哈", "P2",
         ["大笑", "笑死", "开心", "搞笑"], "regress", 2, "兴奋",
         {"P1": 0.3, "P2": 0.6, "P3": 0.1, "P4": 0.1, "P5": 0.3}, [], 0.45, "unsure"),
    item("23_930dc6cf.gif", "害羞又满足的时候趴平，撒娇收尾用这个", "P1",
         ["趴平", "害羞", "满足", "撒娇"], "regress", 2, "温柔",
         {"P1": 0.65, "P2": 0.2, "P3": 0.5, "P4": 0.2, "P5": 0.4}, [], 0.45, "unsure"),
    item("24_2f1b0ad9.jpg", "被逗到急了或者害羞炸毛，发这个宣布已红温", "P1",
         ["红温", "急了", "炸毛", "害羞"], "rift", 3, "炸毛",
         {"P1": 0.75, "P2": 0.2, "P3": 0.1, "P4": 0.5, "P5": 0.1}, [], 0.7, "keep"),
    item("25_0cc87697.jpg", negatives=["可替代"], confidence=0.6),
    item("26_a98fe187.jpg", "凑近好奇八卦的时候发，试探式靠近", "P2",
         ["凑近", "好奇", "试探", "八卦"], "regress", 2, "好奇",
         {"P1": 0.5, "P2": 0.6, "P3": 0.1, "P4": 0.1, "P5": 0.5}, [], 0.45, "unsure"),
    item("27_5203729e.jpg", "对对方的言论无语，发个冷淡注视不接话", "P5",
         ["冷淡", "无语", "注视", "不接话"], "neutral", 2, "冷淡",
         {"P1": 0.2, "P2": 0.2, "P3": 0.4, "P4": 0.5, "P5": 0.6}, [], 0.4, "unsure"),
    item("28_defd2dde.jpg", "被说笨的时候回怼你才笨蛋，傲娇式还嘴", "P1",
         ["回怼", "傲娇", "笨蛋", "还嘴"], "regress", 2, "傲娇",
         {"P1": 0.75, "P2": 0.3, "P3": 0.1, "P4": 0.3, "P5": 0.1}, [], 0.7, "keep"),
    item("29_8f450a26.jpg", negatives=["可替代"], confidence=0.6),
    item("30_6744a5ac.jpg", "听到震惊消息当场啊？的时候发这个", "P2",
         ["震惊", "啊", "懵逼", "意外"], "regress", 2, "震惊",
         {"P1": 0.3, "P2": 0.6, "P3": 0.2, "P4": 0.2, "P5": 0.3}, [], 0.45, "unsure"),
]

doc = {
    "part": "partD007",
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": "2026-10-19T00:30:16+08:00",
    "items": items,
}

assert len(items) == 30, len(items)

tmp = os.path.join(PART_DIR, 'labels.json.tmp')
final = os.path.join(PART_DIR, 'labels.json')
with open(tmp, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
# 验证 tmp 可解析
with open(tmp, 'r', encoding='utf-8') as f:
    json.load(f)
os.replace(tmp, final)
# 重读最终文件再验证一次
with open(final, 'r', encoding='utf-8') as f:
    back = json.load(f)
assert back["status"] == "done" and len(back["items"]) == 30

# 自检统计
keep = [i for i in back["items"] if i["verdict"] == "keep"]
unsure = [i for i in back["items"] if i["verdict"] == "unsure"]
drop = [i for i in back["items"] if i["verdict"] == "drop"]
cats = {}
for i in keep + unsure:
    cats[i["category"]] = cats.get(i["category"], 0) + 1
print("keep %d unsure %d drop %d" % (len(keep), len(unsure), len(drop)))
print("drop ratio: %.1f%%" % (100.0 * len(drop) / 30))
print("cats:", cats)
for i in keep:
    hi = max(i["personas"].values())
    n_hi = sum(1 for v in i["personas"].values() if v >= 0.8)
    assert hi >= 0.75, i["file"]
    assert n_hi <= 2, i["file"]
    assert i["desc"] and len(i["desc"]) <= 40, i["file"]
    assert i["category"] == max(i["personas"], key=i["personas"].get), i["file"]
    assert all(k in i["personas"] for k in ("P1","P2","P3","P4","P5")), i["file"]
for i in unsure:
    assert all(k in i["personas"] for k in ("P1","P2","P3","P4","P5")), i["file"]
    assert i["desc"] and len(i["desc"]) <= 40, i["file"]
    assert i["category"] == max(i["personas"], key=i["personas"].get), i["file"]
for i in drop:
    assert i["negatives"], i["file"]
print("ALL CHECKS PASSED")
