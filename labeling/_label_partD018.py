# -*- coding: utf-8 -*-
"""partD018 打标写回：原子写入 + 解析验证 + 分布自检"""
import json, os

PART = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD018"
TS = "2026-10-19T00:45:22+08:00"

def D(neg, conf=0.8):
    """三问淘汰项：只写 verdict + negatives，其余留空"""
    return {"desc": "", "category": "", "tags": [], "symbol": "", "intensity": 0,
            "mood": "", "personas": {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0},
            "negatives": neg, "confidence": conf, "verdict": "drop"}

items = [
 {"file": "01_012211fa.gif",
  "desc": "脑阔疼，被麻烦事轰炸、撑不住的时候发",
  "category": "P3", "tags": ["脑阔疼", "头疼", "撑不住", "抱头"],
  "symbol": "regress", "intensity": 2, "mood": "低耗",
  "personas": {"P1": 0.3, "P2": 0.15, "P3": 0.8, "P4": 0.2, "P5": 0.1},
  "negatives": [], "confidence": 0.85, "verdict": "keep"},

 {"file": "02_e06689d0.jpg", **D(["可替代"], 0.8)},

 {"file": "03_d38d9c16.jpg", **D(["可替代"], 0.85)},

 {"file": "04_e112520a.jpg", **D(["无场景"], 0.8)},

 {"file": "05_277951b2.jpg",
  "desc": "死鱼眼盯着电脑，加班摸鱼没电的时候发",
  "category": "P3", "tags": ["加班", "摸鱼", "没电", "死鱼眼"],
  "symbol": "regress", "intensity": 2, "mood": "低耗",
  "personas": {"P1": 0.3, "P2": 0.1, "P3": 0.85, "P4": 0.15, "P5": 0.1},
  "negatives": [], "confidence": 0.85, "verdict": "keep"},

 {"file": "06_9ab32826.jpg", **D(["可替代"], 0.8)},

 {"file": "07_10c26970.jpg", **D(["可替代"], 0.8)},

 {"file": "08_8954290c.gif",
  "desc": "复古颜文字喂，群里喊人或者起哄的时候发",
  "category": "P2", "tags": ["喊人", "打招呼", "起哄", "颜文字"],
  "symbol": "rift", "intensity": 2, "mood": "兴奋",
  "personas": {"P1": 0.5, "P2": 0.8, "P3": 0.2, "P4": 0.1, "P5": 0.3},
  "negatives": [], "confidence": 0.8, "verdict": "keep"},

 {"file": "09_50801214.gif",
  "desc": "冷淡地比个赞，勉强认可的时候发",
  "category": "P2", "tags": ["点赞", "认可", "冷淡", "兽耳"],
  "symbol": "regress", "intensity": 2, "mood": "平静",
  "personas": {"P1": 0.55, "P2": 0.6, "P3": 0.15, "P4": 0.2, "P5": 0.3},
  "negatives": [], "confidence": 0.35, "verdict": "unsure"},

 {"file": "10_5829b2bc.jpg", **D(["可替代"], 0.8)},

 {"file": "11_581d1ecb.jpg",
  "desc": "双手合十，拜托别人或者撒娇求人时发",
  "category": "P1", "tags": ["拜托", "撒娇", "祈求", "感谢"],
  "symbol": "regress", "intensity": 2, "mood": "软",
  "personas": {"P1": 0.6, "P2": 0.2, "P3": 0.4, "P4": 0.15, "P5": 0.1},
  "negatives": [], "confidence": 0.35, "verdict": "unsure"},

 {"file": "12_e5037e44.jpg",
  "desc": "事情微妙不好说，探头出来代替回答",
  "category": "P5", "tags": ["不好说", "尴尬", "吃瓜", "留半句"],
  "symbol": "regress", "intensity": 2, "mood": "无语",
  "personas": {"P1": 0.3, "P2": 0.2, "P3": 0.3, "P4": 0.2, "P5": 0.85},
  "negatives": [], "confidence": 0.85, "verdict": "keep"},

 {"file": "13_2c75f779.jpg", **D(["可替代"], 0.8)},

 {"file": "14_34859718.jpg",
  "desc": "被迫加班被画饼，古装打工人自嘲时发",
  "category": "P3", "tags": ["打工人", "加班", "画饼", "自嘲"],
  "symbol": "rift", "intensity": 2, "mood": "无语",
  "personas": {"P1": 0.2, "P2": 0.25, "P3": 0.7, "P4": 0.15, "P5": 0.4},
  "negatives": [], "confidence": 0.35, "verdict": "unsure"},

 {"file": "15_aabbe39d.jpg",
  "desc": "懒人问好全家桶，什么时段打招呼都能发",
  "category": "P1", "tags": ["问好", "打招呼", "早上好", "懒人"],
  "symbol": "rift", "intensity": 2, "mood": "平静",
  "personas": {"P1": 0.8, "P2": 0.65, "P3": 0.2, "P4": 0.1, "P5": 0.2},
  "negatives": [], "confidence": 0.8, "verdict": "keep"},

 {"file": "16_65d2eec3.jpg",
  "desc": "开心到眯眼大笑，被逗乐一起兴奋的时候发",
  "category": "P2", "tags": ["大笑", "开心", "兴奋", "哈哈哈"],
  "symbol": "regress", "intensity": 2, "mood": "兴奋",
  "personas": {"P1": 0.6, "P2": 0.8, "P3": 0.1, "P4": 0.1, "P5": 0.2},
  "negatives": [], "confidence": 0.8, "verdict": "keep"},

 {"file": "17_882d34ea.gif",
  "desc": "面无表情递零食，朋友说饿的时候逗一下",
  "category": "P1", "tags": ["投喂", "零食", "分享", "冷漠"],
  "symbol": "regress", "intensity": 2, "mood": "平静",
  "personas": {"P1": 0.7, "P2": 0.3, "P3": 0.15, "P4": 0.1, "P5": 0.15},
  "negatives": [], "confidence": 0.35, "verdict": "unsure"},

 {"file": "18_dfb4ad31.gif", **D(["无场景"], 0.8)},

 {"file": "19_e4a39044.jpg",
  "desc": "举手投降，认输或者萌混过关的时候发",
  "category": "P1", "tags": ["投降", "认输", "撒娇", "萌混过关"],
  "symbol": "regress", "intensity": 2, "mood": "软",
  "personas": {"P1": 0.7, "P2": 0.2, "P3": 0.25, "P4": 0.2, "P5": 0.1},
  "negatives": [], "confidence": 0.35, "verdict": "unsure"},

 {"file": "20_3feaf2c8.gif",
  "desc": "作揖鸟，拜托或者道歉的时候发，比打字诚恳",
  "category": "P1", "tags": ["拜托", "道歉", "感谢", "作揖"],
  "symbol": "regress", "intensity": 2, "mood": "平静",
  "personas": {"P1": 0.75, "P2": 0.3, "P3": 0.2, "P4": 0.25, "P5": 0.15},
  "negatives": [], "confidence": 0.75, "verdict": "keep"},

 {"file": "21_dc11edbd.jpg", **D(["可替代"], 0.8)},

 {"file": "22_b5cdedcd.jpg",
  "desc": "恭喜发财梗，过年或者调侃祝福时发",
  "category": "P1", "tags": ["恭喜发财", "过年", "祝福", "刘德华"],
  "symbol": "rift", "intensity": 2, "mood": "喜庆",
  "personas": {"P1": 0.7, "P2": 0.55, "P3": 0.15, "P4": 0.1, "P5": 0.15},
  "negatives": [], "confidence": 0.35, "verdict": "unsure"},

 {"file": "23_08ea6e7a.jpg",
  "desc": "震惊到怀疑人生，这不对吧的时候发",
  "category": "P3", "tags": ["震惊", "不对吧", "慌乱", "怀疑人生"],
  "symbol": "regress", "intensity": 2, "mood": "慌",
  "personas": {"P1": 0.2, "P2": 0.2, "P3": 0.75, "P4": 0.15, "P5": 0.25},
  "negatives": [], "confidence": 0.75, "verdict": "keep"},

 {"file": "24_dee2b536.jpg",
  "desc": "写代码写到上头，毒瘾发作的时候发",
  "category": "P2", "tags": ["写代码", "程序员", "上头", "毒瘾发作"],
  "symbol": "rift", "intensity": 2, "mood": "兴奋",
  "personas": {"P1": 0.3, "P2": 0.8, "P3": 0.15, "P4": 0.1, "P5": 0.15},
  "negatives": [], "confidence": 0.8, "verdict": "keep"},

 {"file": "25_126674c6.jpg",
  "desc": "佩奇皱眉装凶，不笑场地拒绝或者不爽",
  "category": "P4", "tags": ["装凶", "不爽", "拒绝", "佩奇"],
  "symbol": "rift", "intensity": 2, "mood": "凶",
  "personas": {"P1": 0.2, "P2": 0.2, "P3": 0.15, "P4": 0.75, "P5": 0.2},
  "negatives": [], "confidence": 0.75, "verdict": "keep"},

 {"file": "26_a3e0cefd.jpg",
  "desc": "装傻逃避问题，我什么都不知道时发",
  "category": "P3", "tags": ["装傻", "逃避", "不知道", "卖萌"],
  "symbol": "regress", "intensity": 2, "mood": "平静",
  "personas": {"P1": 0.45, "P2": 0.2, "P3": 0.65, "P4": 0.15, "P5": 0.2},
  "negatives": [], "confidence": 0.35, "verdict": "unsure"},

 {"file": "27_6277761e.jpg",
  "desc": "被气到咬牙握拳，吃醋不服气的时候发",
  "category": "P1", "tags": ["气到", "咬牙", "吃醋", "不服气"],
  "symbol": "softdef", "intensity": 3, "mood": "炸毛",
  "personas": {"P1": 0.8, "P2": 0.2, "P3": 0.1, "P4": 0.4, "P5": 0.1},
  "negatives": [], "confidence": 0.85, "verdict": "keep"},

 {"file": "28_3300b4a6.jpg", **D(["可替代"], 0.8)},

 {"file": "29_6cf763bf.jpg",
  "desc": "吐舌做鬼脸，犯贱逗人的时候发",
  "category": "P1", "tags": ["做鬼脸", "犯贱", "恶心心", "逗你"],
  "symbol": "rift", "intensity": 2, "mood": "贱",
  "personas": {"P1": 0.65, "P2": 0.4, "P3": 0.15, "P4": 0.15, "P5": 0.2},
  "negatives": [], "confidence": 0.35, "verdict": "unsure"},

 {"file": "30_e4b8099f.jpg",
  "desc": "捧脸期待，等一个好消息的时候发",
  "category": "P2", "tags": ["期待", "许愿", "等消息", "捧脸"],
  "symbol": "regress", "intensity": 2, "mood": "期待",
  "personas": {"P1": 0.55, "P2": 0.7, "P3": 0.2, "P4": 0.1, "P5": 0.2},
  "negatives": [], "confidence": 0.35, "verdict": "unsure"},
]

data = {"part": "partD018", "batch": "2026-10-17", "task": "label",
        "status": "done", "finished_at": TS, "items": items}

# ---- 自检 ----
errs = []
if len(items) != 30:
    errs.append("items != 30")
for it in items:
    v = it["verdict"]
    ps = it["personas"]
    if set(ps.keys()) != {"P1", "P2", "P3", "P4", "P5"}:
        errs.append("%s personas 键不齐" % it["file"])
    hi = [k for k, x in ps.items() if x >= 0.8]
    if len(hi) > 2:
        errs.append("%s 超过两个 P>=0.8" % it["file"])
    if v == "keep":
        if max(ps.values()) < 0.75:
            errs.append("%s keep 但无 P>=0.75" % it["file"])
        if not it["category"]:
            errs.append("%s keep 但无 category" % it["file"])
        if not it["desc"] or len(it["desc"]) > 40:
            errs.append("%s desc 缺失或超 40 字" % it["file"])
    if v == "unsure" and it["confidence"] >= 0.4:
        errs.append("%s unsure 但 confidence>=0.4" % it["file"])
    if v == "drop" and not it["negatives"]:
        errs.append("%s drop 但无 negatives" % it["file"])
    if "name" in it:
        errs.append("%s 残留 name 字段" % it["file"])

n_keep = sum(1 for i in items if i["verdict"] == "keep")
n_unsure = sum(1 for i in items if i["verdict"] == "unsure")
n_drop = sum(1 for i in items if i["verdict"] == "drop")
drop_pct = n_drop / 30.0
if drop_pct < 0.30:
    errs.append("drop 占比 %.1f%% < 30%%" % (drop_pct * 100))

cats = {}
for i in items:
    if i["verdict"] == "keep":
        cats[i["category"]] = cats.get(i["category"], 0) + 1

if errs:
    print("SELFCHECK_FAILED")
    for e in errs:
        print(" -", e)
    raise SystemExit(1)

# ---- 原子写入 ----
tmp = os.path.join(PART, "labels.json.tmp")
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
with open(tmp, "r", encoding="utf-8") as f:
    json.load(f)  # 验证可解析
os.replace(tmp, os.path.join(PART, "labels.json"))

# ---- 写后复读 ----
with open(os.path.join(PART, "labels.json"), "r", encoding="utf-8") as f:
    back = json.load(f)
assert back["status"] == "done" and len(back["items"]) == 30
print("OK status=%s items=%d" % (back["status"], len(back["items"])))
print("partD018 | 30 张 | keep %d (%.0f%%) / unsure %d (%.0f%%) / drop %d (%.0f%%)"
      % (n_keep, n_keep/30*100, n_unsure, n_unsure/30*100, n_drop, drop_pct*100))
print("category(keep): P1 %d, P2 %d, P3 %d, P4 %d, P5 %d"
      % (cats.get("P1", 0), cats.get("P2", 0), cats.get("P3", 0),
         cats.get("P4", 0), cats.get("P5", 0)))
