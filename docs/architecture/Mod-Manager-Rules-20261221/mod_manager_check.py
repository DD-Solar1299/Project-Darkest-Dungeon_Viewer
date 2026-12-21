"""Mod manager check (prototype): run the unified rule set on an ordered list of enabled mods.
usage: python3 -I mod_manager_check.py <dd1_root> <rules.json> <out.json> name=root [name=root ...] [--log=app.log --ev=engine_validation_rules.json]
Mods are given as in the in-game mod list, top first (top wins on the same path / same id).
Static checks only; each finding names its rule id, so the program can show the rule's meaning, evidence level and fix."""
import collections, hashlib, json, os, re, sys

DD1, RULES, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
OPT = dict(a[2:].split('=', 1) for a in sys.argv[4:] if a.startswith('--'))
MODS = [tuple(a.split('=', 1)) for a in sys.argv[4:] if not a.startswith('--')]
RULE = {r['id']: r for r in json.load(open(RULES))['규칙']}
F = []
def find(rule, mod, where, detail=''):
    F.append({'규칙': rule, '심각도': RULE[rule]['심각도'], '모드': mod, '위치': where, '내용': detail})

def walk(root):
    m = {}
    for dp, _, fn in os.walk(root):
        for f in fn:
            rel = os.path.relpath(os.path.join(dp, f), root).replace('\\', '/')
            m.setdefault(rel.lower(), os.path.join(dp, f))
    return m
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def text(p): return open(p, encoding='utf-8-sig', errors='replace').read()
DATA = ('.darkest', '.json')
META = re.compile(r'(^|/)(project\.xml|preview_icon\.png|modfiles\.txt)$|\.(txt|pdf|url|lnk|md)$', re.I)
WHOLE = set(json.load(open(RULES))['공용 목록 파일'])

base = walk(DD1)
base = {k: v for k, v in base.items() if not k.startswith(('mods/', '_windows', 'dlc/dlc/'))}
idx = {n: walk(r) for n, r in MODS}

# ---- L: install / structure
for n, r in MODS:
    top = os.listdir(r)
    known = {'heroes', 'monsters', 'effects', 'shared', 'campaign', 'dungeons', 'localization', 'trinkets', 'raid', 'audio', 'fx', 'panels', 'colours', 'upgrades', 'inventory', 'scripts', 'curios', 'loot', 'maps', 'modes', 'props', 'overlays', 'fe_flow', 'activity_log', 'loading_screen', 'cursors', 'scrolls', 'dlc', 'video', 'fonts', 'raid_results', 'game_over', 'shaders'}
    if not any(t.lower() in known for t in top):
        sub = [t for t in top if os.path.isdir(os.path.join(r, t)) and any(s.lower() in known for s in os.listdir(os.path.join(r, t)))]
        find('L01', n, '/', f'게임 폴더가 한 단계 아래 {sub[:2]}에 있음' if sub else '게임 데이터 폴더가 없음')
    if 'project.xml' not in idx[n]: find('L02', n, 'project.xml')
    dl = [k for k in idx[n] if k.startswith('dlc/')]
    if dl: find('L03', n, dl[0], f'모드 안 dlc 경로 파일 {len(dl)}개')
    dll = [k for k in idx[n] if k.endswith('.dll')]
    if dll: find('L04', n, dll[0], f'DLL {len(dll)}개')

# file names the engine will not pick up, and syntax problems
for n, _ in MODS:
    for k, p in idx[n].items():
        if re.search(r'trait_library\.[^/]+\.json$', k) and not k.endswith('trait_library.json'):
            find('L06', n, k, '엔진 탐색 규칙 .*trait_library.json에 맞지 않음')
        if k.endswith('.darkest'):
            t = text(p)
            if t.lstrip().startswith(('{', '[')): find('L07', n, k, '.darkest 파일에 JSON 내용')
            else:
                c = len(re.findall(r'"\.[A-Za-z_]', t))
                if c: find('L07', n, k, f'값 뒤 띄어쓰기 빠짐("값".필드) {c}곳')
        elif k.endswith('.string_table.xml'):
            import xml.etree.ElementTree as ET
            raw = open(p, 'rb').read().lstrip(b'\xef\xbb\xbf')
            try: ET.fromstring(raw)
            except ET.ParseError as e:
                if 'declaration not at start' in str(e):
                    try: ET.fromstring(raw.lstrip()); find('L07', n, k, 'XML 선언 앞에 공백(엔진 허용 여부 미확인)'); continue
                    except ET.ParseError as e2: e = e2
                find('L07', n, k, f'XML 문법 오류: {e}')

# same mod, different version: >=80% of the smaller mod's data files identical
dsig = {n: {(k, sha(p)) for k, p in idx[n].items() if k.endswith(DATA)} for n, _ in MODS}
for i, (a, _) in enumerate(MODS):
    for b, _ in MODS[i + 1:]:
        small = min(len(dsig[a]), len(dsig[b]))
        if small >= 5 and len(dsig[a] & dsig[b]) >= 0.8 * small: find('L05', a, '/', f'{b}와 데이터 {len(dsig[a] & dsig[b])}/{small} 같음')

# ---- C: same path between enabled mods (top wins)
owners = collections.defaultdict(list)
for n, _ in MODS:
    for k, p in idx[n].items():
        if not META.search(k): owners[k].append((n, p))
for k, own in owners.items():
    if len(own) < 2: continue
    hs = {n: sha(p) for n, p in own}
    if len(set(hs.values())) == 1: find('C09', own[0][0], k, '같은 내용'); continue
    bsha = sha(base[k]) if k in base else None
    for n, p in own[1:]:
        if bsha and hs[own[0][0]] == bsha: find('C06', own[0][0], k, f'위 모드 {own[0][0]}의 원본 사본이 {n}의 변경을 덮음')
    if k in WHOLE or re.search(r'(trait_library|quirk_library|camping_skills|rules|buffs|plot_quests|town_events.*|building)\.json$', k): rid = 'C01'
    elif re.search(r'\.(info|art)\.darkest$|override', k): rid = 'C02'
    elif k.endswith('.mash.darkest'): rid = 'C03'
    elif k.endswith(DATA): rid = 'C04'
    else: rid = 'C08'
    find(rid, own[0][0], k, '이김: ' + own[0][0] + ' / 짐: ' + ', '.join(n for n, _ in own[1:]))

# ---- T: technique warnings per mod
for n, _ in MODS:
    for k, p in idx[n].items():
        if k in base and k.endswith(DATA):
            if sha(p) == sha(base[k]): find('T02', n, k, '원본과 같은 사본')
            elif k == 'colours/base.colours.darkest': find('T07C', n, k, '원본 색상표 덮어쓰기')
            elif k in WHOLE: find('T07', n, k, '공용 목록 파일 통째 덮어쓰기')
    heroes = {k.split('/')[1] for k in idx[n] if k.startswith('heroes/') and k.count('/') >= 2}
    for h in heroes:
        if f'heroes/{h}/{h}.info.darkest' not in idx[n] and not any(k.startswith(f'heroes/{h}/') for k in base):
            find('T04R', n, f'heroes/{h}/', 'info 없는 영웅 폴더(게임에 안 나옴)')

# ---- collect definitions across base + enabled mods (for reference checks)
def files(pattern):
    out = []
    for k, p in base.items():
        if re.search(pattern, k): out.append(('원본', k, p))
    for n, _ in MODS:
        for k, p in idx[n].items():
            if re.search(pattern, k): out.append((n, k, p))
    return out
def load_json(p):
    t = text(p)
    try: return json.loads(t)
    except Exception:
        try: return json.loads(re.sub(r',\s*([}\]])', r'\1', t))
        except Exception: return None

def winners(pattern):
    # same path: the top enabled mod wins, else the original; different file names all load (suffix add)
    w = {}
    for src, k, p in files(pattern):
        if k not in w or w[k][0] == '원본': w[k] = (src, p)
    return w

# events (later files of the same path replace earlier ones: keep the winning file per path)
win = winners(r'town_events.*\.events\.json$')
events = set()
for k, (src, p) in win.items():
    d = load_json(p) or {}
    for e in d.get('events', []): events.add(e.get('id'))
gwin = winners(r'quest_type_event_guarantees\.json$')
for k, (src, p) in gwin.items():
    d = load_json(p) or {}
    for g in d.get('quest_type_event_guarantees', []):
        if g.get('event_id') and g['event_id'] not in events:
            find('R01', src, k, f'event_id {g["event_id"]}가 켜진 모드·원본 어디에도 없음')

# trinket sets need >= 2 trinkets of the set
tr_sets = collections.Counter(); set_src = {}
for src, k, p in files(r'trinkets\.json$'):
    d = load_json(p) or {}
    for e in d.get('entries', []):
        if e.get('set_id'): tr_sets[e['set_id']] += 1
    for s in d.get('sets', []):
        set_src[s.get('id')] = (src, k)
for sid, (src, k) in set_src.items():
    if tr_sets[sid] < 2: find('R02', src, k, f'세트 {sid}: 장신구 {tr_sets[sid]}개')

# quirks: incompatible quirk must exist
quirks, inc = set(), []
for k, (src, p) in winners(r'quirk_library\.json$').items():
    d = load_json(p) or {}
    for q in d.get('quirks', []):
        quirks.add(q.get('id'))
        for x in q.get('incompatible_quirks', []) or []: inc.append((src, k, q.get('id'), x))
pairs = {(q, x) for _, _, q, x in inc}
for src, k, qid, x in inc:
    if x not in quirks: find('R03', src, k, f'{qid}의 상호 배제 대상 {x} 없음')
    elif (x, qid) not in pairs and src != '원본': find('R04', src, k, f'{qid}→{x} 배제, 반대 방향 없음')

# effects: stress effect must be queued; on_hit/on_miss defined
EFF = re.compile(r'^\s*effect:(.*)$', re.M)
def joined(t):  # .darkest records may continue on the next line starting with .field
    return re.sub(r'\n[ \t]*(?=\.[A-Za-z_])', ' ', t)
for src, k, p in files(r'\.effects\.darkest$|^effects/.*\.darkest$'):
    if src == '원본': continue
    for m in EFF.finditer(joined(text(p))):
        body = m.group(1).split('//')[0]
        nm = re.search(r'\.name\s+"([^"]+)"', body)
        nm = nm.group(1) if nm else '?'
        if re.search(r'\.stress\s+-?\d', body) and not re.search(r'\.queue\s+true', body): find('E02', src, k, nm)
        if not re.search(r'\.on_hit\s', body) and not re.search(r'\.on_miss\s', body): find('E03', src, k, nm)

# ---- P: merge patches (project.xml title "Merge Patch" + its report)
order = [n for n, _ in MODS]
for n, r in MODS:
    px = os.path.join(r, 'project.xml')
    if os.path.exists(px) and 'Merge Patch' in text(px):
        rep = r.rstrip('/') + '_report.json'
        rj = json.load(open(rep)) if os.path.exists(rep) else {}
        merged = rj.get('우선순위(위가 이김)', [])
        for fr in rj.get('파일', []):
            if fr.get('원본 복원 수'): find('P03', n, fr['경로'], f'패치가 원본 항목 {fr["원본 복원 수"]}개 복원(모드에서 빠져 있던 것)')
        for m in merged:
            if m not in order: find('P02', n, 'project.xml', f'병합 대상 {m}가 꺼져 있음')
            elif order.index(m) < order.index(n): find('P01', n, 'project.xml', f'패치가 {m}보다 아래에 있음')

# ---- log: map app.log ERROR/WARNING lines to rules (EV log_regex + extra patterns)
LOGRES = None
if 'log' in OPT:
    rules_json = json.load(open(RULES))
    ev2rule = {e: r['id'] for r in rules_json['규칙'] for e in r['관련 엔진 규칙']}
    pats = []
    for e in json.load(open(OPT['ev']))['rules']:
        if e.get('log_regex'):
            try: pats.append((e['id'], ev2rule.get(e['id']), re.compile(e['log_regex'])))
            except re.error: pass
    for x in rules_json['로그 추가 패턴']: pats.append((x['id'], x['규칙'], re.compile(x['regex'])))
    lines = [l.rstrip('\n') for l in open(OPT['log'], encoding='utf-8', errors='replace') if re.search(r'ERROR|WARN', l)]
    hit, miss, by = 0, collections.Counter(), collections.Counter()
    for l in lines:
        m = next(((i, r) for i, r, rx in pats if rx.search(l)), None)
        if m:
            hit += 1; by[(m[0], m[1])] += 1
        else: miss[re.sub(r'\d+', '#', l.split(':', 2)[-1].strip())[:90]] += 1
    for (i, r), c in by.items():
        if r: F.append({'규칙': r, '심각도': RULE[r]['심각도'], '모드': '(로그)', '위치': i, '내용': f'로그 {c}줄'})
    LOGRES = {'경고·오류 줄': len(lines), '연결됨': hit, '패턴별': {f'{i}→{r or "-"}': c for (i, r), c in by.most_common()}, '연결 안 된 줄(상위)': dict(miss.most_common(15))}

# identical findings (same rule/mod/place/detail) are reported once
seen, U = set(), []
for f in F:
    key = (f['규칙'], f['모드'], f['위치'], f['내용'])
    if key not in seen: seen.add(key); U.append(f)
F = U
summary = collections.Counter(f['규칙'] for f in F)
per_mod = collections.defaultdict(collections.Counter)
for f in F: per_mod[f['규칙']][f['모드']] += 1
res = {'켜진 모드(위가 이김)': order, '규칙별 건수': dict(sorted(summary.items())), '심각도별': dict(collections.Counter(f['심각도'] for f in F)), '규칙별 모드별 건수': {k: dict(v) for k, v in sorted(per_mod.items())}, '로그 대조': LOGRES, '발견': F}
json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1)
for k, v in sorted(summary.items()): print(k, RULE[k]['이름'], v)
