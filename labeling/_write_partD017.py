# -*- coding: utf-8 -*-
"""partD017 写回 labels.json（原子写入：先 tmp 再 rename）"""
import json, os, datetime

part_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Emoji', 'partD017')
target = os.path.join(part_dir, 'labels.json')
tmp = target + '.tmp'

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
finished_at = now.strftime('%Y-%m-%dT%H:%M:%S+08:00')

def drop_item(f, reason):
    return {
        "file": f, "desc": "", "category": "", "tags": [],
        "symbol": "", "intensity": 0, "mood": "",
        "personas": {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0},
        "negatives": [reason], "confidence": 0.9, "verdict": "drop"
    }

items = [
    # 01 猫耳女孩双手合十「嗯?」→ 拜托/撒娇请求
    {"file": "01_2ca8b5a5.gif",
     "desc": "双手合十拜托，求人帮忙或者撒娇耍赖时发",
     "category": "P1", "tags": ["拜托", "撒娇", "请求"],
     "symbol": "regress", "intensity": 2, "mood": "撒娇",
     "personas": {"P1": 0.75, "P2": 0.2, "P3": 0.15, "P4": 0.4, "P5": 0.1},
     "negatives": [], "confidence": 0.85, "verdict": "keep"},
    # 02 黑猫头上加载圈 → 脑子卡壳
    {"file": "02_87464dda.jpg",
     "desc": "猫猫头上转圈加载，脑子卡壳反应不过来时发",
     "category": "P3", "tags": ["加载中", "卡壳", "死机"],
     "symbol": "rift", "intensity": 2, "mood": "当机",
     "personas": {"P1": 0.2, "P2": 0.3, "P3": 0.75, "P4": 0.1, "P5": 0.1},
     "negatives": [], "confidence": 0.8, "verdict": "keep"},
    # 03 紫发猫耳从洞里探头 → 冒泡/打招呼
    {"file": "03_7ad8f7a6.gif",
     "desc": "从洞里探头冒泡，悄悄出现或者打招呼时发",
     "category": "P2", "tags": ["探头", "冒泡", "打招呼"],
     "symbol": "regress", "intensity": 2, "mood": "冒泡",
     "personas": {"P1": 0.4, "P2": 0.75, "P3": 0.1, "P4": 0.1, "P5": 0.2},
     "negatives": [], "confidence": 0.8, "verdict": "keep"},
    # 04 普通黑猫照片 → 无场景
    drop_item("04_3f9b8665.jpg", "无场景"),
    # 05 满足笑 → 被 25 吃苹果覆盖（同功能族）
    drop_item("05_73728fb5.gif", "可替代"),
    # 06 游戏截图「盒移位」→ 梗义不明，无场景
    drop_item("06_1b420a42.jpg", "无场景"),
    # 07 「照片太帅无法显示」→ 自恋玩笑，图糊
    {"file": "07_05de585b.jpg",
     "desc": "照片太帅无法显示，被夸时自恋玩笑时发",
     "category": "P2", "tags": ["自恋", "被夸", "玩笑"],
     "symbol": "rift", "intensity": 1, "mood": "自恋",
     "personas": {"P1": 0.3, "P2": 0.6, "P3": 0.1, "P4": 0.2, "P5": 0.2},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 08 Q版白发男孩托腮星星眼 → 期待/心动等待
    {"file": "08_d74e4473.jpg",
     "desc": "托腮星星眼，期待回应或者心动等待时发",
     "category": "P1", "tags": ["期待", "星星眼", "等待"],
     "symbol": "regress", "intensity": 2, "mood": "期待",
     "personas": {"P1": 0.75, "P2": 0.3, "P3": 0.1, "P4": 0.2, "P5": 0.5},
     "negatives": [], "confidence": 0.8, "verdict": "keep"},
    # 09 颜文字集合 → 直接打字即可，无增量
    drop_item("09_9e25e8e9.jpg", "可替代"),
    # 10 随手拍「有福同享」→ 含义不明，无场景
    drop_item("10_563c5398.jpg", "无场景"),
    # 11 老奶奶大笑特写 → 好笑一起乐
    {"file": "11_26c51579.jpg",
     "desc": "奶奶开怀大笑，遇到好笑的事一起乐时发",
     "category": "P2", "tags": ["大笑", "开心", "一起乐"],
     "symbol": "rift", "intensity": 2, "mood": "开心",
     "personas": {"P1": 0.4, "P2": 0.75, "P3": 0.1, "P4": 0.1, "P5": 0.2},
     "negatives": [], "confidence": 0.8, "verdict": "keep"},
    # 12 动漫女孩抱小熊睡觉 → 晚安/休息
    {"file": "12_d95eebf8.jpg",
     "desc": "抱着小熊安睡，说晚安或者撑不住要休息时发",
     "category": "P3", "tags": ["晚安", "睡觉", "休息"],
     "symbol": "regress", "intensity": 2, "mood": "安睡",
     "personas": {"P1": 0.2, "P2": 0.1, "P3": 0.8, "P4": 0.2, "P5": 0.3},
     "negatives": [], "confidence": 0.85, "verdict": "keep"},
    # 13 与 14 同图不同压缩（尺寸相同、max diff 26）→ 可替代
    drop_item("13_77644ab1.jpg", "可替代"),
    # 14 猫咬黄球 → 含义模糊，无场景
    drop_item("14_e5d35238.jpg", "无场景"),
    # 15 「装傻」笑脸 → 装糊涂逃避，图糊
    {"file": "15_6dba1dc9.jpg",
     "desc": "装傻笑脸，被追问不想答的问题时装糊涂",
     "category": "P2", "tags": ["装傻", "装糊涂", "逃避"],
     "symbol": "rift", "intensity": 1, "mood": "装傻",
     "personas": {"P1": 0.2, "P2": 0.5, "P3": 0.2, "P4": 0.5, "P5": 0.2},
     "negatives": [], "confidence": 0.3, "verdict": "unsure"},
    # 16 初音脑子里反复横跳 → 纠结想不通
    {"file": "16_54d1eafc.jpg",
     "desc": "脑子里反复横跳，纠结想不通的时候发",
     "category": "P2", "tags": ["纠结", "内心戏", "想不通"],
     "symbol": "rift", "intensity": 2, "mood": "纠结",
     "personas": {"P1": 0.2, "P2": 0.6, "P3": 0.3, "P4": 0.2, "P5": 0.2},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 17 初音「侵犯」→ 被 18 覆盖
    drop_item("17_54d9adf3.jpg", "可替代"),
    # 18 初音「杀害侵犯」→ 被 27/29 放狠话族覆盖
    drop_item("18_3a36b52d.jpg", "可替代"),
    # 19 二哈抱胸得意 → 傲娇/自信表态
    {"file": "19_45d96eb7.gif",
     "desc": "二哈抱胸得意，傲娇或者自信表态时发",
     "category": "P4", "tags": ["傲娇", "抱胸", "得意"],
     "symbol": "rift", "intensity": 2, "mood": "傲娇",
     "personas": {"P1": 0.4, "P2": 0.3, "P3": 0.1, "P4": 0.6, "P5": 0.2},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 20 线条猫脸简笔画 → 无场景
    drop_item("20_3fa9e1b4.jpg", "无场景"),
    # 21 黑发女孩哇哇大哭 → 委屈/被逗哭
    {"file": "21_7bae496c.png",
     "desc": "哇哇大哭摆手，委屈或者被逗哭了时发",
     "category": "P3", "tags": ["大哭", "委屈", "不要"],
     "symbol": "regress", "intensity": 2, "mood": "委屈",
     "personas": {"P1": 0.3, "P2": 0.2, "P3": 0.7, "P4": 0.2, "P5": 0.1},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 22 黄笑脸斜眼得意 → 调侃，经典款太常见
    {"file": "22_51f4b1af.gif",
     "desc": "斜眼得意笑，调侃或者小得意时发",
     "category": "P2", "tags": ["得意", "调侃", "坏笑"],
     "symbol": "rift", "intensity": 1, "mood": "得意",
     "personas": {"P1": 0.3, "P2": 0.6, "P3": 0.1, "P4": 0.3, "P5": 0.2},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 23 紫色球球动图 → 不明物体，无场景
    drop_item("23_030966b8.gif", "无场景"),
    # 24 猫脸球挂饰动图 → 含义不明，无场景
    drop_item("24_91e01ed6.gif", "无场景"),
    # 25 蓝发女孩嚼苹果「囊囊」→ 干饭/馋
    {"file": "25_c8efd607.gif",
     "desc": "嚼苹果囊囊响，干饭或者馋了时发",
     "category": "P2", "tags": ["干饭", "吃", "馋"],
     "symbol": "regress", "intensity": 2, "mood": "馋",
     "personas": {"P1": 0.3, "P2": 0.75, "P3": 0.1, "P4": 0.1, "P5": 0.2},
     "negatives": [], "confidence": 0.8, "verdict": "keep"},
    # 26 火影画脸恶搞 → 整活搞笑
    {"file": "26_7ee295d6.jpg",
     "desc": "趁睡觉画脸恶搞，整活搞笑的时候发",
     "category": "P2", "tags": ["恶搞", "画脸", "整活"],
     "symbol": "rift", "intensity": 2, "mood": "恶搞",
     "personas": {"P1": 0.3, "P2": 0.6, "P3": 0.1, "P4": 0.2, "P5": 0.2},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 27 黑白漫画「信不信我配了你」→ 傲娇威胁（softdef）
    {"file": "27_96887bb4.jpg",
     "desc": "可爱脸放狠话，傲娇威胁或者开玩笑划界时发",
     "category": "P4", "tags": ["傲娇", "威胁", "狠话"],
     "symbol": "softdef", "intensity": 3, "mood": "傲娇",
     "personas": {"P1": 0.75, "P2": 0.2, "P3": 0.1, "P4": 0.8, "P5": 0.2},
     "negatives": [], "confidence": 0.85, "verdict": "keep"},
    # 28 咕噜沉思脸 → 无语/看破不说破
    {"file": "28_af0f1c8a.jpg",
     "desc": "咕噜沉思脸，无语或者看破不说破时发",
     "category": "P5", "tags": ["无语", "沉思", "看破"],
     "symbol": "rift", "intensity": 2, "mood": "无语",
     "personas": {"P1": 0.1, "P2": 0.2, "P3": 0.3, "P4": 0.2, "P5": 0.6},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 29 Q版踩脚「我要像这样踩你一脚」→ 傲娇威胁（softdef）
    {"file": "29_508a96cb.jpg",
     "desc": "Q版踩脚威胁，傲娇放狠话的时候发",
     "category": "P4", "tags": ["傲娇", "威胁", "踩"],
     "symbol": "softdef", "intensity": 2, "mood": "傲娇",
     "personas": {"P1": 0.7, "P2": 0.2, "P3": 0.1, "P4": 0.75, "P5": 0.2},
     "negatives": [], "confidence": 0.8, "verdict": "keep"},
    # 30 小猪简笔画 → 无场景
    drop_item("30_c8398b54.gif", "无场景"),
]

data = {
    "part": "partD017",
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": finished_at,
    "items": items,
}

# 自检
n_keep = sum(1 for i in items if i["verdict"] == "keep")
n_unsure = sum(1 for i in items if i["verdict"] == "unsure")
n_drop = sum(1 for i in items if i["verdict"] == "drop")
assert len(items) == 30, "items must be 30"
assert n_drop >= 9, "drop must be >= 30%%"
for i in items:
    if i["verdict"] == "keep":
        mx = max(i["personas"].values())
        assert mx >= 0.75, "keep must have a P >= 0.75: %s" % i["file"]
        assert sum(1 for v in i["personas"].values() if v >= 0.8) <= 2, "max two P >= 0.8: %s" % i["file"]
        assert i["category"] in ("P1", "P2", "P3", "P4", "P5"), "category required: %s" % i["file"]
        assert len(i["desc"]) <= 40, "desc <= 40: %s" % i["file"]
    if i["verdict"] == "drop":
        assert i["negatives"], "drop must have negatives: %s" % i["file"]

with open(tmp, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# 验证 tmp 能解析
with open(tmp, 'r', encoding='utf-8') as f:
    json.load(f)

os.replace(tmp, target)

# 重读确认
with open(target, 'r', encoding='utf-8') as f:
    back = json.load(f)
assert back["status"] == "done"
assert len(back["items"]) == 30

print("OK keep=%d unsure=%d drop=%d" % (n_keep, n_unsure, n_drop))
cats = {}
for i in items:
    if i["verdict"] == "keep":
        cats[i["category"]] = cats.get(i["category"], 0) + 1
print("cats:", cats)
