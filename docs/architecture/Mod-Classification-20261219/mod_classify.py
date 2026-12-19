"""Apply the DD1 mod classification standard (7 axes) to analysed overhauls.
Inputs: classify_config.json (file inventories + text sources per mod), DD1 inventory,
overhaul_profiles.json / overhaul_deltas_vs_DD1.json / id_redefine_counts.json from overhaul_compare.py.
Output: mod_cards.json, conflict_matrix.json (static, no game execution)."""
import csv, json, os, re, sys, collections, glob
sys.path.insert(0, os.path.dirname(__file__))
import overhaul_compare as oc

cfg = json.load(open(sys.argv[1])); OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
META = re.compile(r'^(project\.xml|modfiles\.txt|preview_icon\.png|[^/]+\.(txt|pdf|md|url|docx?|rtf|ini|log))$', re.I)
DATA_EXT = {'.darkest', '.json', '.csv'}
RES_EXT = {'.ogv', '.png', '.skel', '.atlas', '.bank', '.bnk', '.ogg', '.wav', '.webm', '.bik', '.ttf', '.fnt', '.cur', '.ani', '.jpg'}
AREA = [  # (prefix, area)
    ('heroes/', '영웅'), ('monsters/', '몬스터·스킬'), ('dungeons/', '지역·편성·퀘스트'), ('campaign/quest', '지역·편성·퀘스트'),
    ('raid/actor_dot', '전투 체계'), ('effects/', '전투 체계'), ('shared/buffs', '전투 체계'), ('shared/trait', '전투 체계'),
    ('trinkets/', '아이템'), ('shared/quirk', '아이템'), ('inventory/', '아이템'), ('loot/', '아이템'), ('curios/', '아이템'),
    ('campaign/town', '마을'), ('campaign/estate', '마을'), ('upgrades/', '마을'), ('campaign/town_events', '마을'),
    ('shared/rules.json', '규칙'), ('localization/', '현지화'),
    ('audio/', '리소스'), ('fx/', '리소스'), ('panels/', '리소스'), ('overlays/', '리소스'), ('props/', '리소스'),
    ('loading_screen/', '리소스'), ('scrolls/', '리소스'), ('fonts/', '리소스'), ('video/', '리소스'), ('cursors/', '리소스'), ('colours/', '리소스'),
]
CONTENT_AREAS = ['영웅', '몬스터·스킬', '지역·편성·퀘스트', '전투 체계', '아이템', '마을']
DDML_FIELDS = {'buff_icon': r'"buff_icon"|\.buff_icon\b', '_type_additional_effect(s|_ids)': r'_type_additional_effect',
               'immune_kill/control/capture': r'immune_(kill|control|capture)', 'info immune:': r'(^|\n|\\n|\')immune:',
               'level_cap:': r'(^|\n|\\n|\')level_cap:', 'level_up_buff:': r'(^|\n|\\n|\')level_up_buff:'}
DLC_NAMES = {'580100': 'Crimson Court', '702540': 'Shieldbreaker', '735730': 'Color of Madness', '445700': 'Musketeer',
             '1117860': 'Arena', '4964110': "Fire's Edge"}

def strip_prefix(p):
    p = p.replace('\\', '/').lstrip('/')
    m = re.match(r'dlc/[^/]+/(features/[^/]+/)?', p)
    return p[m.end():] if m else p

def area_of(p):
    for pre, a in AREA:
        if p.startswith(pre): return a
    return '기타'

# ---- DD1 baseline
dd1 = [r for r in csv.DictReader(open(cfg['DD1_inventory'], encoding='utf-8-sig'))]
dd1_paths = set(); dd1_core_paths = set(); dd1_raw = set(); dlc_only = collections.defaultdict(set)
core_monsters, core_heroes = set(), set()
dlc_sha = {r['sha256'] for r in dd1 if r['relpath'].replace('\\', '/').startswith('dlc/')}
dlc_stripped = {strip_prefix(r['relpath'].replace('\\', '/')).lower() for r in dd1 if re.match(r'dlc/[0-9]', r['relpath'].replace('\\', '/'))}
dd1_sha_by_path = {}
dlc_copy_paths = set()  # core paths whose bytes equal a dlc file (copied DLC content in this install)
for r in dd1:
    p = r['relpath'].replace('\\', '/')
    if p.startswith('mods/') or p.startswith('_windows') or p.startswith('dlc/dlc/') or p.startswith('dlc/1117860'): continue
    if any(p.startswith(x) for x in cfg.get('DD1_exclude', [])): continue
    sp = strip_prefix(p); dd1_paths.add(sp.lower()); dd1_raw.add(p.lower()); dd1_sha_by_path.setdefault(sp.lower(), set()).add(r['sha256'])
    m = re.match(r'(monsters|heroes)/([^/]+)/', sp)
    if not p.startswith('dlc/'):
        dd1_core_paths.add(sp.lower())
        if r['sha256'] in dlc_sha or sp.lower() in dlc_stripped: dlc_copy_paths.add(sp.lower()); continue
        if m and not sp.endswith('.png'): (core_monsters if m.group(1) == 'monsters' else core_heroes).add(m.group(2).lower())
    elif m:
        did = p.split('/')[1].split('_')[0]; dlc_only[(m.group(1), m.group(2).lower())].add(did)
dlc_only = {k: v for k, v in dlc_only.items() if k[1] not in (core_monsters if k[0] == 'monsters' else core_heroes)}
top_dirs = {p.split('/')[0] for p in dd1_paths if '/' in p}

core_text = []
for root, _, fs in os.walk(cfg['DD1_text_root']):
    rel = os.path.relpath(root, cfg['DD1_text_root']).replace('\\', '/')
    if rel.startswith('dlc') or rel.startswith('mods'): continue
    for f in fs:
        if (rel + '/' + f).lower().lstrip('./') in dlc_copy_paths: continue
        if f.endswith(('.darkest', '.json')):
            try:
                t = open(os.path.join(root, f), encoding='utf-8', errors='ignore').read()
                if t.count('dlc/') < 5: core_text.append(t)  # skip hash/path manifests
            except OSError: pass
core_text = '\n'.join(core_text)
def wref(n, t): return len(re.findall(r'(?<![A-Za-z0-9_])' + re.escape(n) + r'(?![A-Za-z0-9_])', t))
core_refs = {k for k in dlc_only if wref(k[1], core_text)}
prof = json.load(open(cfg['profiles'])); deltas = json.load(open(cfg['deltas'])); idr = json.load(open(cfg['id_redefine']))

def mod_files(spec):
    rows = list(csv.DictReader(open(spec['inventory'], encoding='utf-8-sig')))
    if 'source' in rows[0]:
        rows = [r for r in rows if r['source'] == spec['source']]
        return [(r['path'].replace('\\', '/'), int(r['size'] or 0), r.get('sha256', '')) for r in rows]
    out = []
    for r in rows:
        p = r['relpath'].replace('\\', '/')
        if any(p.startswith(s) for s in spec.get('skip', [])): continue
        pre = spec.get('strip_prefix', '')
        if pre:
            if not p.startswith(pre): continue
            p = p[len(pre):]
        if spec.get('strip_features'): p = re.sub(r'^features/[^/]+/', '', p)
        out.append((p, int(r['size_bytes'] or 0), r.get('sha256', '')))
    return out

def mod_text(spec):
    buf = []
    for g in spec['text']:
        for f in (glob.glob(g, recursive=True) if any(c in g for c in '*?') else [g]):
            if os.path.isfile(f) and os.path.splitext(f)[1].lower() in ('.darkest', '.json', '.jsonl', '.csv'):
                try: buf.append(open(f, encoding='utf-8', errors='ignore').read())
                except OSError: pass
    return '\n'.join(buf)

cards, idsets, pathsets = {}, {}, {}
for name, spec in cfg['mods'].items():
    files = mod_files(spec)
    if spec.get('standalone'):
        files = [(p, s, h) for p, s, h in files if not re.match(r'_(windows|linux|mac|osx)', p, re.I)]
    body = [(strip_prefix(p) if spec.get('standalone') else p, s, h) for p, s, h in files if not META.match(p)]
    RUNTIME = re.compile(r'(^|/)(sdl2|fmod|fmodstudio|glew32|steam_api|steam_api64|libsteam_api)\.dll$', re.I)
    tool_dll = [p for p, _, _ in body if p.lower().endswith('.dll') and (RUNTIME.search(p) or p.lower().startswith('localization/'))]
    mod_dll = [p for p, _, _ in body if p.lower().endswith('.dll') and p not in tool_dll]
    dlc_path_files = [p for p, _, _ in body if p.lower().startswith('dlc/')]
    exts = collections.Counter(os.path.splitext(p)[1].lower() for p, _, _ in body)
    identical = [p for p, _, h in body if h and h in dd1_sha_by_path.get(strip_prefix(p).lower(), ())]
    ident_set = set(identical)
    data_files = [p for p, _, _ in body if os.path.splitext(p)[1].lower() in DATA_EXT and p not in ident_set]
    res_files = [p for p, _, _ in body if os.path.splitext(p)[1].lower() in RES_EXT]
    has_data = bool(data_files); has_dll = bool(mod_dll)
    has_res = any(exts[e] for e in RES_EXT)
    form = '혼합' if has_data and has_dll else 'DLL' if has_dll else '데이터' if has_data else '리소스 전용' if has_res else '기타'
    areas = collections.defaultdict(lambda: {'추가': 0, '덮어쓰기': 0})
    over_files, add_files, outside = [], [], []
    for p, s, h in body:
        lp = p.lower(); a = area_of(strip_prefix(lp))
        if p.lower().endswith('.dll') and p in tool_dll: a = '기타'
        if (lp in dd1_raw) if lp.startswith('dlc/') else (lp in dd1_paths): areas[a]['덮어쓰기'] += 1; over_files.append(p)
        else: areas[a]['추가'] += 1; add_files.append(p)
        if '/' in lp and lp.split('/')[0] not in top_dirs | {'dlc'}: outside.append(p)
    ca = [a for a in CONTENT_AREAS if a in areas]
    # monster / hero folders: new vs redefined base id
    mfold = {(m.group(1), m.group(2).lower()) for p, _, _ in body for m in [re.match(r'(monsters|heroes)/([^/]+)/', strip_prefix(p))] if m}
    def base_has(kind, n): return (n in (core_monsters if kind == 'monsters' else core_heroes)) or (kind, n) in dlc_only
    touched = collections.defaultdict(lambda: {'over': 0, 'add': 0})
    for p, _, _ in body:
        sp = strip_prefix(p).lower(); m = re.match(r'(monsters|heroes)/([^/]+)/', sp)
        if m and base_has(m.group(1), m.group(2)):
            touched[(m.group(1), m.group(2))]['over' if sp in dd1_paths else 'add'] += 1
    new_m = sorted(n for k, n in mfold if k == 'monsters' and not base_has(k, n))
    over_m = sorted(n for (k, n), v in touched.items() if k == 'monsters' and v['over'])
    addto_m = sorted(n for (k, n), v in touched.items() if k == 'monsters' and not v['over'])
    info_of = {strip_prefix(p).lower() for p, _, _ in body if p.lower().endswith('.info.darkest')}
    new_h = sorted(n for k, n in mfold if k == 'heroes' and not base_has(k, n) and f'heroes/{n}/{n}.info.darkest' in info_of)
    res_only_h = sorted(n for k, n in mfold if k == 'heroes' and not base_has(k, n) and n not in new_h)
    over_h = sorted(n for k, n in mfold if k == 'heroes' and base_has(k, n) and any(strip_prefix(p).lower() == f'heroes/{n}/{n}.info.darkest' for p, _, _ in body))
    addto_h = sorted(n for k, n in mfold if k == 'heroes' and base_has(k, n) and n not in over_h)
    # type judgment
    pk = spec['profile_key']; d = deltas.get(pk, {}); r2 = idr.get(pk, {})
    redef = {k: r2[k]['id_redefine_in_additive_file'] for k in ('buff', 'effect', 'quirk', 'trait') if k in r2 and r2[k]['id_redefine_in_additive_file']}
    t3 = {'new_buff_stat_types': d.get('new_buff_stat_types', []), 'new_buff_rule_types': d.get('new_buff_rule_types', []),
          'new_effect_fields': d.get('new_effect_fields', []), 'new_monster_skill_fields': d.get('new_monster_skill_fields', [])}
    unknown3 = []
    if cfg.get('exe_catalog'):
        cat = open(cfg['exe_catalog'], encoding='utf-8').read()
        for k in list(t3):
            ok = lambda v: v.lstrip('.') in cat or v.endswith('_effects')  # exe has the generic .%s_effects field
            keep = [v for v in t3[k] if ok(v)]; unknown3 += [v for v in t3[k] if not ok(v)]; t3[k] = keep
    kinds = []
    if add_files: kinds.append('추가')
    if over_files: kinds.append('1')
    if redef: kinds.append('2')
    if any(t3.values()): kinds.append('3')
    if has_dll: kinds.append('4')
    embedded = sorted({p.split('/')[1] for p, _, _ in body if p.startswith('mods/') and p.count('/') >= 2}) if spec.get('standalone') else []
    if spec.get('standalone'): outside = []
    if spec.get('install_outside_mods'): kinds.append('5')
    elif outside: kinds.append('5 후보')
    text = mod_text(spec)
    ddml = {k: len(re.findall(rx, text)) for k, rx in DDML_FIELDS.items()}
    ddml = {k: v for k, v in ddml.items() if v}
    dlc_dep = collections.Counter()
    defined_self = {n for _, n in mfold}
    for (kind, n), dids in dlc_only.items():
        if n in defined_self or len(n) < 5 or n in ('thing',) or (kind, n) in core_refs: continue
        c = wref(n, text)
        if c:
            for did in dids: dlc_dep[DLC_NAMES.get(did, did) + ':' + n] += c
    dlc_sum = collections.Counter()
    for k, v in dlc_dep.items(): dlc_sum[k.split(':')[0]] += v
    P = prof.get(pk, {})
    content_files = sum(areas[a]['추가'] + areas[a]['덮어쓰기'] for a in CONTENT_AREAS if a in areas)
    content_over = sum(areas[a]['덮어쓰기'] for a in CONTENT_AREAS if a in areas)
    sig_areas = [a for a in CONTENT_AREAS if a in areas and (areas[a]['추가'] + areas[a]['덮어쓰기']) >= 10]
    rules_over = areas.get('규칙', {}).get('덮어쓰기', 0) > 0
    if spec.get('type_override'): mtype = spec['type_override']
    elif form == '리소스 전용': mtype = '외형·리소스'
    elif not new_h and not new_m and not has_dll and len(data_files) <= 3 and len(res_files) >= 0.8 * len([p for p, _, _ in body if not p.lower().startswith('localization/')]): mtype = '외형·리소스'
    elif has_dll and not has_data: mtype = '기능 라이브러리/DLL'
    elif (new_h or len(over_h) >= 5 or rules_over) and len(sig_areas) >= 5: mtype = '대형 오버홀'
    elif new_h and len(sig_areas) < 5: mtype = '영웅 추가'
    elif len(new_m) >= 10 and areas.get('지역·편성·퀘스트', {}).get('추가', 0) >= 10: mtype = '지역·콘텐츠 추가'
    elif len(new_m) == 0 and (addto_m or over_m): mtype = '밸런스·난이도'
    else: mtype = '지도·편의·UI'
    type_basis = {'의미 있는 콘텐츠 영역(파일 10개 이상)': sig_areas, '새 영웅': len(new_h), '원본 영웅 info 덮어쓰기': len(over_h),
                  'rules.json 덮어쓰기': rules_over, '새 몬스터 계열': len(new_m), '콘텐츠 파일 중 덮어쓰기 비율': round(content_over / content_files, 3) if content_files else 0}
    card = {
        '기본': {'이름': spec['title'], '설치 위치': spec.get('install_location', 'mods'), '출처': spec['origin'], '파일 수': len(body), '크기(MB)': round(sum(s for _, s, _ in body) / 1e6, 1),
                 '확장자 상위': exts.most_common(8)},
        '모드 종류': kinds, '모드 종류 근거': {'추가 파일': len(add_files), '덮어쓰기 파일': len(over_files), '덮어쓰기 중 원본과 같은 내용': len(identical), '실제 데이터 파일(같은 사본 제외)': len(data_files), 'ID 재정의': redef,
                                         '원본 미사용 엔진 값(3)': {k: len(v) for k, v in t3.items() if v}, '엔진 목록에 없는 값(오타·무효 후보)': unknown3, '설치 폴더 밖 후보(5)': outside[:10]},
        '형태': form, '유형': mtype, '유형 근거': type_basis, '영향 영역': {a: dict(v) for a, v in sorted(areas.items())}, '콘텐츠 영역 수': len(ca),
        '몬스터 폴더': {'신규': len(new_m), '원본 파일 덮어쓰기': len(over_m), '원본 폴더에 파일만 추가(변형 등)': len(addto_m), '덮어쓴 원본 목록': over_m[:40]},
        '영웅 폴더': {'신규': new_h, '원본 info 덮어쓰기': over_h, '원본 폴더에 파일만 추가': addto_h, '새 폴더지만 info 없음(리소스만)': res_only_h},
        '도구 부속 DLL(모드 아님)': tool_dll, '내장 모드(독립 실행형)': embedded, 'dlc 경로 파일(적용 미확인)': len(dlc_path_files),
        '의존성': {'DDModLoader': ddml or '없음', 'DLC 참조(후보, 횟수)': dict(dlc_sum) or '없음', 'DLC 참조 상위': dlc_dep.most_common(8)},
        '덮어쓴 원본 파일(주요)': sorted(f for f in over_files if re.search(r'(rules\.json|quirk_library|trait_library|base\.buffs|base\.effects|monster_brains|camping_skills|\.info\.darkest$)', f))[:30],
        '요약 수치 원자료': {k: P.get(k) for k in ('monster_dirs', 'monster_skill_unique', 'effect_count', 'buff_count', 'quirk_count', 'disease_count', 'actor_dot_entries') if k in P},
    }
    cards[name] = card
    pathsets[name] = {p.lower() for p, _, _ in body if not spec.get('standalone')}
    # ids for conflicts
    I = collections.defaultdict(set)
    I['monster_folder'] = {n for k, n in mfold if k == 'monsters'}; I['hero_folder'] = {n for k, n in mfold if k == 'heroes'}
    idsets[name] = (I, spec.get('standalone', False), spec)

# id sets via overhaul_compare loaders (buff/effect/quirk/trait/trinket)
for name, (I, standalone, spec) in idsets.items():
    ls = spec['loader']
    if ls['type'] == 'raw':
        recs, js = [], []
        for root in ls['roots']:
            a, b = oc.load_raw(root, ls.get('skip', [])); recs += a; js += b
    else:
        recs, js = oc.load_decl(ls['dsl'], ls['json'])
    for r in recs:
        if r['kind'] == 'effect':
            n = oc.first(r['props'], 'name')
            if n: I['effect'].add(n)
    for j in js:
        o = j['object']
        if not isinstance(o, dict): continue
        for key, kind in (('buffs', 'buff'), ('quirks', 'quirk'), ('traits', 'trait'), ('entries', 'trinket')):
            for x in o.get(key) or []:
                if isinstance(x, dict) and x.get('id'): I[kind].add(x['id'])

names = [n for n in cfg['mods'] if not idsets[n][1]]
matrix = {}
for i, a in enumerate(names):
    for b in names[i + 1:]:
        sp = pathsets[a] & pathsets[b]
        ids = {k: len(idsets[a][0][k] & idsets[b][0][k]) for k in ('buff', 'effect', 'quirk', 'trait', 'trinket', 'monster_folder', 'hero_folder')}
        whole = sorted(p for p in sp if re.search(r'(rules\.json|quirk_library\.json|trait_library|base\.buffs|base\.effects|camping_skills)', p))
        score = len(sp) + sum(v for k, v in ids.items() if not k.endswith('_folder'))
        grade = '높음' if whole or score >= 200 else '중간' if score >= 20 else '낮음' if score else '없음'
        matrix[f'{a}|{b}'] = {'같은 경로 파일': len(sp), '같은 id': ids, '통째 파일 겹침': whole[:10], '등급': grade,
                              '예시 경로': sorted(sp)[:8]}
for n in names:
    worst = [v['등급'] for k, v in matrix.items() if n in k.split('|')]
    order = ['없음', '낮음', '중간', '높음']
    cards[n]['충돌(설치 표본 간)'] = max(worst, key=order.index) if worst else '없음'
json.dump(cards, open(os.path.join(OUT, 'mod_cards.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(matrix, open(os.path.join(OUT, 'conflict_matrix.json'), 'w'), ensure_ascii=False, indent=1)
for n, c in cards.items():
    print(n, c['형태'], c['모드 종류'], c['콘텐츠 영역 수'], c['몬스터 폴더'], c['영웅 폴더'], c['의존성']['DDModLoader'], c['의존성']['DLC 참조(후보, 횟수)'], c.get('충돌(설치 표본 간)'))
for k, v in matrix.items(): print(k, v['등급'], v['같은 경로 파일'], v['같은 id'], v['통째 파일 겹침'][:3])
