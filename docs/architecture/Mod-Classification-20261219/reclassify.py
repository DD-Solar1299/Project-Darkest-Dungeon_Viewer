"""Rule revision 2 (2026-12-20) for mod cards: sub-types, other-mod folder dependency, skin detection.
Keeps the 7 top types; adds '세부 유형' and moves mods out of the catch-all when signals are clear.
usage: python3 -I reclassify.py <classify_config.json> <mod_cards.json> <content_stats_merged.json> <overrides.json> <out_cards.json>
"""
import csv, json, os, re, sys, collections
cfg = json.load(open(sys.argv[1])); C = json.load(open(sys.argv[2])); CS = json.load(open(sys.argv[3]))
OVR = json.load(open(sys.argv[4])) if os.path.exists(sys.argv[4]) else {}
META = re.compile(r'^(project\.xml|modfiles\.txt|preview_icon\.png|[^/]+\.(txt|pdf|md|url|docx?|rtf|ini|log|lnk|zip))$', re.I)
RES_EXT = {'.ogv', '.png', '.skel', '.atlas', '.bank', '.bnk', '.ogg', '.wav', '.webm', '.bik', '.ttf', '.fnt', '.cur', '.ani', '.jpg'}
DATA_EXT = {'.darkest', '.json', '.csv'}

def strip(p):
    p = p.replace('\\', '/'); m = re.match(r'dlc/[^/]+/(features/[^/]+/)?', p); return p[m.end():] if m else p

dd = {}
for r in csv.DictReader(open(cfg['DD1_inventory'], encoding='utf-8-sig')):
    p = r['relpath'].replace('\\', '/')
    if p.startswith(('mods/', '_windows')) or any(p.startswith(x) for x in cfg.get('DD1_exclude', [])): continue
    dd.setdefault(strip(p).lower(), set()).add(r['sha256'])

DD1FOLD = {(m.group(1), m.group(2)) for p in dd for m in [re.match(r'(monsters|heroes)/([^/]+)/', p)] if m}

def files(spec):
    rows = list(csv.DictReader(open(spec['inventory'], encoding='utf-8-sig')))
    if 'source' in rows[0]:
        return [(r['path'].replace('\\', '/'), r.get('sha256', '')) for r in rows if r['source'] == spec['source']]
    out = []
    for r in rows:
        p = r['relpath'].replace('\\', '/')
        if any(p.startswith(s) for s in spec.get('skip', [])): continue
        pre = spec.get('strip_prefix', '')
        if pre:
            if not p.startswith(pre): continue
            p = p[len(pre):]
        if spec.get('strip_features'): p = re.sub(r'^features/[^/]+/', '', p)
        out.append((p, r['sha256']))
    return out

def kind_of(p):
    b = os.path.basename(p).lower()
    for k in ('art.darkest', 'info.darkest', 'override.darkest', 'effects.darkest', 'buffs.json', 'entries.trinkets.json', 'rarities.trinkets.json', 'sets.trinkets.json',
              'quirk_library.json', 'quirk_act_outs.json', 'trait_library.json', 'monster_brains.json', 'mash.darkest', 'plot_quests.json', 'quest.types.json', 'generation.json',
              'districts_districts.json', 'building.json', 'town_events.events.json', 'inventory.items.darkest', 'provision.json', 'rules.json', 'layout.darkest', 'colours.darkest',
              'guid_overrides.json', 'load_order.json', 'camping_skills.json', 'upgrades.json', 'actor_dot.json', 'dungeon.json', 'props.darkest', 'anim.darkest', 'party_name_library.json',
              'system_configs.darkest', 'restriction.json', 'heirloom_exchange.json', 'progression.json', 'raid_settings.json', 'hero.darkest', 'map.darkest', 'loot.json'):
        if b.endswith(k): return k
    if re.search(r'\.sprite\.[^.]+\.json$', b): return 'sprite.json'
    return os.path.splitext(b)[1]

SKIN_OK = {'art.darkest', 'info.darkest', 'sprite.json', 'guid_overrides.json', 'load_order.json', 'layout.darkest', 'colours.darkest', 'anim.darkest'}
CONTENT_KINDS = {'effects.darkest', 'buffs.json', 'entries.trinkets.json', 'quirk_library.json', 'mash.darkest', 'plot_quests.json', 'quest.types.json', 'monster_brains.json',
                 'districts_districts.json', 'inventory.items.darkest', 'provision.json', 'camping_skills.json', 'upgrades.json', 'actor_dot.json', 'trait_library.json'}

INFO = {}
for name, spec in cfg['mods'].items():
    fl = [(p, h) for p, h in files(spec) if not META.match(p)]
    if spec.get('standalone'):
        fl = [(re.sub(r'^(dlc/[^/]+/|mods/[^/]+/)', '', p), h) for p, h in fl if not re.match(r'_(windows|linux|mac|osx)', p, re.I)]
    real = [(p, h) for p, h in fl if not (h and h in dd.get(strip(p).lower(), ()))]
    data = [p for p, _ in real if os.path.splitext(p)[1].lower() in DATA_EXT]
    kinds = collections.Counter(kind_of(p) for p in data)
    res = [p for p, _ in fl if os.path.splitext(p)[1].lower() in RES_EXT]
    nonloc = [p for p, _ in fl if not p.lower().startswith('localization/')]
    folders = collections.defaultdict(lambda: collections.Counter())
    for p, _ in fl:
        m = re.match(r'(monsters|heroes)/([^/]+)/', strip(p).lower())
        if m: folders[m.group(1)][m.group(2)] += 1
    has_info = {(k, n) for k in folders for n in folders[k] if any(strip(p).lower() == f'{k}/{n}/{n}.info.darkest' or re.match(rf'{k}/{re.escape(n)}/(.*/)?[^/]*\.info\.darkest$', strip(p).lower()) for p, _ in fl)}
    loc = sum(1 for p, _ in fl if p.lower().endswith(('.loc2', '.string_table.xml')))
    INFO[name] = dict(kinds=kinds, res=len(res), nonloc=len(nonloc), files=len(fl), folders=folders, has_info=has_info, loc=loc, standalone=spec.get('standalone', False))

# ownership of non-DD1 folders among installable samples
own = {}
for kind in ('monsters', 'heroes'):
    cand = collections.defaultdict(list)
    for name, I in INFO.items():
        if I['standalone']: continue
        new = set(C[name]['몬스터 폴더'].get('신규 목록', [])) if False else None
        for n, cnt in I['folders'][kind].items():
            if (kind, n) in I['has_info'] and (kind, n) not in DD1FOLD: cand[n].append((cnt, name))
    for n, L in cand.items():
        L.sort(key=lambda x: (-x[0], list(cfg['mods']).index(x[1])))
        own[(kind, n)] = [x[1] for x in L]

def new_sets(name):
    c = C[name]; I = INFO[name]
    nh = set(c['영웅 폴더']['신규']) | set(c['영웅 폴더'].get('새 폴더지만 info 없음(리소스만)', []))
    nm = set()
    for n in I['folders']['monsters']:
        pass
    return nh

def variant_of(a, b):
    A = {(k, n) for k in ('monsters', 'heroes') for n in INFO[a]['folders'][k]}; B = {(k, n) for k in ('monsters', 'heroes') for n in INFO[b]['folders'][k]}
    if not A or not B: return False
    i = len(A & B); fa, fb = INFO[a]['files'], INFO[b]['files']
    return i >= 0.8 * len(A) and i >= 0.8 * len(B) and 0.5 <= fa / max(1, fb) <= 2 and bool(INFO[a]['kinds']['mash.darkest']) == bool(INFO[b]['kinds']['mash.darkest'])

TYPE_REQ = {
    ('대형 오버홀', None): ['영웅', '몬스터', '지역', '전투', '아이템', '마을'],
    ('지역·콘텐츠 추가', '지역 추가'): ['몬스터', '지역', '전투', '아이템'],
    ('지역·콘텐츠 추가', '몬스터·보스 추가'): ['몬스터', '지역', '전투'],
    ('지역·콘텐츠 추가', '아이템·기벽 추가'): ['아이템', '전투'],
    ('지역·콘텐츠 추가', '마을 건물 추가'): ['마을', '리소스'],
    ('밸런스·난이도', None): ['몬스터', '전투', '아이템'],
    ('밸런스·난이도', '영웅 조정'): ['영웅', '전투'],
    ('밸런스·난이도', '편성·규칙 조정'): ['지역', '전투'],
    ('밸런스·난이도', '다른 모드 조정'): ['몬스터', '전투', '아이템'],
    ('영웅 추가', None): ['영웅', '전투', '리소스'],
    ('공식 DLC(참고)', None): ['영웅', '전투', '리소스'],
}
def req(t, s):
    return TYPE_REQ.get((t, s)) or TYPE_REQ.get((t, None)) or ['리소스']

out = {}
order = list(cfg['mods'])
for name, c in C.items():
    I = INFO[name]; k = I['kinds']; cs = CS.get(name, {}); old = c['유형']
    deps = collections.Counter(); variants = []
    eff_new = {'monsters': [], 'heroes': []}
    newh = set(c['영웅 폴더']['신규'])
    same_id = collections.Counter()
    for kind in ('monsters', 'heroes'):
        for n, cnt in I['folders'][kind].items():
            if (kind, n) in DD1FOLD: continue
            if kind == 'heroes' and n not in newh and n not in c['영웅 폴더'].get('새 폴더지만 info 없음(리소스만)', []): continue
            o = [x for x in own.get((kind, n), []) if x != name]
            mine = (kind, n) in I['has_info']
            if not o:
                if mine: eff_new[kind].append(n)
                continue
            top = o[0]; topcnt = INFO[top]['folders'][kind][n]
            if variant_of(name, top): variants.append(top); eff_new[kind].append(n) if mine else None; continue
            if mine and cnt >= 0.3 * topcnt:
                eff_new[kind].append(n); same_id[top] += 1
            elif not I['standalone']:
                deps[top] += 1
    # monsters counted as new by base classifier only when not DD1; keep DD1 filter via card count
    base_new_m = c['몬스터 폴더']['신규']
    nm = [n for n in eff_new['monsters']]
    if base_new_m == 0: nm = []
    nh = [n for n in eff_new['heroes'] if n in newh]
    content = sum(k[x] for x in CONTENT_KINDS)
    data_total = sum(k.values())
    skin = data_total > 0 and sum(v for x, v in k.items() if x in SKIN_OK) >= 0.9 * data_total and I['res'] >= 0.6 * max(1, I['nonloc'])
    trink = (cs.get('trinkets') or {}).get('count', 0); quirks = len((cs.get('quirks') or {}).get('ids', [])); items = len(cs.get('new_inventory_items') or [])
    mash = k['mash.darkest']; plot = k['plot_quests.json'] + k['quest.types.json']; brains = k['monster_brains.json']
    sub = None; t = old
    if c['유형'] in ('대형 오버홀', '기능 라이브러리/DLL', '공식 DLC(참고)') or I['standalone']:
        pass
    elif c['형태'] == '리소스 전용' or skin:
        t = '외형·리소스'; sub = '스킨' if I['folders']['monsters'] or I['folders']['heroes'] else None
    elif nh:
        t = '영웅 추가'
    elif len(nm) >= 10 and (mash or plot) and (c['영향 영역'].get('지역·편성·퀘스트', {}).get('추가', 0) >= 10):
        t = '지역·콘텐츠 추가'; sub = '지역 추가'
    elif nm and (mash or plot or brains or k['info.darkest']):
        t = '지역·콘텐츠 추가'; sub = '몬스터·보스 추가'
    elif (c['몬스터 폴더']['원본 파일 덮어쓰기'] or c['몬스터 폴더']['원본 폴더에 파일만 추가(변형 등)']) and not nm and not deps:
        t = '밸런스·난이도'
    elif deps and k['info.darkest']:
        t = '밸런스·난이도'; sub = '다른 모드 조정'
    elif (trink or quirks or items or k['provision.json']) and not nm:
        t = '지역·콘텐츠 추가'; sub = '아이템·기벽 추가'
    elif k['districts_districts.json']:
        t = '지역·콘텐츠 추가'; sub = '마을 건물 추가'
    elif c['영웅 폴더']['원본 info 덮어쓰기'] and k['info.darkest'] and not nm:
        t = '밸런스·난이도'; sub = '영웅 조정'
    elif (c['몬스터 폴더']['원본 파일 덮어쓰기'] or c['몬스터 폴더']['원본 폴더에 파일만 추가(변형 등)']) and not nm:
        t = '밸런스·난이도'
    elif mash and not nm:
        t = '밸런스·난이도'; sub = '편성·규칙 조정'
    elif t == '지도·편의·UI':
        if I['loc'] >= 0.5 * max(1, I['files']) or k['party_name_library.json'] >= 5: sub = '번역'
        elif k['layout.darkest'] and set(k) <= {'layout.darkest', 'anim.darkest', 'colours.darkest', 'json', 'system_configs.darkest', 'hero.darkest', '.json', 'building.json'}: sub = 'UI 배치'
        else: sub = '편의·규칙'
    if t == '외형·리소스' and same_id:
        deps.update(same_id); same_id = collections.Counter()
    if name in OVR:
        t = OVR[name].get('유형', t); sub = OVR[name].get('세부 유형', sub)
    nc = dict(c)
    nc['유형(보정 전)'] = old; nc['유형'] = t; nc['세부 유형'] = sub
    nc['다른 모드 폴더 사용(의존 후보)'] = {C[d]['기본']['이름']: v for d, v in deps.most_common()}
    nc['같은 id 폴더가 있는 다른 표본(충돌)'] = {C[d]['기본']['이름']: v for d, v in same_id.most_common()}
    nc['같은 모드의 다른 판 후보'] = sorted({C[v]['기본']['이름'] for v in variants})
    nc['보정 신호'] = {'실제 데이터 종류': dict(k.most_common(12)), '스킨 판정': skin, '자체 새 몬스터 폴더': len(nm), '자체 새 영웅': nh,
                    '장신구': trink, '기벽': quirks, '새 소모품': items, 'mash': mash, '퀘스트 정의': plot, '작성자 판정': name in OVR}
    nc['필수 절'] = req(t, sub)
    out[name] = nc
json.dump(out, open(sys.argv[5], 'w'), ensure_ascii=False, indent=1)
chg = [(n, v['유형(보정 전)'], v['유형'], v['세부 유형']) for n, v in out.items()]
for n, a, b, s in chg: print(n, a, '->', b, s, out[n]['다른 모드 폴더 사용(의존 후보)'] or '', out[n]['같은 모드의 다른 판 후보'] or '')
print(collections.Counter((v['유형'], v['세부 유형']) for v in out.values()))
