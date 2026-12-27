# -*- coding: utf-8 -*-
"""partC068 标注写回：原子写 labels.json（先 tmp 验证再 rename，写完重读验证）"""
import json, os
from datetime import datetime, timezone, timedelta

PART = r"C:\Users\tianming\Desktop\test\picture-awa-manual\Emoji\partC068"
LABELS = os.path.join(PART, "labels.json")


def zero():
    return {"P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0}


def drop(file, reason, conf=0.1):
    return {
        "file": file, "desc": "", "category": "", "tags": [],
        "symbol": "", "intensity": 0, "mood": "",
        "personas": zero(), "negatives": [reason],
        "confidence": conf, "verdict": "drop",
    }


items = [
    # 01 睡猫「晚安咪」：道晚安场景独立，regress 收尾工具
    {"file": "01_912b2831.jpg",
     "desc": "聊到很晚要收尾时说晚安，比打字更软",
     "category": "P3",
     "tags": ["晚安", "收尾", "睡觉"],
     "symbol": "regress", "intensity": 2, "mood": "低耗",
     "personas": {"P1": 0.3, "P2": 0.1, "P3": 0.85, "P4": 0.2, "P5": 0.3},
     "negatives": [], "confidence": 0.85, "verdict": "keep"},
    # 02 蘑菇头「来呀来呀」：起哄族与 24 功能重叠，无增量
    drop("02_c19db0fd.gif", "可替代"),
    # 03 金毛「是吗」：求证族与 08 重叠，且狗图款更泛滥
    drop("03_2e5cb6a3.png", "可替代"),
    # 04 绿玩偶「嘿嘿~」：暗爽期待，眼放光藏不住
    {"file": "04_1945c7ce.gif",
     "desc": "暗爽或期待点什么的时候发，眼放光藏不住事",
     "category": "P2",
     "tags": ["暗爽", "期待", "坏笑"],
     "symbol": "regress", "intensity": 2, "mood": "兴奋",
     "personas": {"P1": 0.5, "P2": 0.8, "P3": 0.1, "P4": 0.1, "P5": 0.2},
     "negatives": [], "confidence": 0.8, "verdict": "keep"},
    # 05 鸭子「午好鸭~」：问候可用但记忆点一般
    {"file": "05_5361b782.jpg",
     "desc": "午间随便打个招呼，轻松刷个存在感",
     "category": "P1",
     "tags": ["问候", "午间", "打招呼"],
     "symbol": "regress", "intensity": 1, "mood": "平静",
     "personas": {"P1": 0.6, "P2": 0.5, "P3": 0.2, "P4": 0.1, "P5": 0.2},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 06 UP! 按钮：聊天里想不出非它不可的场合
    drop("06_017a9b8a.png", "可替代", 0.2),
    # 07 吃吃吃：干饭场景具体但同类款多
    {"file": "07_bb97d2e0.gif",
     "desc": "干饭或者看到好吃的时发，馋得明明白白",
     "category": "P2",
     "tags": ["干饭", "馋", "吃饭"],
     "symbol": "regress", "intensity": 2, "mood": "兴奋",
     "personas": {"P1": 0.4, "P2": 0.65, "P3": 0.2, "P4": 0.1, "P5": 0.1},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 08 蓝发「真的吗」：求证瞬间眼睛先亮，比 03 狗图增量大
    {"file": "08_d45c386e.jpg",
     "desc": "听到好消息下意识求证，眼睛先亮了",
     "category": "P2",
     "tags": ["求证", "惊讶", "八卦"],
     "symbol": "regress", "intensity": 2, "mood": "兴奋",
     "personas": {"P1": 0.4, "P2": 0.75, "P3": 0.1, "P4": 0.1, "P5": 0.2},
     "negatives": [], "confidence": 0.75, "verdict": "keep"},
    # 09「有意思」：阴阳圈层梗，看破留半句
    {"file": "09_b467fe43.jpg",
     "desc": "看破但不想说破，甩三个字让对方自己品",
     "category": "P5",
     "tags": ["阴阳", "看破", "留半句"],
     "symbol": "rift", "intensity": 2, "mood": "无语",
     "personas": {"P1": 0.2, "P2": 0.3, "P3": 0.3, "P4": 0.3, "P5": 0.7},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 10 小女孩「?」：问号脸同款泛滥，没增量
    drop("10_957cb6f6.gif", "可替代"),
    # 11 小猫「好叭」：无奈答应，不吵不闹的轻委屈
    {"file": "11_76303680.png",
     "desc": "被拒绝或者无奈答应的时候发，不吵不闹",
     "category": "P3",
     "tags": ["委屈", "妥协", "轻低落"],
     "symbol": "regress", "intensity": 2, "mood": "低耗",
     "personas": {"P1": 0.3, "P2": 0.1, "P3": 0.75, "P4": 0.3, "P5": 0.1},
     "negatives": [], "confidence": 0.7, "verdict": "keep"},
    # 12「查看细节」：较真审视，观察面工具
    {"file": "12_aa438127.gif",
     "desc": "较真的时候逐条审视，用放大镜看你说了什么",
     "category": "P5",
     "tags": ["较真", "审视", "观察"],
     "symbol": "rift", "intensity": 2, "mood": "平静",
     "personas": {"P1": 0.2, "P2": 0.3, "P3": 0.2, "P4": 0.5, "P5": 0.6},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 13「大脑空空」：宕机摆烂，P3 高耗出口
    {"file": "13_47441dd8.jpg",
     "desc": "脑子宕机不想思考的时候发，摆烂得理直气壮",
     "category": "P3",
     "tags": ["摆烂", "宕机", "没电"],
     "symbol": "regress", "intensity": 2, "mood": "低耗",
     "personas": {"P1": 0.3, "P2": 0.3, "P3": 0.8, "P4": 0.2, "P5": 0.1},
     "negatives": [], "confidence": 0.8, "verdict": "keep"},
    # 14「嗯哼~」：求表扬小傲娇，P1 撒娇工具
    {"file": "14_115626e2.jpg",
     "desc": "做完小事求表扬的时候发，傲娇地挑下眉",
     "category": "P1",
     "tags": ["求夸", "傲娇", "得意"],
     "symbol": "regress", "intensity": 2, "mood": "得意",
     "personas": {"P1": 0.75, "P2": 0.4, "P3": 0.1, "P4": 0.3, "P5": 0.1},
     "negatives": [], "confidence": 0.7, "verdict": "keep"},
    # 15「带不动」：认命放弃，够用但不一发入魂
    {"file": "15_10900421.gif",
     "desc": "队友带不动干脆认命的时候发，放弃得很大声",
     "category": "P3",
     "tags": ["放弃", "无奈", "带不动"],
     "symbol": "rift", "intensity": 2, "mood": "无语",
     "personas": {"P1": 0.2, "P2": 0.2, "P3": 0.6, "P4": 0.2, "P5": 0.3},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 16 熊猫头「当真?」：求证族已有 08，熊猫头款泛滥
    drop("16_becc694e.jpg", "可替代"),
    # 17 无语小孩「。。。：沉默回应，P3 独立出口
    {"file": "17_22b8150c.gif",
     "desc": "被雷到说不出话的时候发，沉默就是全部回应",
     "category": "P3",
     "tags": ["无语", "沉默", "懒得说"],
     "symbol": "regress", "intensity": 2, "mood": "无语",
     "personas": {"P1": 0.2, "P2": 0.1, "P3": 0.8, "P4": 0.3, "P5": 0.2},
     "negatives": [], "confidence": 0.8, "verdict": "keep"},
    # 18 打卡签到：功能图标，对话里没有场景
    drop("18_252453ca.gif", "无场景"),
    # 19 黄油熊「上号上号」：点火邀约，P2 典型场景
    {"file": "19_9cba25f5.jpg",
     "desc": "催朋友上号开黑的时候发，躺着都要把人摇起来",
     "category": "P2",
     "tags": ["催更", "上号", "点火"],
     "symbol": "regress", "intensity": 3, "mood": "兴奋",
     "personas": {"P1": 0.5, "P2": 0.8, "P3": 0.1, "P4": 0.1, "P5": 0.1},
     "negatives": [], "confidence": 0.8, "verdict": "keep"},
    # 20 熊出没「什么东西」：嫌弃吐槽类可替代款太多
    drop("20_eb278de7.jpg", "可替代"),
    # 21 NO!：拒绝干脆但缺温柔底，P4 不到 keep 线
    {"file": "21_306e9eff.gif",
     "desc": "干脆拒绝不想继续的话题，一个字不带商量",
     "category": "P4",
     "tags": ["拒绝", "划界", "不行"],
     "symbol": "neutral", "intensity": 2, "mood": "平静",
     "personas": {"P1": 0.1, "P2": 0.2, "P3": 0.2, "P4": 0.6, "P5": 0.2},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 22 熊猫头「元旦」：时效梗，通用性差
    drop("22_96a638ab.png", "可替代"),
    # 23 小女孩「哎~」：轻低落族已有 11/17，功能重叠
    drop("23_19ec746c.jpg", "可替代"),
    # 24 熊「来来来」：招手招呼，起哄族留这张（比 02 通用）
    {"file": "24_fe5fc2e5.gif",
     "desc": "招呼朋友过来看热闹，手已经在招了",
     "category": "P2",
     "tags": ["招呼", "起哄", "来啊"],
     "symbol": "rift", "intensity": 2, "mood": "兴奋",
     "personas": {"P1": 0.5, "P2": 0.75, "P3": 0.1, "P4": 0.1, "P5": 0.1},
     "negatives": [], "confidence": 0.7, "verdict": "keep"},
    # 25 小埋「对的」：附议族与 27 重叠
    drop("25_aa658b9a.gif", "可替代"),
    # 26 柯基「我***」：破防梗常见，五维全平庸
    drop("26_7af8ee70.jpg", "可替代"),
    # 27「就是就是」：附议认同，生动但差一口气
    {"file": "27_8416fc73.gif",
     "desc": "疯狂附议朋友的观点，脸红脖子粗地点头",
     "category": "P2",
     "tags": ["附议", "认同", "点头"],
     "symbol": "regress", "intensity": 2, "mood": "兴奋",
     "personas": {"P1": 0.4, "P2": 0.7, "P3": 0.1, "P4": 0.1, "P5": 0.1},
     "negatives": [], "confidence": 0.35, "verdict": "unsure"},
    # 28「嗯」章：平庸区间，有它不多没它不少
    drop("28_a8335e50.jpg", "可替代"),
    # 29 睡猪「晚安」：晚安族已有 01 睡猫更萌
    drop("29_12027a8f.jpg", "可替代"),
    # 30 流泪猫「呜呜呜」：假哭撒娇，P1 安全失控工具
    {"file": "30_0f8c67b3.jpg",
     "desc": "假哭撒娇的时候发，眼泪是工具人是真的",
     "category": "P1",
     "tags": ["假哭", "撒娇", "委屈"],
     "symbol": "regress", "intensity": 2, "mood": "委屈",
     "personas": {"P1": 0.75, "P2": 0.2, "P3": 0.4, "P4": 0.1, "P5": 0.1},
     "negatives": [], "confidence": 0.7, "verdict": "keep"},
]

# ---- 自检 ----
assert len(items) == 30, "张数不对"
files = [it["file"] for it in items]
assert len(set(files)) == 30, "文件名重复"
for it in items:
    p = it["personas"]
    assert set(p.keys()) == {"P1", "P2", "P3", "P4", "P5"}, it["file"] + " personas 键不全"
    n_high = sum(1 for v in p.values() if v >= 0.8)
    assert n_high <= 2, it["file"] + " 超过两个 P>=0.8"
    if it["verdict"] == "keep":
        assert max(p.values()) >= 0.75, it["file"] + " keep 但没有 P>=0.75"
        assert it["category"] == max(p, key=p.get), it["file"] + " category 与最高分不符"
        assert 1 <= len(it["desc"]) <= 40, it["file"] + " desc 长度"
        assert 2 <= len(it["tags"]) <= 5, it["file"] + " tags 数量"
    if it["verdict"] == "drop":
        assert it["negatives"], it["file"] + " drop 缺 negatives 原因"
    if it["verdict"] == "unsure":
        assert it["confidence"] < 0.4, it["file"] + " unsure 的 confidence 应低于 0.4"

k = sum(1 for it in items if it["verdict"] == "keep")
u = sum(1 for it in items if it["verdict"] == "unsure")
d = sum(1 for it in items if it["verdict"] == "drop")
assert d >= 9, "drop 不足 30%"
assert 8 <= k <= 12, "keep 超出预期区间"
assert 6 <= u <= 10, "unsure 超出预期区间"
print("自检通过: keep %d / unsure %d / drop %d" % (k, u, d))

# ---- 原子写回 ----
now = datetime.now(timezone(timedelta(hours=8)))
doc = {
    "part": "partC068",
    "batch": "2026-10-17",
    "task": "label",
    "status": "done",
    "finished_at": now.strftime("%Y-%m-%dT%H:%M:%S+08:00"),
    "items": items,
}

tmp = LABELS + ".tmp"
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
# tmp 必须能 JSON.parse
with open(tmp, "r", encoding="utf-8") as f:
    json.load(f)
os.replace(tmp, LABELS)
# 写完重读验证
with open(LABELS, "r", encoding="utf-8") as f:
    back = json.load(f)
assert back["status"] == "done" and len(back["items"]) == 30
print("写回完成: %s | %s | %d items" % (back["part"], back["finished_at"], len(back["items"])))
