# -*- coding: utf-8 -*-
"""partC069 打标脚本。判重结论：30 张无同姿势重复（_dedup_part.py 已跑，dup_groups 为空）。
增量检验按功能族做：早安族(12/15/19) 留 12、懵族(18/20/26) 留 18、求证族(09/11/17) 留 11+17、
亲亲族(05/22) 留 22、哭族(23/24) 留 23、熊猫头(02/08) 全 drop。分布目标：keep 8~12 / unsure 6~10 / drop 10~16。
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
 item('01_6bb7454f.jpg','keep','早上被床按住起不来，用这个宣布今天赖床','P3',['赖床','起不来','躺平'],'regress',2,'低耗',(0.4,0.15,0.85,0.2,0.15),[],0.85),
 item('03_47d194cf.gif','keep','想安慰人的时候发这个，摸个头比说加油管用','P1',['摸头','安慰','温柔'],'regress',2,'温柔',(0.8,0.2,0.3,0.6,0.25),[],0.85),
 item('04_564790b8.jpg','keep','看热闹起哄的时候发，一起把气氛顶上去','P2',['起哄','看热闹','上'],'rift',3,'起哄',(0.6,0.78,0.1,0.2,0.4),[],0.8),
 item('06_55f97be3.gif','keep','假装生气傲娇一下，哼一声但不用人来哄','P1',['傲娇','哼','假装生气'],'regress',2,'傲娇',(0.82,0.3,0.2,0.45,0.15),[],0.8),
 item('11_46eb385c.gif','keep','听到期待的好消息，替你先求证一遍','P2',['求证','期待','真的吗'],'regress',2,'期待',(0.55,0.82,0.15,0.15,0.3),[],0.8),
 item('13_cba19f97.jpg','keep','盼假期盼到发疯，用梗加速剩下的日子','P2',['盼假','发疯','JOJO'],'rift',3,'发疯',(0.4,0.82,0.35,0.15,0.3),[],0.8),
 item('16_6954d444.gif','keep','对方嘴硬的时候冷静反问，一个你确定顶回去','P4',['质疑','反问','冷静'],'regress',2,'冷静',(0.2,0.35,0.15,0.8,0.55),[],0.8),
 item('17_06f280d0.jpg','keep','看破不说破，歪头一句你说是不是','P5',['看破不说破','歪头','看戏'],'regress',2,'看戏',(0.3,0.5,0.2,0.3,0.78),[],0.75),
 item('18_c9c2d067.jpg','keep','一整只猫都懵了，一个啥代替没听懂','P3',['懵','没听懂','当机'],'regress',2,'懵',(0.4,0.45,0.8,0.15,0.2),[],0.8),
 item('22_8b41e57d.gif','keep','被暖到或者想撒娇的时候，亲亲糊过去','P1',['亲亲','撒娇','mua'],'regress',2,'撒娇',(0.82,0.25,0.2,0.55,0.3),[],0.8),
 item('27_f0cef331.png','keep','推辞好意或者温柔拒绝，摆手说不必不必','P4',['拒绝','推辞','不用不用'],'rift',2,'推辞',(0.35,0.25,0.2,0.8,0.3),[],0.8),
 item('30_1ee8c4e5.gif','keep','睡前道晚安，缩进被子关掉今天','P1',['晚安','睡前','好梦'],'regress',2,'睡前',(0.75,0.2,0.5,0.35,0.3),[],0.8),
 # ---- unsure 8（三问都过但最高分 0.6~0.74）----
 item('10_9cab0ff7.png','unsure','被问住了装傻卖萌，布吉岛啊躲过一劫','P1',['装傻','不知道','卖萌'],'regress',2,'装傻',(0.7,0.4,0.2,0.15,0.2),[],0.45),
 item('12_63252eda.gif','unsure','睡醒打个早，慵懒地开启一个话题','P1',['早安','睡醒','慵懒'],'regress',2,'慵懒',(0.72,0.35,0.3,0.15,0.2),[],0.45),
 item('14_db9bd7b9.gif','unsure','吓到弹射或者拔腿就跑的时候，速度感拉满','P2',['吓到','弹射','跑路'],'rift',2,'震惊',(0.3,0.7,0.45,0.15,0.25),[],0.45),
 item('21_4ceb5208.gif','unsure','被戳穿后嘴硬承认，哼一声敷衍过去','P2',['嘴硬','敷衍','承认'],'rift',2,'嘴硬',(0.45,0.68,0.2,0.25,0.4),[],0.45),
 item('23_bbd32d61.jpg','unsure','被整无语到流泪，不吵不闹自己消化','P3',['无语','流泪','安静'],'rift',2,'无语',(0.3,0.3,0.72,0.2,0.35),[],0.45),
 item('25_7371e5ed.png','unsure','每天冒泡打卡用，水群也要有仪式感','P3',['签到','打卡','冒泡'],'neutral',2,'打卡',(0.5,0.4,0.68,0.15,0.3),[],0.45),
 item('28_d52b3047.png','unsure','开工仪式感，拨开关宣布今天开始上班','P3',['上班','开工','开关'],'neutral',2,'平静',(0.4,0.35,0.7,0.2,0.3),[],0.45),
 item('29_59f05554.gif','unsure','小确幸的时候嘚瑟一下，耶嘿庆祝','P2',['庆祝','得意','耶'],'regress',2,'得意',(0.55,0.72,0.15,0.15,0.3),[],0.45),
 # ---- drop 10 ----
 drop('02_42ab1011.jpg','可替代'),                                  # 熊猫头擦汗，同家族过量，尴尬场景无增量
 drop('05_9ad665d6.gif','可替代'),                                  # 红心么么哒，与 22 兔子亲亲同功能族，留更萌的
 drop('07_9b4b1b49.jpg','无场景'),                                  # 只有"快乐"两个字，说不出具体对话场景
 drop('08_60bc07a1.jpg','可替代'),                                  # 熊猫头"来嘛来嘛"，催促偏吵+家族过量
 drop('09_869965d9.jpg','可替代'),                                  # "真的吗"与 11 求证族重复
 drop('15_ddd20de2.jpg','可替代'),                                  # 蓝天红花早安，早安族最通用款
 drop('19_47e38658.jpg','可替代'),                                  # "早上好~"与 12 早安族重复
 drop('20_f0218391.gif','可替代'),                                  # 奶猫"啥"与 18 懵族重复
 drop('24_2604f5db.jpg','可替代'),                                  # 举牌呜呜，与 23 哭族重复且偏索取
 drop('26_d581a9d2.png','可替代'),                                  # 无字张嘴猫，懵族过量信息量低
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
    'part': 'partC069',
    'batch': '2026-10-17',
    'task': 'label',
    'status': 'done',
    'finished_at': now,
    'items': items,
}

tmp = 'Emoji/partC069/labels.json.tmp'
with open(tmp, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
# 验证 tmp 可解析
with open(tmp, encoding='utf-8') as f:
    json.load(f)
os.replace(tmp, 'Emoji/partC069/labels.json')
print('written, finished_at =', now)
