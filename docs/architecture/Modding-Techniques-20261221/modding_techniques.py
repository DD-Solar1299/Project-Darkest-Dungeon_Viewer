"""Modding technique catalog: detect which DD1 modding techniques each analysed mod uses.
Inputs: classify_config_v2.json (file inventories per mod), mod_cards_v3.json, deltas (unused engine values), id_redefine.
Output: techniques.json (catalog + per-mod use + examples) for the program's mod creation / mod manager features.
usage: python3 -I modding_techniques.py <classify_config.json> <mod_cards.json> <out.json>"""
import csv, json, re, sys, collections

cfg = json.load(open(sys.argv[1])); cards = json.load(open(sys.argv[2])); OUT = sys.argv[3]
deltas = json.load(open(cfg['deltas'])); idr = json.load(open(cfg['id_redefine']))
META = re.compile(r'(^|/)(project\.xml|preview_icon\.png|modfiles\.txt|steam_workshop_uploader\.log|[^/]*\.(txt|pdf|url|lnk|md|exe|bat))$', re.I)

def strip_prefix(p):
    p = p.replace('\\', '/').lstrip('/')
    m = re.match(r'dlc/[^/]+/(features/[^/]+/)?', p)
    return p[m.end():] if m else p

def mod_files(spec):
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
        out.append((p, r.get('sha256', '')))
    return out

dd1_sha = collections.defaultdict(set)
for r in csv.DictReader(open(cfg['DD1_inventory'], encoding='utf-8-sig')):
    p = r['relpath'].replace('\\', '/')
    if p.startswith(('mods/', '_windows', 'dlc/dlc/', 'dlc/1117860')): continue
    dd1_sha[strip_prefix(p).lower()].add(r['sha256'])

DATA = ('.darkest', '.json')
RES = ('.png', '.atlas', '.skel', '.bank', '.wav', '.ogg', '.bik', '.webm', '.ttf', '.fnt')
SUFFIX_ADD = [  # additive file families: the engine reads every file whose name ends like this (MOD-SPEC / exe patterns)
    (r'\.buffs\.json$', 'buff'), (r'\.effects\.darkest$', 'effect'), (r'\.entries\.trinkets\.json$', 'trinket'),
    (r'\.rarities\.trinkets\.json$', 'trinket rarity'), (r'\.sets\.trinkets\.json$', 'trinket set'),
    (r'.+\.quirk_library\.json$', 'quirk'), (r'.+\.camping_skills\.json$', 'camping skill'), (r'\.upgrades\.json$', 'upgrade'),
    (r'.+\.trait_library\.json$', 'trait'), (r'\.colours\.darkest$', 'colour'), (r'\.town_events\.events\.json$', 'town event'),
    (r'\.quest\.plot_quests\.json$', 'plot quest'), (r'\.quest\.types\.json$', 'quest type'), (r'\.quest\.generation\.json$', 'quest generation'),
    (r'\.rules\.json$', 'rules'), (r'\.loc2$', 'localization'), (r'\.string_table\.xml$', 'localization'), (r'\.inventory\.items\.darkest$', 'item'),
    (r'\.provision\.json$', 'provision'), (r'\.curio_props\.csv$', 'curio'), (r'\.building\.json$', 'building'), (r'\.dungeon\.json$', 'dungeon'),
    (r'\.actor_dot_update\.json$', 'actor dot'), (r'\.town_events\.quest_type_event_guarantees\.json$', 'event guarantee'),
    (r'\.raid_settings\.json$|raid_settings\.json$', 'raid settings'), (r'\.loot\.json$', 'loot'), (r'\.obstacle_definitions\.json$', 'obstacle'),
    (r'\.tutorial_popups\.json$', 'tutorial'), (r'\.roster\.additional_variables\.json$', 'roster'),
]
WHOLE_LISTS = {  # shared list files that hold every entry of one kind: overwriting them replaces all entries
    'shared/trait/trait_library.json': '성향(기벽 아닌 trait) 전체', 'shared/quirk/quirk_library.json': '기벽 전체',
    'raid/camping/default.camping_skills.json': '원본 캠핑 스킬 전체', 'shared/rules.json': '게임 규칙 전체',
    'campaign/town_events/base.town_events.events.json': '원본 마을 이벤트 전체', 'campaign/quest/quest.plot_quests.json': '원본 이야기 퀘스트 전체',
    'campaign/quest/quest.types.json': '퀘스트 종류 전체', 'campaign/quest/number.quest.generation.json': '방문당 의뢰 수 표',
    'campaign/town_events/town_events.quest_type_event_guarantees.json': '이벤트 보장 표', 'colours/base.colours.darkest': '원본 색상표 전체',
    'campaign/heirloom_exchange/heirloom_exchange.json': '가보 교환표', 'campaign/estate/estate.json': '영지 설정',
    'campaign/town/buildings/abbey/abbey.building.json': '수도원 전체', 'campaign/town/buildings/tavern/tavern.building.json': '주점 전체',
    'campaign/roster/roster.json': '영웅 명단 규칙', 'campaign/town/stage_coach/stage_coach.json': '역마차',
    'scripts/statue_media_info.json': '영상 분류표', 'shared/trinket/base.entries.trinkets.json': '원본 장신구 전체',
}

def techniques_of(name, spec, card):
    files = [(p, h) for p, h in mod_files(spec) if not META.search(p)]
    sp = [(strip_prefix(p), p, h) for p, h in files]
    low = lambda s: s.lower()
    T = collections.defaultdict(list)
    for s, raw, h in sp:
        l = s.lower(); in_base = l in dd1_sha
        is_data = l.endswith(DATA) or l.endswith(('.csv', '.loc2', '.xml')); is_res = l.endswith(RES)
        if raw.lower().startswith('dlc/'): T['T10'].append(s)
        if in_base and h and h in dd1_sha[l]: T['T02'].append(s); continue
        if in_base and is_data and re.search(r'(^|/)scripts/raid_settings\.json$', l):
            T['T25'].append(s); continue
        if in_base and is_data:
            T['T01'].append(s)
            if l in WHOLE_LISTS: T['T07'].append(s)
        if in_base and is_res: T['T08'].append(s)
        if not in_base and is_data:
            fam = next((f for rx, f in SUFFIX_ADD if re.search(rx, l)), None)
            if fam and not re.match(r'(heroes|monsters)/', l): T['T03'].append(f'{s} [{fam}]')
        if l.endswith(('.loc2', '.string_table.xml')) and not in_base: T['T09'].append(s)
        if re.search(r'(load_order|guid_overrides)\.json$', l): T['T23'].append(s)
        if l.endswith('.dll'): T['T22'].append(s)
    hf, mf = card.get('영웅 폴더', {}), card.get('몬스터 폴더', {})
    for h in hf.get('신규', []): T['T04'].append(f'heroes/{h}/')
    for h in hf.get('새 폴더지만 info 없음(리소스만)', []): T['T04r'].append(f'heroes/{h}/')
    if mf.get('신규'): T['T04m'].append(f'새 몬스터 폴더 {mf["신규"]}개')
    if mf.get('원본 폴더에 파일만 추가(변형 등)'): T['T05'].append(f'원본 몬스터 폴더에 변형 추가 {mf["원본 폴더에 파일만 추가(변형 등)"]}개')
    for h in hf.get('원본 info 덮어쓰기', []): T['T11'].append(f'heroes/{h}/{h}.info.darkest')
    if isinstance(idr.get(card.get('_pk')), dict):
        for kind, n in idr[card['_pk']].items():
            if kind != 'overwritten_base_files' and isinstance(n, (int, float)) and n: T['T06'].append(f'{kind} {n}')
    ev = card.get('모드 종류 근거', {})
    for k, n in (ev.get('ID 재정의') or {}).items(): T['T06'].append(f'{k} {n}') if f'{k} {n}' not in T['T06'] else None
    for k, n in (ev.get('원본 미사용 엔진 값(3)') or {}).items(): T['T19'].append(f'{k} {n}')
    if ev.get('엔진 목록에 없는 값(오타·무효 후보)'): T['T19x'] += [str(x) for x in ev['엔진 목록에 없는 값(오타·무효 후보)']]
    sig = card.get('보정 신호', {}) or {}
    kinds = sig.get('실제 데이터 종류', {}) or {}
    if kinds.get('mash.darkest'): T['T13'].append(f'mash {kinds["mash.darkest"]}')
    newdun = {s.split('/')[1] for s, _, _ in sp if s.lower().startswith('dungeons/') and s.count('/') >= 2 and f'dungeons/{s.split("/")[1].lower()}' not in {k.rsplit('/', 1)[0] for k in dd1_sha if k.startswith('dungeons/') and k.count('/') == 2}}
    if newdun: T['T14'] += sorted(newdun)
    if sig.get('장신구'): T['T15'].append(f'장신구 {sig["장신구"]}')
    if sig.get('기벽'): T['T16'].append(f'기벽 {sig["기벽"]}')
    if any(s.lower().startswith('campaign/town/buildings/') and s.lower() not in dd1_sha for s, _, _ in sp): T['T17'].append('새 건물 파일')
    if any(re.search(r'\.rules\.json$|^shared/rules\.json$', s.lower()) for s, _, _ in sp): T['T18'] += [s for s, _, _ in sp if re.search(r'rules\.json$', s.lower())]
    dep = card.get('의존성', {}) or {}
    if isinstance(dep.get('DLC 참조(후보, 횟수)'), dict): T['T20'] += [f'{k} {v}' for k, v in dep['DLC 참조(후보, 횟수)'].items()]
    for k, v in (card.get('다른 모드 폴더 사용(의존 후보)') or {}).items(): T['T21'].append(f'{k}: {v}' if not isinstance(v, (list, dict)) else k)
    if card.get('같은 모드의 다른 판 후보'): T['T24'] += [str(x) for x in card['같은 모드의 다른 판 후보']]
    if T.get('T07') and any(x in dd1_sha for x in []): pass
    return T

CATALOG = {
 'T01': ('같은 경로 덮어쓰기(데이터)', '파일 배치', '원본과 같은 경로·이름의 데이터 파일을 넣어 통째로 바꿈. 바꿀 줄만이 아니라 파일 전체가 대체됨', '같은 파일을 고친 다른 모드와 반드시 충돌. 원본 업데이트 때 옛 판 내용이 남음', '원본 복사 → 고칠 부분 편집 → 같은 경로로 출력. 병합 패치 대상'),
 'T02': ('원본과 같은 사본 동봉', '파일 배치', '고치지 않은 원본 파일을 그대로 함께 넣음(편집기 습관)', '무해해 보이지만 다른 모드의 변경을 되돌림(순서에 따라). 원본 업데이트를 막음', '출력 때 원본과 같은 파일은 빼기(정리 기능)'),
 'T03': ('접미사 추가형 파일', '파일 배치', '자유 이름 + 고정 접미사(예: mymod.buffs.json) 새 파일. 엔진이 접미사로 모두 읽어 원본에 더함', '파일 충돌 없음. 같은 id를 쓰면 나중 읽힌 쪽이 이김', '새 항목은 기본적으로 이 방식으로 출력(권장 기법)'),
 'T04': ('새 영웅 폴더', '콘텐츠', 'heroes/<새 id>/ 에 info·art·스프라이트를 넣어 새 직업 추가', 'id가 같은 다른 영웅 모드와 충돌. 성향 대사·캠핑 스킬·현지화 등 부속 파일이 따로 필요', '영웅 제작 마법사의 출력 형식'),
 'T04r': ('영웅 리소스만 있는 폴더', '콘텐츠', 'heroes/<id>/에 그림만 있고 info가 없음(다른 영웅 스킨·준비 중 자료)', '게임에서 영웅으로 안 나옴', '검사: info 없는 영웅 폴더 경고'),
 'T04m': ('새 몬스터 폴더', '콘텐츠', 'monsters/<새 id>/<변형>/ 에 info·art·스프라이트', '같은 id 몬스터 모드와 충돌. 던전 편성(mash)에 넣어야 등장', '몬스터 제작 + 편성 추가를 한 묶음으로'),
 'T05': ('원본 몬스터 폴더에 변형 추가', '콘텐츠', '원본 몬스터 폴더 안에 새 변형(예: _N) 폴더만 추가', '원본은 안 건드려 충돌 적음', '변형 추가 기능'),
 'T06': ('ID 재정의', '데이터', '원본에 있는 id(buff·effect·quirk 등)를 다른 파일에서 다시 정의', '나중 읽힌 정의가 이김 → 모드 순서에 따라 결과가 바뀜', '편집 시 "원본 id 재정의" 표시, 순서 안내'),
 'T07': ('공용 목록 파일 통째 덮어쓰기', '파일 배치', 'trait_library·quirk_library·rules 등 한 종류 전체가 든 파일을 덮어씀', '가장 위험. 같은 파일을 덮어쓴 모든 모드와 충돌, 원본 새 항목 누락(구버전 기반)', '가능하면 접미사 추가형으로 바꿔 출력. 아니면 병합 패치'),
 'T08': ('리소스 교체(스킨·화면)', '리소스', '원본 경로의 그림·애니메이션·소리를 바꿈', '같은 리소스를 바꾼 모드끼리만 충돌(외형만)', '스킨 교체 기능'),
 'T09': ('현지화 추가', '현지화', '새 .loc2/string_table 파일로 문장 추가·번역', '같은 문자열 id는 나중 읽힌 쪽', '번역 기능과 연결'),
 'T10': ('dlc 경로에 파일 넣기', '파일 배치', '모드 안에 dlc/<번호>_이름/... 경로를 둠', '엔진이 모드 안 dlc 경로를 읽는지 미확인. 비공식 dlc 설치는 종류 5', '검사: 모드 안 dlc 경로 경고'),
 'T11': ('원본 영웅 info 덮어쓰기', '콘텐츠', '원본 영웅 스킬·능력치 파일을 통째로 바꿈(오버홀 방식)', '영웅 밸런스 모드끼리 충돌', '필드 단위 병합 대상'),
 'T13': ('던전 편성(mash) 변경·추가', '콘텐츠', '던전 전투 조합표에 몬스터 조합 줄을 넣거나 표를 바꿈', '같은 표를 바꾼 모드와 충돌(조합표 규칙으로 병합)', '몬스터 추가 시 편성 자동 추가'),
 'T14': ('새 지역(던전)', '콘텐츠', 'dungeons/<새 지역>/ + 지도·퀘스트·이벤트 보장', '퀘스트 생성표·이벤트 보장표 같은 공용 표를 함께 고쳐야 해 충돌 지점이 생김', '지역 추가 기능(공용 표는 병합 패치로)'),
 'T15': ('장신구 추가', '콘텐츠', '*.entries.trinkets.json 등으로 장신구·세트 추가', '세트에 필요한 장신구가 빠지면 엔진 오류(로그 확인됨)', '장신구 편집 + 세트 검사'),
 'T16': ('기벽·질병 추가', '콘텐츠', '*quirk_library.json 또는 원본 목록 덮어쓰기', '덮어쓰기면 T07 위험', '기벽 편집기'),
 'T17': ('마을 건물·이벤트', '콘텐츠', '새 건물 파일 또는 원본 건물·이벤트 수정', '원본 건물 파일 덮어쓰기는 충돌', '마을 편집'),
 'T18': ('규칙 변경', '데이터', 'shared/rules.json 덮어쓰기 또는 *.rules.json 접미사로 일부 값만', '접미사형은 일부 값만 바꿔 안전한 편, 덮어쓰기는 T07', '규칙 편집은 접미사형으로 출력'),
 'T19': ('원본이 안 쓰는 엔진 값 사용', '엔진', '원본 데이터엔 없지만 exe가 아는 필드·스탯·규칙 사용(종류 3)', 'exe 목록에 없으면 무효(오타 후보)', '편집기에서 엔진 값 목록 제공·검사'),
 'T19x': ('엔진 목록에 없는 값', '엔진', 'exe가 모르는 값(오타·무효 후보)', '조용히 무시되거나 오류', '검사 규칙'),
 'T20': ('DLC 내용 참조', '의존', 'DLC 영웅·몬스터·효과 id를 참조', 'DLC가 없으면 깨짐', '모드 정보에 DLC 필요 표시'),
 'T21': ('다른 모드에 의존', '의존', '다른 모드 폴더의 id·파일을 씀(공용 자산·패치 모드)', '의존 모드가 없거나 순서가 틀리면 깨짐', '의존성 표시·순서 자동 정렬'),
 'T22': ('DLL·실행 부속', '엔진', '.dll 파일 동봉(모드 DLL 또는 도구 부속)', '종류 4 또는 무관한 부속', '구분 표시'),
 'T23': ('FMOD 소리 순서 파일', '리소스', 'audio의 load_order·guid_overrides.json', '소리 모드끼리 순서 문제', '소리 모드 검사'),
 'T25': ('엔진이 합치는 같은 이름 부분 파일', '파일 배치', 'scripts/raid_settings.json처럼 같은 경로에 자기 항목만 넣음. 공식 DLC도 같은 방식', '엔진이 key 단위로 합치는 것으로 추정(런타임 미확인). 같은 key면 충돌', '해당 파일은 덮어쓰기로 보지 않음(병합 도구 engine_key)'),
 'T24': ('같은 모드의 다른 판', '배포', '같은 모드가 다른 판·다른 포장으로 있음', '둘 다 켜면 전부 충돌', '판 비교·하나만 켜기 안내'),
}

HERO_PARTS = [  # (key, name, required?, regex with {h})
 ('info', '능력치·스킬 정의 info.darkest', True, r'heroes/{h}/{h}\.info\.darkest$'),
 ('art', '애니메이션 연결 art.darkest', True, r'heroes/{h}/{h}\.art\.darkest$'),
 ('anim', '기본 애니메이션(스파인 skel/atlas)', True, r'heroes/{h}/anim/{h}\.sprite\.[a-z_]+\.skel$'),
 ('skins', '스킨 변형 폴더(_a~_d)', False, r'heroes/{h}/{h}_[a-z]/'),
 ('icons', '장비·스킬 아이콘', True, r'heroes/{h}/(icons_equip|.*skill|.*ability).*\.png$'),
 ('fx', '스킬 효과 fx', False, r'heroes/{h}/fx/'),
 ('upgrades', '마을 업그레이드 트리 upgrades.json', True, r'upgrades/heroes/{h}[^/]*\.upgrades\.json$'),
 ('mode_upgrades', '게임 모드별 업그레이드(광휘·피의 달·NG+)', False, r'modes/[^/]+/upgrades/heroes/{h}'),
 ('camping', '캠핑 스킬', True, r'raid/camping/[^/]*\.camping_skills\.json$'),
 ('loc', '현지화(이름·스킬 설명)', True, r'localization/.*\.(string_table\.xml|loc2)$'),
 ('buffs', '버프 정의 *.buffs.json', False, r'shared/buffs/[^/]*\.buffs\.json$'),
 ('effects', '효과 정의 *.effects.darkest', False, r'effects/[^/]*\.effects\.darkest$'),
 ('traits', '성향 대사(trait_library)', False, r'shared/trait/[^/]*trait_library\.json$'),
 ('audio', '소리 bank·guid', False, r'audio/.*{h}.*\.(bank|json)$'),
 ('trinkets', '전용 장신구', False, r'trinkets/[^/]*\.trinkets\.json$'),
 ('town', '마을 이벤트·보급품', False, r'campaign/(town_events|provision)/'),
 ('party_name', '파티 이름', False, r'shared/party_name/'),
]
def hero_parts(spec, heroes):
    paths = [strip_prefix(p).lower() for p, _ in mod_files(spec)]
    res = {}
    for h in heroes:
        hh = re.escape(h.lower()); got = {}
        for key, _, _, rx in HERO_PARTS:
            r = re.compile(rx.replace('{h}', hh))
            got[key] = sum(1 for p in paths if r.search(p))
        res[h] = got
    return res

out = {'기법': {k: dict(zip(('이름', '갈래', '방법', '위험', '모드 생성·관리 기능'), v)) for k, v in CATALOG.items()}, '모드별': {}}
use = collections.defaultdict(list); HEROES = {}
for name, spec in cfg['mods'].items():
    card = dict(cards.get(name, {})); card['_pk'] = spec.get('profile_key', name)
    T = techniques_of(name, spec, card)
    title = card.get('기본', {}).get('이름', spec.get('title', name))
    out['모드별'][name] = {'이름': title, '유형': card.get('유형'), '기법': {k: {'수': len(v), '예': v[:5]} for k, v in sorted(T.items()) if v}}
    for k, v in T.items():
        if v: use[k].append((name, title, len(v)))
    hs = (card.get('영웅 폴더') or {}).get('신규', [])
    if hs: HEROES[name] = {'이름': title, '영웅': hero_parts(spec, hs)}
for k in CATALOG:
    u = sorted(use.get(k, []), key=lambda x: -x[2])
    out['기법'][k]['사용 모드 수'] = len(u)
    out['기법'][k]['대표 예'] = [f'{t} ({n})' for _, t, n in u[:6]]
tot = collections.Counter(); n = 0
for m in HEROES.values():
    for h, got in m['영웅'].items():
        n += 1
        for k, v in got.items(): tot[k] += 1 if v else 0
out['새 영웅 구성 요소'] = {'영웅 수': n, '요소': [{'키': k, '이름': nm, '필수 후보': req, '갖춘 영웅 비율': round(tot[k] / n, 2) if n else 0} for k, nm, req, _ in HERO_PARTS], '모드별': HEROES}
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=1)
print('heroes', n); [print(' ', e) for e in out['새 영웅 구성 요소']['요소']]
for k in CATALOG: print(k, CATALOG[k][0], len(use.get(k, [])))
