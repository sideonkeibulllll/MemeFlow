# -*- coding: utf-8 -*-
"""partD028 打标（按 Emoji/LABELING_PROMPT.md 2026-10-19 极简契约）"""
import json, os
from datetime import datetime, timezone, timedelta

PART = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Emoji", "partD028")

K = lambda f, d, c, s, m, i, t: {
    "file": f, "verdict": "keep", "desc": d, "category": c,
    "symbol": s, "mood": m, "intensity": i, "tags": t,
}
D = lambda f, w: {"file": f, "verdict": "drop", "why": w}

items = [
    D("01_ce6c2bef.jpg", "不是我的东西"),          # 真人照
    K("02_b68c756f.jpg", "顶不住，红温了", "P2", "regress", "害羞", 2, ["红温", "可爱", "害羞"]),
    K("03_ec7635ab.jpg", "已躺平，只想睡觉", "P3", "regress", "摆烂", 2, ["摆烂", "睡觉", "没电"]),
    D("04_49aeb6a6.jpg", "不是我的东西"),          # 实猫素材，糊
    D("05_21c73e4c.jpg", "显得廉价"),              # 黄腔拼音梗
    K("06_1c0b756e.jpg", "眼睛湿润了", "P1", "regress", "泪目", 1, ["泪目", "感动", "柔软"]),
    D("07_ad5ffb1b.gif", "不是我的东西"),          # 真人GIF
    K("08_d7d5e8d7.jpg", "你这小日子有判头了", "P2", "rift", "调侃", 2, ["谐音梗", "损友", "抽象"]),
    D("09_ae9af565.jpg", "不是我的东西"),          # 聊天截图
    K("10_bdef0ee6.jpg", "别不理我", "P3", "regress", "委屈", 1, ["委屈", "低落", "安静"]),
    D("11_8beddb16.jpg", "不值得发"),              # 与10同一张
    D("12_d5067b0b.jpg", "不值得发"),              # 通用反应无增量
    K("13_cc9a6c4b.jpg", "睡着啦，勿扰", "P3", "regress", "安详", 1, ["安睡", "治愈", "毛毛虫"]),
    K("14_a7808165.jpg", "别生气，我马上到", "P1", "regress", "着急", 2, ["着急", "赶来", "泪目"]),
    D("15_fd8b3f01.gif", "不值得发"),              # generic躺平blob，与03重复
    D("16_d34f0e93.gif", "不是我的东西"),          # MC Steve游戏素材
    D("17_3fc65dfe.jpg", "不值得发"),              # 简笔涂鸦无特点
    D("18_93ea6167.gif", "不值得发"),              # 团着睡，与13功能重复
    K("19_b41e453d.jpg", "你完了", "P4", "regress", "生气", 2, ["生气", "盯上", "红眼"]),
    D("20_75645dc6.jpg", "不是我的东西"),          # 游戏素材+两字
    K("21_7edde03a.gif", "然后呢，展开说说", "P1", "regress", "期待", 2, ["期待", "凑近", "好奇"]),
    K("22_8bafa2db.jpg", "太感人了，哭哭", "P1", "regress", "感动", 2, ["感动", "泪目", "哭哭"]),
    K("23_cefa6951.jpg", "别拦我，我要尖叫", "P2", "rift", "发疯", 2, ["尖叫", "发疯", "减肥"]),
    K("24_9d26969d.jpg", "看我的，稳了", "P2", "regress", "自信", 2, ["wink", "稳了", "自信"]),
    D("25_39ee7e29.jpg", "不值得发"),              # 低幼IP吃瓜，说不出好在哪
    K("26_bee2f4da.jpg", "在吗在吗", "P1", "regress", "撒娇", 2, ["撒娇", "呼叫", "喵"]),
    D("27_89fd3837.jpg", "不是我的东西"),          # 糊
    D("28_22dbe30e.jpg", "不是我的东西"),          # 糊
    K("29_f332124d.jpg", "别管我，就看看", "P3", "regress", "害羞", 1, ["路过", "溜了", "害羞"]),
    D("30_eeb8fecb.jpg", "不是我的东西"),          # 实鸟素材
]

# 校验：文件齐全、desc 不重复、≤20字
old = json.load(open(os.path.join(PART, "labels.json"), encoding="utf-8"))
old_files = [i["file"] for i in old["items"]]
assert [i["file"] for i in items] == old_files, "文件顺序/数量对不上"
keeps = [i for i in items if i["verdict"] == "keep"]
descs = [i["desc"] for i in keeps]
assert len(set(descs)) == len(descs), "desc 重复"
for i in keeps:
    assert len(i["desc"]) <= 20, i["desc"]
    assert i["category"] in ("P1", "P2", "P3", "P4", "P5")
    assert i["symbol"] in ("regress", "rift", "softdef", "neutral")
    assert i["intensity"] in (1, 2, 3)
for i in items:
    if i["verdict"] == "drop":
        assert i["why"] in ("不是我的东西", "不值得发", "显得廉价", "我会犹豫")

now = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%dT%H:%M:%S+08:00")
out = {
    "part": old["part"],
    "batch": old["batch"],
    "task": old["task"],
    "status": "done",
    "finished_at": now,
    "items": items,
}
tmp = os.path.join(PART, "labels.json.tmp")
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
    f.write("\n")
os.replace(tmp, os.path.join(PART, "labels.json"))
print("partD028 | %d 张 | keep %d / drop %d" % (len(items), len(keeps), len(items) - len(keeps)))
