# -*- coding: utf-8 -*-
"""Write partD006 labels.json atomically + run section-8 self-check."""
import os, json, sys

PART = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partD006"
LABELS = os.path.join(PART, "labels.json")
TMP = LABELS + ".tmp"
FINISHED_AT = "2026-10-19T00:30:00+08:00"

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
    # 01 线稿小猫蜷缩团眠 - 极简低耗，晚安/没电场景，P3 主场
    item("01_a9d6bed4.jpg", "蜷成一团睡着了，说晚安或者自己没电的时候发", "P3",
         ["晚安", "蜷起来", "没电", "睡觉"], "regress", 2, "低耗",
         {"P1": 0.55, "P2": 0.15, "P3": 0.8, "P4": 0.2, "P5": 0.3}, 0.85, "keep"),
    # 02 与 01 为同一张图的 JPEG 重存版（maxdiff 60 压缩噪声）→ 可替代
    drop("02_742a777a.jpg", ["可替代"]),
    # 03 log 冷笑话梗图 - 通用数学双关，无人格主场
    drop("03_a2f61639.jpg", ["可替代"]),
    # 04 全时段问候猫娘 - 群发式问候，稀释手感
    drop("04_b4a30c5f.jpg", ["可替代"]),
    # 05 红瞳张嘴震惊脸 - 无文字通用反应图，同类存量巨大
    drop("05_75f1c1c0.jpg", ["可替代"]),
    # 06 Q版紫瞳「啊这..」- 社交卡壳，P3 弱出口，与 24 同族
    item("06_da2857fb.jpg", "接不上话的时候发，呆脸啊这卡壳现场", "P3",
         ["卡壳", "呆滞", "接不上话", "啊这"], "regress", 2, "无语",
         {"P1": 0.4, "P2": 0.2, "P3": 0.65, "P4": 0.3, "P5": 0.2}, 0.35, "unsure"),
    # 07 蓝发张嘴大笑 - 被逗开心的回应脸，通用萌笑
    item("07_fd41e73d.jpg", "被逗开心的时候发，张嘴大笑的甜度刚好", "P2",
         ["大笑", "开心", "甜", "被逗笑"], "regress", 2, "开心",
         {"P1": 0.5, "P2": 0.65, "P3": 0.15, "P4": 0.1, "P5": 0.2}, 0.35, "unsure"),
    # 08 红色圆形游戏图标 - 无文字无通用场景
    drop("08_264d84f5.png", ["无场景"]),
    # 09 真人 GIF「感到开心就拍拍手」- 语录式尬嗨梗
    drop("09_32f02037.gif", ["可替代"]),
    # 10 粉毛「想当高手……」- 连败自嘲丧，P3 弱出口
    item("10_392d35f5.jpg", "连败自嘲的时候发，想当高手的菜狗发言", "P3",
         ["自嘲", "菜", "连败", "丧"], "rift", 2, "自嘲",
         {"P1": 0.25, "P2": 0.35, "P3": 0.6, "P4": 0.15, "P5": 0.2}, 0.35, "unsure"),
    # 11 召唤狐「实现我100个愿望」- 熟人互损许愿梗，P2 弱出口
    item("11_70a67081.jpg", "熟人互损的时候发，召唤狐要你实现100个愿望", "P2",
         ["互损", "许愿", "起哄", "玩梗"], "rift", 2, "起哄",
         {"P1": 0.45, "P2": 0.6, "P3": 0.15, "P4": 0.2, "P5": 0.25}, 0.35, "unsure"),
    # 12 P脸马里奥锤人分镜 GIF - 抽象互怼梗，存量巨大
    drop("12_c0c53c0f.gif", ["可替代"]),
    # 13 粉发角「我的份呢？」- 傲娇式委屈索取，P1 主场
    item("13_d544bb68.jpg", "东西没分到我的时候发，委屈巴巴问我的份呢", "P1",
         ["委屈", "索要", "撒娇", "分东西"], "regress", 2, "委屈",
         {"P1": 0.8, "P2": 0.3, "P3": 0.25, "P4": 0.35, "P5": 0.15}, 0.85, "keep"),
    # 14 裹被子震惊猫 - 凌晨刷到离谱消息，与 06 同族
    item("14_6ac81630.jpg", "凌晨刷到离谱消息时发，裹着被子的震惊猫", "P3",
         ["震惊", "被窝", "离谱", "凌晨"], "rift", 2, "震惊",
         {"P1": 0.3, "P2": 0.25, "P3": 0.6, "P4": 0.15, "P5": 0.2}, 0.35, "unsure"),
    # 15 抽象小人跳起打人 GIF - 无文字，解读成本高
    drop("15_dcedc9ff.gif", ["可替代"]),
    # 16 小骑士垂头黑血（空洞骑士） - 崩坏坠落视觉化，P3 强出口
    item("16_03d7e32b.gif", "连败到崩的时候发，被虚空吞掉的小骑士", "P3",
         ["崩了", "连败", "撑不住", "坠落"], "rift", 3, "崩坏",
         {"P1": 0.15, "P2": 0.25, "P3": 0.8, "P4": 0.2, "P5": 0.4}, 0.85, "keep"),
    # 17 黑长直脸红张嘴笑 - 被夸被逗的甜笑，与 07 同族
    item("17_2a18ddfc.jpg", "被夸或者被逗笑的时候发，脸红张嘴很甜", "P1",
         ["脸红", "被夸", "甜笑", "开心"], "regress", 2, "甜",
         {"P1": 0.65, "P2": 0.5, "P3": 0.2, "P4": 0.15, "P5": 0.25}, 0.35, "unsure"),
    # 18 黑白线条眯眼小人 - 表情指向不明，说不出场景
    drop("18_02f7094b.jpg", ["无场景"]),
    # 19 黑猫简笔「...」- 无语沉默，P3 主场（保留此张）
    item("19_025c9408.jpg", "无语到不想说话的时候发，黑猫沉默带省略号", "P3",
         ["无语", "沉默", "不想说话", "冷场"], "regress", 2, "沉默",
         {"P1": 0.3, "P2": 0.15, "P3": 0.75, "P4": 0.35, "P5": 0.15}, 0.8, "keep"),
    # 20 与 19 为同一张图的 JPEG 重存版（同尺寸 160x118，maxdiff 82）→ 可替代
    drop("20_3f4a6099.jpg", ["可替代"]),
    # 21 蓝衣小孩抱头「我害怕」- 害怕求壮胆，索取感压分
    item("21_aaeea0f9.jpg", "害怕求壮胆的时候发，抱头缩进被窝嗷呜嗷呜", "P3",
         ["害怕", "求安慰", "缩起来", "壮胆"], "regress", 2, "害怕",
         {"P1": 0.45, "P2": 0.2, "P3": 0.65, "P4": 0.2, "P5": 0.15}, 0.35, "unsure"),
    # 22 系统 emoji 龅牙笑脸 - 表情符号本体，零增量
    drop("22_496cb305.jpg", ["可替代"]),
    # 23 与 24 为同一张图低分辨率版（1024 vs 1080，缩放差异）→ 可替代
    drop("23_8c4e81af.jpg", ["可替代"]),
    # 24 猫耳女孩张嘴呆 - 被惊到卡壳，与 06 同族（保留 1080 高清版）
    item("24_248355c3.jpg", "被惊到接不上话的时候发，猫耳女孩张着嘴呆", "P3",
         ["呆住", "接不上话", "惊到", "卡壳"], "regress", 2, "呆滞",
         {"P1": 0.4, "P2": 0.2, "P3": 0.6, "P4": 0.25, "P5": 0.2}, 0.35, "unsure"),
    # 25 平淡脸校服女孩 - 无情绪指向，想不出配文
    drop("25_00165e07.jpg", ["无场景"]),
    # 26 3D emoji 喝酒 GIF - 起哄买醉，无主场
    drop("26_0f9d7af7.gif", ["可替代"]),
    # 27 初音 Q 版水汪汪恳求 - 撒娇求放过，与 13 同族
    item("27_8fd3782b.jpg", "撒娇求放过的时候发，水汪汪眼举手恳求", "P1",
         ["撒娇", "求放过", "恳求", "卖萌"], "regress", 2, "撒娇",
         {"P1": 0.65, "P2": 0.3, "P3": 0.2, "P4": 0.25, "P5": 0.2}, 0.35, "unsure"),
    # 28 狗戴帽抱玩偶 - 纯卖萌无文字，说不出场景
    drop("28_e8739256.jpg", ["可替代"]),
    # 29 猫娘头顶三花猫「ひま」- 闲了求陪伴信号
    item("29_347e9c3d.jpg", "闲得发霉想找人陪的时候发，头顶猫的好闲", "P1",
         ["好闲", "求陪", "找人玩", "待机"], "regress", 2, "闲",
         {"P1": 0.6, "P2": 0.25, "P3": 0.5, "P4": 0.15, "P5": 0.2}, 0.35, "unsure"),
    # 30 鸣人特写「大跌吧呦」- 火影空耳老梗，存量巨大
    drop("30_4cbe74ef.jpg", ["可替代"]),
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
        if len(it["desc"]) > 40:
            errors.append(f"{it['file']}: desc too long")
    if it["verdict"] == "drop":
        if not it["negatives"]:
            errors.append(f"{it['file']}: drop without negatives")

drop_pct = len(drops) / n * 100
if drop_pct < 30:
    errors.append(f"drop ratio {drop_pct:.0f}% < 30%, must redo")

# file list must match original labels.json exactly
with open(LABELS, "r", encoding="utf-8") as f:
    orig = json.load(f)
orig_files = [x["file"] for x in orig["items"]]
if [x["file"] for x in items] != orig_files:
    errors.append("file list mismatch vs original labels.json")

if errors:
    print("SELF-CHECK FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

# ---------- atomic write ----------
doc = {
    "part": "partD006",
    "batch": orig.get("batch", "2026-10-17"),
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
print(f"partD006 | {n} 张 | keep {len(keep)} ({len(keep)/n*100:.0f}%) / "
      f"unsure {len(unsure)} ({len(unsure)/n*100:.0f}%) / "
      f"drop {len(drops)} ({drop_pct:.0f}%) | {cats}")
print("self-check passed; labels.json written and re-parsed OK")
