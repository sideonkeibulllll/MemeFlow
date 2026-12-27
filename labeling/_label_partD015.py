import json, os

part = "partD015"
path = os.path.join(r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji", part, "labels.json")
tmp = path + ".tmp"

def zero():
    return {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0}

def drop_item(f, reason, conf):
    return {
        "file": f, "desc": "", "category": "", "tags": [], "symbol": "",
        "intensity": 0, "mood": "", "personas": zero(),
        "negatives": [reason], "confidence": conf, "verdict": "drop",
    }

def keep_unsure(f, desc, category, tags, symbol, intensity, mood, personas, negatives, conf, verdict):
    return {
        "file": f, "desc": desc, "category": category, "tags": tags,
        "symbol": symbol, "intensity": intensity, "mood": mood,
        "personas": personas, "negatives": negatives,
        "confidence": conf, "verdict": verdict,
    }

items = [
    keep_unsure("01_355a74d5.gif", "快撑不住又不想说的时候，发这个咬牙忍耐脸", "P3",
        ["没电", "忍耐", "委屈", "快撑不住"], "regress", 2, "低耗",
        {"P1": 0.45, "P2": 0.1, "P3": 0.8, "P4": 0.3, "P5": 0.15}, [], 0.85, "keep"),
    keep_unsure("02_3e01defa.jpg", "笑眯眯跟你讲道理，手已经摸上砖头了，硬话软说时发", "P4",
        ["讲道理", "划界", "威胁", "不笑场地拒绝"], "softdef", 3, "炸毛",
        {"P1": 0.7, "P2": 0.2, "P3": 0.1, "P4": 0.85, "P5": 0.15}, [], 0.9, "keep"),
    keep_unsure("03_7635a0ca.gif", "看到厉害的东西捂嘴惊叹，这么强？用来接对方的战绩", "P2",
        ["惊叹", "兴奋", "这么强", "星星眼"], "regress", 3, "兴奋",
        {"P1": 0.5, "P2": 0.85, "P3": 0.05, "P4": 0.1, "P5": 0.3}, [], 0.85, "keep"),
    keep_unsure("04_11ab2bcf.jpg", "被问到无语的问题，发这只呆猫表示脑子停机了", "P3",
        ["呆滞", "无语", "脑子停机"], "regress", 2, "无语",
        {"P1": 0.3, "P2": 0.2, "P3": 0.6, "P4": 0.35, "P5": 0.2}, [], 0.35, "unsure"),
    drop_item("05_07d1466d.gif", "可替代", 0.8),
    keep_unsure("06_37cc36c2.jpg", "画面发光又安静，想认真说点什么或者告别时发", "P5",
        ["安静", "发光", "认真", "告别"], "neutral", 3, "平静",
        {"P1": 0.3, "P2": 0.2, "P3": 0.3, "P4": 0.15, "P5": 0.7}, [], 0.35, "unsure"),
    keep_unsure("07_113f9194.jpg", "死鱼眼一字嘴，遇到无语的事懒得吐槽时发", "P3",
        ["无语", "死鱼眼", "懒得说"], "regress", 2, "无语",
        {"P1": 0.3, "P2": 0.15, "P3": 0.6, "P4": 0.4, "P5": 0.35}, [], 0.35, "unsure"),
    drop_item("08_1e8da1b9.jpg", "可替代", 0.8),
    keep_unsure("09_ba59d779.gif", "自言自语没人接的时候发，欢迎自己上线", "P3",
        ["独角戏", "自嘲", "没人理"], "neutral", 2, "自嘲",
        {"P1": 0.3, "P2": 0.2, "P3": 0.65, "P4": 0.2, "P5": 0.4}, [], 0.35, "unsure"),
    drop_item("10_35428d92.gif", "可替代", 0.8),
    keep_unsure("11_31ceb7ba.jpg", "被逗急了又不好意思发作，发这个不许朝我扔番茄", "P1",
        ["委屈", "撒娇", "别欺负我"], "regress", 2, "委屈",
        {"P1": 0.7, "P2": 0.2, "P3": 0.4, "P4": 0.5, "P5": 0.1}, [], 0.35, "unsure"),
    drop_item("12_49222264.gif", "可替代", 0.8),
    keep_unsure("13_96a06e3b.jpg", "对着离谱操作汗颜，闭眼问号脸表示服了", "P3",
        ["汗颜", "服了", "问号"], "regress", 2, "无语",
        {"P1": 0.25, "P2": 0.15, "P3": 0.6, "P4": 0.35, "P5": 0.3}, [], 0.35, "unsure"),
    keep_unsure("14_5fed2726.gif", "群里开始吃瓜，发这只端爆米花的鸟表示我旁观", "P5",
        ["吃瓜", "围观", "旁观"], "rift", 2, "围观",
        {"P1": 0.2, "P2": 0.3, "P3": 0.3, "P4": 0.15, "P5": 0.65}, [], 0.35, "unsure"),
    keep_unsure("15_5fd28dc0.gif", "给自己或者对方打气，握拳说加油的时候发", "P2",
        ["加油", "打气", "振作"], "regress", 2, "兴奋",
        {"P1": 0.45, "P2": 0.6, "P3": 0.15, "P4": 0.2, "P5": 0.2}, [], 0.35, "unsure"),
    keep_unsure("16_d34d6a44.gif", "馋了或者吃到好吃的，发这个眼巴巴吃东西的脸", "P2",
        ["想吃", "馋", "吃东西"], "regress", 1, "委屈",
        {"P1": 0.35, "P2": 0.55, "P3": 0.2, "P4": 0.1, "P5": 0.15}, [], 0.35, "unsure"),
    drop_item("17_ce39bb45.jpg", "无场景", 0.7),
    keep_unsure("18_2e7a5547.jpg", "听到迷惑发言，发这个歪头疑惑脸表示没听懂", "P3",
        ["疑惑", "问号", "没听懂"], "neutral", 2, "无语",
        {"P1": 0.2, "P2": 0.15, "P3": 0.6, "P4": 0.3, "P5": 0.35}, [], 0.35, "unsure"),
    drop_item("19_536ef6f0.jpg", "可替代", 0.75),
    drop_item("20_f3805f91.jpg", "可替代", 0.8),
    keep_unsure("21_5328dc78.gif", "指着人点名的时候发，就你了，接话专用", "P4",
        ["点名", "就是你", "指人"], "regress", 2, "平静",
        {"P1": 0.3, "P2": 0.4, "P3": 0.15, "P4": 0.55, "P5": 0.2}, [], 0.35, "unsure"),
    drop_item("22_b05b9c37.gif", "可替代", 0.8),
    keep_unsure("23_b775eb50.gif", "有些话不想说太满，发这只闭眼平静的线条兔", "P5",
        ["平静", "留半句", "淡然"], "regress", 1, "平静",
        {"P1": 0.25, "P2": 0.15, "P3": 0.5, "P4": 0.25, "P5": 0.6}, [], 0.35, "unsure"),
    keep_unsure("24_1f89469d.jpg", "想要抱抱或者安慰人的时候，发这对抱在一起的企鹅", "P1",
        ["抱抱", "安慰", "贴贴"], "regress", 2, "低耗",
        {"P1": 0.65, "P2": 0.3, "P3": 0.5, "P4": 0.25, "P5": 0.3}, [], 0.35, "unsure"),
    keep_unsure("25_947a2a2c.gif", "被摸头或者想求摸头时发，脸红期待的小手势", "P1",
        ["摸头", "求摸摸", "脸红"], "regress", 2, "兴奋",
        {"P1": 0.7, "P2": 0.4, "P3": 0.2, "P4": 0.15, "P5": 0.25}, [], 0.35, "unsure"),
    keep_unsure("26_3dd0a714.jpg", "赞同或者鼓励对方，发这个闭眼点赞的蓝毛歌姬", "P2",
        ["点赞", "赞同", "鼓励"], "regress", 2, "兴奋",
        {"P1": 0.45, "P2": 0.65, "P3": 0.1, "P4": 0.15, "P5": 0.2}, [], 0.35, "unsure"),
    drop_item("27_eaf9ad17.jpg", "可替代", 0.8),
    drop_item("28_6509c75f.jpg", "可替代", 0.8),
    drop_item("29_1e86a57f.jpg", "太吵", 0.75),
    drop_item("30_3ef00ee5.gif", "可替代", 0.8),
]

data = {
    "part": part,
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": "2026-10-19T00:43:00+08:00",
    "items": items,
}

# atomic write: tmp -> validate -> rename
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

with open(tmp, "r", encoding="utf-8") as f:
    parsed = json.load(f)

assert len(parsed["items"]) == 30
os.replace(tmp, path)
print("written ok")

# stats
keep = sum(1 for i in items if i["verdict"] == "keep")
unsure = sum(1 for i in items if i["verdict"] == "unsure")
drop = sum(1 for i in items if i["verdict"] == "drop")
cats = {}
for i in items:
    if i["category"]:
        cats[i["category"]] = cats.get(i["category"], 0) + 1
print(f"keep {keep} ({keep/30*100:.0f}%) / unsure {unsure} ({unsure/30*100:.0f}%) / drop {drop} ({drop/30*100:.0f}%)")
print("cats:", {k: cats.get(k, 0) for k in ["P1", "P2", "P3", "P4", "P5"]})
