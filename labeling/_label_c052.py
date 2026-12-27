# -*- coding: utf-8 -*-
"""partC052 打标（v2 契约，LABELING_PROMPT.md 为权威）。
分区情况：30 张，判重零重复组；同族互斥：
- 01/02 同文案大拇指 OK 族 -> 留 01，02 drop 可替代
- 10/19/20 三张晚安 -> 10 keep / 20 unsure / 19 drop 可替代
- 11/15/28 三张约游戏 -> 11 keep，15/28 drop 可替代
- 12 叹气小狗、17 扣手手、25 问号猫 -> 增量不足 drop
- 05/08/09 节日限定（2021元旦/元旦横幅/新年好）-> 时效过期 drop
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
 item('01_d701cf1a.png','keep','答应对方请求或邀约时发，一个干脆的行','P1',['答应','应允','好的'],'regress',2,'爽快',(0.8,0.45,0.1,0.2,0.2),[],0.8),
 drop('02_aa345133.png','可替代'),
 item('03_79bbe72d.gif','unsure','被对方催了回应马上到，先稳住再飞奔','P1',['马上','回应','赶来'],'regress',2,'应急',(0.7,0.45,0.1,0.15,0.2),[],0.45),
 drop('04_375ef071.gif','可替代'),
 drop('05_01c54aaa.gif','无场景'),
 item('06_93d1996c.gif','unsure','惹祸或说完骚话后火速跑路，自嘲式撤退','P1',['跑路','惹祸','撤退'],'rift',2,'使坏',(0.6,0.55,0.15,0.15,0.2),[],0.45),
 drop('07_153d9b9d.jpg','可替代'),
 drop('08_872407db.png','可替代'),
 drop('09_bfd8e042.jpg','可替代'),
 item('10_5aa0d071.jpg','keep','睡前对亲密的人道晚安，软软一句宝宝晚安','P1',['晚安','睡前','温柔'],'regress',2,'柔软',(0.8,0.15,0.3,0.25,0.4),[],0.8),
 item('11_5bf2f3ef.gif','keep','想约人打游戏时发，手柄一递现在就上号','P2',['打游戏','邀约','上号'],'regress',2,'兴奋',(0.55,0.85,0.1,0.1,0.3),[],0.8),
 drop('12_5cbb45fb.png','可替代'),
 item('13_42bb5453.jpg','unsure','喊人快来或者起哄时发，一个火速推过去','P2',['起哄','喊人','速度'],'rift',2,'起哄',(0.4,0.62,0.1,0.2,0.25),[],0.45),
 item('14_c68d3c69.jpg','unsure','被逗乐了不知道说啥，嘎嘎嘎先笑为敬','P2',['大笑','好笑','嘎嘎'],'regress',1,'开心',(0.5,0.68,0.1,0.15,0.3),[],0.45),
 drop('15_99a1e153.jpg','可替代'),
 item('16_bccbdde1.jpg','keep','被夸或被撩到不好意思，软软嗯一声接住','P1',['害羞','软乎','回应'],'regress',2,'羞赧',(0.75,0.2,0.25,0.2,0.35),[],0.7),
 drop('17_1a6ee23a.jpg','可替代'),
 item('18_e99116f6.gif','keep','听到好消息忍不住欢呼时发，替你说出好耶','P2',['欢呼','好耶','开心'],'regress',2,'兴奋',(0.55,0.8,0.1,0.15,0.3),[],0.75),
 drop('19_26e22146.gif','可替代'),
 item('20_5cd1fae9.gif','unsure','裹进被窝刷手机时道晚安，睡前最后一条','P3',['晚安','被窝','睡前'],'regress',2,'柔软',(0.55,0.15,0.62,0.2,0.35),[],0.45),
 item('21_246cbf22.jpg','unsure','到饭点喊饿或求投喂时发，赖赖着说好饿','P1',['喊饿','求投喂','撒娇'],'regress',2,'撒娇',(0.68,0.35,0.3,0.15,0.2),[],0.45),
 item('22_102525d1.jpg','unsure','忍不住想夸对方时发，一个拇指过去说太棒啦','P2',['夸赞','捧场','太棒了'],'neutral',2,'捧场',(0.5,0.65,0.1,0.15,0.25),[],0.45),
 item('23_f478ee17.gif','keep','对方委屈了不知说啥，先摸摸头给个温柔','P1',['安慰','摸头','宠溺'],'regress',2,'宠溺',(0.75,0.15,0.25,0.35,0.3),[],0.7),
 item('24_674dc361.jpg','keep','遇到糟心事嘴硬撑时发，面无表情说没事儿挺好','P5',['嘴硬','自嘲','冷幽默'],'rift',3,'冷幽默',(0.2,0.35,0.55,0.3,0.78),[],0.7),
 drop('25_840daaa3.jpg','可替代'),
 item('26_826a9cf2.jpg','unsure','卖萌或委屈到说不出话，发个小猫qwq过去','P1',['卖萌','委屈','可爱'],'regress',2,'委屈',(0.62,0.3,0.3,0.2,0.3),[],0.45),
 item('27_d0c9e14d.jpg','keep','累到不想动时发，趴那儿不说话都行','P3',['累瘫','趴桌','没电'],'regress',2,'低耗',(0.2,0.15,0.8,0.2,0.25),[],0.75),
 drop('28_8def2e8a.gif','可替代'),
 item('29_a41967d2.gif','unsure','求对方答应什么事时发，亮个小狗说好不好嘛','P1',['撒娇','请求','答应我'],'regress',2,'撒娇',(0.7,0.25,0.2,0.3,0.25),[],0.45),
 item('30_76ca331f.gif','keep','累到当场躺倒时发，一个啊字放弃挣扎','P3',['躺平','累倒','放弃'],'regress',2,'低耗',(0.15,0.1,0.8,0.15,0.3),[],0.75),
]

# 排序归位（01..30）
items.sort(key=lambda x: x['file'][:3])

# 自检（LABELING_PROMPT 第八节）
assert len(items) == 30, len(items)
verds = [i['verdict'] for i in items]
keep = sum(1 for v in verds if v == 'keep'); un = sum(1 for v in verds if v == 'unsure'); dp = sum(1 for v in verds if v == 'drop')
print('keep %d (%.0f%%) / unsure %d (%.0f%%) / drop %d (%.0f%%)' % (keep, keep/30*100, un, un/30*100, dp, dp/30*100))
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
        assert it['symbol'] and it['intensity'] >= 1 and it['mood'], it['file']
        assert len(it['tags']) >= 2, it['file']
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
    'part': 'partC052',
    'batch': '2026-10-17',
    'task': 'label',
    'status': 'done',
    'finished_at': now,
    'items': items,
}

tmp = 'Emoji/partC052/labels.json.tmp'
with open(tmp, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
# 验证 tmp 可解析
with open(tmp, encoding='utf-8') as f:
    json.load(f)
os.replace(tmp, 'Emoji/partC052/labels.json')
print('written, finished_at =', now)
