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
 item('01_880ce068.jpg','keep','想亲亲撒娇的时候发，替代打字说么么哒','P1',['撒娇','亲亲','示好'],'regress',2,'黏人',(0.85,0.2,0.1,0.3,0.2),[],0.85),
 item('02_1f9308d9.gif','keep','电量见底想缩起来的时候发，比打字说累了更轻','P3',['躺平','没电','缩起来'],'regress',2,'低耗',(0.3,0.1,0.92,0.2,0.15),[],0.9),
 drop('03_b863caf5.jpg','可替代'),
 drop('04_4869751f.png','可替代'),
 item('05_77c1790b.gif','keep','想说贴贴又不好意思的时候发，羞答答地凑过去','P1',['贴贴','害羞','撒娇'],'regress',2,'羞赧',(0.82,0.25,0.1,0.35,0.25),[],0.85),
 item('06_71fe4fb9.gif','keep','完全不想动只想瘫着的时候发，宣告今晚归床','P3',['躺平','没电','不想动'],'regress',2,'低耗',(0.2,0.1,0.85,0.15,0.15),[],0.85),
 item('07_c867ad4d.gif','keep','温柔拒绝但不解释太多，把不行说得很平静','P4',['拒绝','划界','冷静'],'neutral',2,'平静',(0.15,0.1,0.3,0.85,0.4),[],0.85),
 item('08_53f7a016.jpg','unsure','有求于对方又不想太严肃的时候发，卖萌打前站','P1',['拜托','请求','卖萌'],'regress',2,'卖萌',(0.7,0.3,0.1,0.45,0.25),[],0.45),
 drop('09_bf1272b8.gif','可替代'),
 drop('10_34cf44b0.jpg','可替代'),
 item('11_ec9c7623.gif','keep','看热闹拱火想加速的时候发，一个上字推过去','P2',['拱火','起哄','看热闹'],'rift',2,'起哄',(0.4,0.78,0.1,0.3,0.35),[],0.8),
 item('12_e4dfbaec.gif','unsure','试探着约对方一起的时候发，小孩眼神亮着','P1',['邀约','试探','一起'],'regress',2,'试探',(0.62,0.55,0.1,0.35,0.4),[],0.45),
 drop('13_824cb18b.gif','可替代'),
 item('14_42119c9c.gif','keep','对方闹小情绪要安抚的时候发，连声说好了好了','P1',['安抚','抱抱','宠溺'],'regress',2,'宠溺',(0.8,0.2,0.15,0.5,0.35),[],0.85),
 drop('15_3bbda2f2.gif','可替代'),
 item('16_ffc0c21d.gif','keep','回血归来打破沉默用，冷着脸说我回来了','P3',['回来了','回血','冷场'],'rift',2,'冷幽默',(0.3,0.2,0.85,0.35,0.5),[],0.8),
 item('17_5d5325bf.jpg','unsure','理直气壮伸手要东西的时候发，无赖但可爱','P1',['索取','无赖','讨要'],'regress',2,'无赖',(0.55,0.45,0.1,0.3,0.2),[],0.45),
 item('18_ed5d0140.png','keep','睡前道晚安用，把今晚的温柔收在晚安里','P1',['晚安','睡前','温柔'],'regress',2,'柔软',(0.75,0.2,0.35,0.5,0.55),[],0.75),
 drop('19_23233df7.gif','可替代'),
 item('20_59ff9b83.jpg','keep','想给对方打气的时候发，不说话先碰个拳','P2',['加油','鼓励','打气'],'neutral',2,'振奋',(0.5,0.75,0.1,0.4,0.45),[],0.75),
 item('21_7c59f103.gif','unsure','没听懂或者很懵的时候发，头顶一个问号','P2',['问号','懵','疑惑'],'regress',2,'懵',(0.35,0.68,0.4,0.25,0.5),[],0.45),
 item('22_943f41c9.gif','unsure','受不了想嚎一嗓子的时候发，抓狂但不骂人','P3',['嚎叫','崩溃','抓狂'],'regress',2,'崩溃',(0.3,0.6,0.55,0.2,0.35),[],0.4),
 drop('23_6b8c88a2.png','可替代'),
 item('24_36822d42.gif','keep','围观想看热闹的时候发，墨镜一戴让我康康','P2',['围观','好奇','看热闹'],'rift',2,'好奇',(0.35,0.75,0.1,0.3,0.45),[],0.8),
 item('25_c6e4c2ff.gif','unsure','尴尬到脚趾抠地又得维持体面的时候发','P4',['尴尬','假笑','体面'],'rift',2,'尴尬',(0.45,0.4,0.55,0.6,0.3),[],0.4),
 item('26_830cbcc3.gif','unsure','憋着使坏看热闹的时候发，不笑场地坏笑','P2',['坏笑','使坏','看戏'],'rift',2,'坏笑',(0.35,0.65,0.15,0.3,0.45),[],0.4),
 drop('27_c88a79c0.jpg','可替代'),
 drop('28_c9373689.jpg','无场景',0.5),
 item('29_82a40c9f.gif','keep','不敢相信想求证的时候发，挑眉一句真的吗','P2',['求证','存疑','震惊'],'rift',2,'存疑',(0.3,0.75,0.15,0.3,0.55),[],0.8),
 item('30_255ad562.jpg','unsure','搞怪打招呼用，大鹅扑面嘎嘎乱叫','P2',['搞怪','打招呼','大鹅'],'rift',2,'搞怪',(0.45,0.6,0.15,0.2,0.35),[],0.4),
]

# 排序归位（01..30）
order = ['%02d_' % i for i in range(1, 31)]
items.sort(key=lambda x: x['file'][:3])

# 自检
assert len(items) == 30, len(items)
verds = [i['verdict'] for i in items]
keep = sum(1 for v in verds if v == 'keep'); un = sum(1 for v in verds if v == 'unsure'); dp = sum(1 for v in verds if v == 'drop')
print('keep %d (%.0f%%) / unsure %d (%.0f%%) / drop %d (%.0f%%)' % (keep, keep/30*100, un, un/30*100, dp, dp/30*100))
assert dp >= 9, 'drop 不足 30%%'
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
    'part': 'partC046',
    'batch': '2026-10-17',
    'task': 'label',
    'status': 'done',
    'finished_at': now,
    'items': items,
}

tmp = 'Emoji/partC046/labels.json.tmp'
with open(tmp, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
# 验证 tmp 可解析
with open(tmp, encoding='utf-8') as f:
    json.load(f)
os.replace(tmp, 'Emoji/partC046/labels.json')
print('written, finished_at =', now)
