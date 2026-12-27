# -*- coding: utf-8 -*-
"""partC060 打标脚本。判重结论：15/16 为同动画不同分辨率（均值差 7，仅 2% 像素差异），
且节日祝福图本身无增量，两个都按可替代 drop。分布目标：keep 8~12 / unsure 6~10 / drop 10~16。
"""
import json, datetime, os

def item(file, verdict, desc='', category='', tags=None, symbol='', intensity=0, mood='', personas=(0,0,0,0,0), negatives=None, confidence=0.85):
    return {
        'file': file, 'desc': desc, 'category': category,
        'tags': list(tags) if tags else [],
        'symbol': symbol, 'intensity': intensity, 'mood': mood,
        'personas': {'P1': personas[0], 'P2': personas[1], 'P3': personas[2], 'P4': personas[3], 'P5': personas[4]},
        'negatives': list(negatives) if negatives else [],
        'confidence': confidence,
        'verdict': verdict
    }

def drop(file, why, conf=0.85):
    return item(file, 'drop', negatives=[why], confidence=conf)

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).replace(microsecond=0).isoformat()

items = [
 # ---- keep 12 ----
 item('02_7b93ddee.gif','keep','被逗急了假装咬人，嗷呜一口又不会真咬','P1',['假装凶','撒娇','嗷呜'],'regress',2,'卖萌',(0.82,0.2,0.1,0.3,0.2),[],0.85),
 item('03_a7543913.gif','keep','整只猫瘫在碗里不想动，耍赖宣布今天罢工','P3',['躺平','耍赖','卖萌'],'regress',2,'低耗',(0.55,0.15,0.78,0.2,0.15),[],0.8),
 item('05_f7e9311a.jpg','keep','真心说谢谢的时候发，比干巴巴两个字软多了','P1',['道谢','爱心','礼貌'],'regress',2,'温柔',(0.8,0.25,0.1,0.3,0.2),[],0.85),
 item('11_75e8c4cc.gif','keep','看破不说破的时候发，意味深长地哼一声','P5',['看破不说破','意味深长','围观'],'rift',2,'看破',(0.15,0.35,0.1,0.25,0.8),[],0.8),
 item('13_fa4eb86e.jpg','keep','在群里暗中围观的时候发，探头杀一个','P5',['暗中观察','探头','围观'],'regress',2,'暗中观察',(0.55,0.2,0.15,0.1,0.75),[],0.7),
 item('17_4e9dbf91.jpg','keep','撒娇求放过的时候发，假哭谁顶得住啊','P1',['卖萌','求饶','假哭'],'regress',2,'撒娇',(0.78,0.15,0.35,0.2,0.15),[],0.8),
 item('19_da75d4c3.jpg','keep','憋着坏笑看热闹的时候发，一个嘿嘿顶一万句','P2',['憋笑','看乐子','不怀好意'],'rift',2,'使坏',(0.3,0.75,0.15,0.15,0.55),[],0.7),
 item('24_33992546.jpg','keep','加班加到呜嘤呜嘤，用猫叫伪装自己的崩溃','P3',['加班','呜嘤','绷不住'],'regress',2,'卖惨',(0.5,0.15,0.75,0.1,0.15),[],0.75),
 item('26_6a3b2271.jpg','keep','看到吃的眼睛发直，饭点没到先嚎一声','P2',['饿了','干饭','眼睛发直'],'regress',2,'兴奋',(0.3,0.78,0.15,0.1,0.15),[],0.8),
 item('27_c64d59de.jpg','keep','出个门回来冒个泡，冷场了用这个接上','P3',['回来了','冒泡','冷场'],'rift',2,'回归',(0.35,0.3,0.78,0.15,0.2),[],0.8),
 item('28_cf71aee5.gif','keep','看到离谱操作冷静发问，一个为什么顶回去','P5',['质疑','问号','离谱'],'rift',2,'冷静',(0.15,0.3,0.15,0.4,0.75),[],0.7),
 item('30_bb3222a9.png','keep','被关心了嘴硬说没事，眼眶都红了还装','P1',['嘴硬','装没事','委屈'],'regress',2,'嘴硬',(0.75,0.15,0.55,0.25,0.15),[],0.75),
 # ---- unsure 8（三问都过但最高分 0.6~0.74）----
 item('06_6299268e.gif','unsure','睡前跟人道晚安的时候发，温度刚好不越界','P1',['晚安','睡前','好梦'],'regress',2,'温柔',(0.72,0.15,0.35,0.2,0.3),[],0.45),
 item('10_9e97d4ed.jpg','unsure','聊到一半想开溜的时候发，比已读不回体面','P3',['开溜','撤退','不聊了'],'rift',2,'撤退',(0.25,0.4,0.72,0.15,0.25),[],0.45),
 item('12_29da566e.jpg','unsure','被迷惑发言整无语的时候发，替大家问一句','P5',['无语','嫌弃','问号'],'regress',2,'无语',(0.2,0.3,0.2,0.55,0.6),[],0.45),
 item('14_37e5a4c0.png','unsure','被哄开心了又不好意思，红着脸回一个开心','P1',['开心','害羞','被哄好'],'regress',2,'开心',(0.72,0.35,0.15,0.2,0.25),[],0.45),
 item('20_960bef35.gif','unsure','下午主动打招呼的时候发，顺手开启一个话题','P1',['下午好','问候','打招呼'],'regress',2,'打招呼',(0.72,0.3,0.15,0.15,0.2),[],0.45),
 item('21_5ee26903.jpg','unsure','事情办成了自我表扬，或者反讽地说声完美','P2',['完美','搞定','反讽'],'rift',2,'得意',(0.3,0.7,0.15,0.2,0.45),[],0.45),
 item('23_f9e757ee.png','unsure','对离谱操作啧一声，表示我在看但我不说','P5',['啧啧','侧目','围观'],'rift',2,'看戏',(0.2,0.35,0.15,0.4,0.68),[],0.45),
 item('29_771f2310.jpg','unsure','被说傲慢的时候发，顺势认领耍一个拽','P2',['傲慢','认领','拱火'],'rift',2,'耍拽',(0.3,0.65,0.15,0.2,0.4),[],0.45),
 # ---- drop 10 ----
 drop('01_5ec4acfe.png','可替代'),                                  # 熊猫头"来"，同家族图过量
 item('04_c4c9959e.jpg','drop',symbol='negative',intensity=1,negatives=['黏人索取'],confidence=0.85),  # 呼吸也要报告=索取绑架，内容雷区
 drop('07_ae75fdeb.jpg','可替代'),                                  # 真猫照片+一个字，无增量
 drop('08_775fc899.gif','可替代'),                                  # 通用捧场 Good，有它不多
 drop('09_ff29df49.jpg','可替代'),                                  # 60x60 叹气 blob，粗糙
 drop('15_2b73e36c.gif','可替代'),                                  # 节日祝福，通用款
 drop('16_497b6651.gif','可替代', 0.8),                             # 与 15 同动画低分辨率版
 drop('18_3b363e5b.jpg','可替代'),                                  # 真人宝宝+嘻嘻，格式通用
 drop('22_3b0374cc.gif','太吵', 0.75),                              # 哭闹 GIF，很大声没信息
 drop('25_ab00c716.jpg','可替代'),                                  # 与 26 同功能族，增量不足
]

assert len(items) == 30, len(items)
verds = [i['verdict'] for i in items]
keep = sum(1 for v in verds if v == 'keep'); un = sum(1 for v in verds if v == 'unsure'); dp = sum(1 for v in verds if v == 'drop')
print('keep %d (%.0f%%) / unsure %d (%.0f%%) / drop %d (%.0f%%)' % (keep, keep/30*100, un, un/30*100, dp, dp/30*100))
assert 8 <= keep <= 12, 'keep 超出 25%%~40%%'
assert 6 <= un <= 10, 'unsure 超出 20%%~30%%'
assert dp >= 9, 'drop 不足 30%'
for it in items:
    ps = it['personas']
    assert len(ps) == 5 and all(k in ps for k in ('P1','P2','P3','P4','P5')), it['file']
    if it['verdict'] == 'keep':
        assert max(ps.values()) >= 0.75, it['file']
        assert sum(1 for v in ps.values() if v >= 0.8) <= 2, it['file']
        assert it['category'] in ('P1','P2','P3','P4','P5'), it['file']
        assert it['desc'] and len(it['desc']) <= 40, it['file']
        assert ps[it['category']] == max(ps.values()), (it['file'], it['category'])
    if it['verdict'] == 'unsure':
        assert 0.6 <= max(ps.values()) < 0.75 or it['confidence'] < 0.5, it['file']
        assert it['confidence'] < 0.5, it['file']
    if it['verdict'] == 'drop':
        assert it['negatives'], it['file']
cats = {}
for it in items:
    if it['verdict'] in ('keep','unsure'):
        cats.setdefault(it['category'], []).append(it['file'][:2])
print('category:', {k: len(v) for k, v in sorted(cats.items())})

doc = {
    'part': 'partC060',
    'batch': '2026-10-17',
    'task': 'label',
    'status': 'done',
    'finished_at': now,
    'items': items,
}

tmp = 'Emoji/partC060/labels.json.tmp'
with open(tmp, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
# 验证 tmp 可解析
with open(tmp, encoding='utf-8') as f:
    json.load(f)
os.replace(tmp, 'Emoji/partC060/labels.json')
print('written, finished_at =', now)
