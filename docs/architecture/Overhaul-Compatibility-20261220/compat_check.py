"""Overhaul compatibility check (static) for the mod manager.
For each mod pair: same-path files (content-compared against each other and DD1), same ids defined in both
(definition-compared), whole-list json overlaps (merge feasibility by entry id), folder id clashes.
Winner rule (measured, GR-LAB): later read wins = the mod higher in the in-game mod list wins; within one mod the later file name wins.
usage: python3 -I compat_check.py <classify_config.json> <mods comma list> <out.json>
"""
import csv, json, os, re, sys, itertools, collections, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import overhaul_compare as oc
cfg = json.load(open(sys.argv[1])); MODS = sys.argv[2].split(','); OUT = sys.argv[3]
META = re.compile(r'^(project\.xml|modfiles\.txt|preview_icon\.png|[^/]+\.(txt|pdf|md|url|docx?|rtf|ini|log|lnk|zip))$', re.I)

def strip(p):
    p = p.replace('\\', '/').lstrip('/'); m = re.match(r'dlc/[^/]+/(features/[^/]+/)?', p); return p[m.end():] if m else p

dd = {}
for r in csv.DictReader(open(cfg['DD1_inventory'], encoding='utf-8-sig')):
    p = r['relpath'].replace('\\', '/')
    if p.startswith(('mods/', '_windows')) or any(p.startswith(x) for x in cfg.get('DD1_exclude', [])): continue
    dd.setdefault(strip(p).lower(), set()).add(r['sha256'])

def files(spec):
    rows = list(csv.DictReader(open(spec['inventory'], encoding='utf-8-sig')))
    out = {}
    if 'source' in rows[0]:
        for r in rows:
            if r['source'] == spec['source']: out[r['path'].replace('\\', '/').lower()] = r.get('sha256', '')
        return out
    for r in rows:
        p = r['relpath'].replace('\\', '/')
        if any(p.startswith(s) for s in spec.get('skip', [])): continue
        pre = spec.get('strip_prefix', '')
        if pre:
            if not p.startswith(pre): continue
            p = p[len(pre):]
        out[p.lower()] = r['sha256']
    return out

LIST_KEYS = {'buffs': 'buff', 'quirks': 'quirk', 'traits': 'trait', 'entries': 'trinket', 'skills': 'camping_skill', 'monsters': 'brain', 'actor_dots': 'actor_dot'}
def h(o): return o  # keep the definition; compared with same_def()
def omitted(v): return isinstance(v, dict) and set(v) == {'omitted_body_sha256'}
def same_def(a, b):
    # decl exports replace some values by {'omitted_body_sha256': ...}; skip those keys on both sides
    if omitted(a) or omitted(b): return True
    if isinstance(a, dict) and isinstance(b, dict):
        return all(same_def(a.get(k), b.get(k)) for k in set(a) | set(b))
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(same_def(x, y) for x, y in zip(a, b))
    return a == b

def load(name):
    spec = cfg['mods'][name]; ls = spec['loader']
    if ls['type'] == 'raw':
        recs, js = [], []
        for root in ls['roots']:
            a, b = oc.load_raw(root, ls.get('skip', [])); recs += a; js += b
            # camping skills / trinkets / quest json too
            for dp, _, fn in os.walk(root):
                for f in fn:
                    if f.endswith(('camping_skills.json', 'trinkets.json')):
                        full = os.path.join(dp, f)
                        try: js.append({'path': os.path.relpath(full, root).replace('\\', '/'), 'npath': oc.norm_path(os.path.relpath(full, root).replace('\\', '/')), 'object': json.load(open(full, encoding='utf-8-sig'))})
                        except Exception: pass
    else:
        recs, js = oc.load_decl(ls['dsl'], ls['json'])
    ids = collections.defaultdict(dict)   # kind -> id -> (file, hash)
    lists = collections.defaultdict(dict)  # npath -> id -> hash
    for r in recs:
        if r['kind'] == 'effect':
            n = oc.first(r['props'], 'name')
            if n: ids['effect'][n] = (r['npath'], h(r['props']))
    for j in js:
        o = j['object']
        if not isinstance(o, dict): continue
        for key, kind in LIST_KEYS.items():
            for x in o.get(key) or []:
                if isinstance(x, dict) and x.get('id'):
                    ids[kind][x['id']] = (j['npath'], h(x)); lists[j['npath'].lower()][x['id']] = h(x)
    return ids, lists

WHOLE = re.compile(r'(trait_library\.json|quirk_library\.json|camping_skills\.json|rules\.json|base\.buffs\.json|base\.effects\.darkest|monster_brains\.json|entries\.trinkets\.json|rarities\.trinkets\.json|\.buffs\.json|quirk_act_outs\.json|town_events.*\.json|plot_quests\.json|heirloom_exchange\.json|building\.json)$')
def fkind(p):
    if WHOLE.search(p): return '목록 파일'
    if p.endswith(('.info.darkest', '.art.darkest', '.override.darkest')): return '정의 파일(영웅·몬스터)'
    if p.endswith('.mash.darkest'): return '편성 파일'
    if p.endswith(('.darkest', '.json')): return '기타 데이터'
    if p.endswith(('.loc2', '.string_table.xml')): return '현지화'
    return '리소스'
FIX = {'목록 파일': '병합 패치: 두 목록을 id 기준으로 합친 파일을 만들어 맨 위에 둔다',
       '정의 파일(영웅·몬스터)': '하나를 고른다(모드 목록 순서) 또는 필드 단위 병합 패치',
       '편성 파일': '하나를 고르거나 두 편성을 합친 파일을 만든다',
       '기타 데이터': '모드 목록 순서로 하나를 고르고 필요하면 병합',
       '현지화': '모드 목록 순서로 고른다(문자열 id 겹침만 문제)',
       '리소스': '모드 목록 순서로 하나를 고른다(외형만 달라짐)'}
SEV = {'목록 파일': 3, '정의 파일(영웅·몬스터)': 2, '편성 파일': 2, '기타 데이터': 2, '현지화': 1, '리소스': 1}

F = {m: files(cfg['mods'][m]) for m in MODS}
L = {m: load(m) for m in MODS}
title = lambda m: cfg['mods'][m]['title']
pairs = {}
for a, b in itertools.combinations(MODS, 2):
    issues = []; stats = collections.Counter()
    fa, fb = F[a], F[b]
    for p in sorted(set(fa) & set(fb)):
        if META.match(p): continue
        k = fkind(p); sa, sb = fa[p], fb[p]; base = dd.get(strip(p), set())
        if sa and sa == sb: stats['같은 경로·같은 내용(무해)'] += 1; continue
        rev = (sa in base) or (sb in base)
        tag = '원본 사본이 상대 변경을 되돌림' if rev else '서로 다른 내용'
        stats[f'같은 경로 {k} {tag}'] += 1
        if k in ('리소스', '현지화') and not rev: continue
        issues.append({'종류': '같은 경로', '파일 종류': k, '경로': p, '상태': tag, '심각도': SEV[k] + (0 if not rev else 0), '해결': FIX[k]})
    ia, la = L[a]; ib, lb = L[b]
    for kind in sorted(set(ia) | set(ib)):
        for i in sorted(set(ia.get(kind, {})) & set(ib.get(kind, {}))):
            (pa, ha), (pb, hb) = ia[kind][i], ib[kind][i]
            if same_def(ha, hb): stats[f'같은 id {kind} 같은 정의(무해)'] += 1; continue
            stats[f'같은 id {kind} 다른 정의'] += 1
            issues.append({'종류': '같은 id', '파일 종류': kind, '경로': f'{i} ({pa} | {pb})', '상태': '다른 정의, 나중에 읽힌 쪽이 이김',
                           '심각도': 2, '해결': 'id 이름을 바꾸고 참조를 고치는 호환 패치, 또는 모드 목록 순서로 한쪽 정의를 택함'})
    merge = []
    for p in sorted(set(la) & set(lb)):
        A, B = la[p], lb[p]; both = set(A) & set(B)
        diff = [i for i in both if not same_def(A[i], B[i])]
        merge.append({'경로': p, f'{a}만': len(set(A) - set(B)), f'{b}만': len(set(B) - set(A)), '공통 id': len(both), '공통 중 정의 다름': len(diff),
                      '자동 병합': '가능(겹치는 id가 같거나 없음)' if not diff else f'수동 선택 필요({len(diff)}개)'})
    fa_f = {(m.group(1), m.group(2)) for p in fa for m in [re.match(r'(monsters|heroes)/([^/]+)/', strip(p))] if m}
    fb_f = {(m.group(1), m.group(2)) for p in fb for m in [re.match(r'(monsters|heroes)/([^/]+)/', strip(p))] if m}
    clash = sorted(f'{k}/{n}' for k, n in fa_f & fb_f)
    s3 = sum(1 for x in issues if x['심각도'] == 3); s2 = sum(1 for x in issues if x['심각도'] == 2)
    verdict = ('함께 쓰기 어려움(병합 패치 필수)' if s3 and any(m['자동 병합'].startswith('수동') for m in merge) else
               '병합 패치로 함께 쓰기 가능' if s3 else
               '모드 목록 순서 지정 필요' if s2 else '함께 써도 됨(외형·현지화만 겹침)' if stats else '겹침 없음')
    pairs[f'{a}|{b}'] = {'A': title(a), 'B': title(b), '판정': verdict, '심각도 3(목록 파일)': s3, '심각도 2': s2, '통계': dict(stats),
                         '목록 파일 병합 가능성': merge, '겹치는 영웅·몬스터 폴더': clash[:60], '겹치는 폴더 수': len(clash),
                         '문제 목록': sorted(issues, key=lambda x: -x['심각도'])[:400], '문제 수': len(issues)}
    print(a, b, verdict, s3, s2, len(clash), file=sys.stderr)
json.dump({'규칙': '나중에 읽힌 정의가 이김: 모드 목록 위 모드 > 아래 모드 > DLC > 원본. 같은 모드 안은 파일 이름 순서상 뒤 파일(GR-LAB F/G 실측).',
           '대상': {m: title(m) for m in MODS}, '쌍': pairs}, open(OUT, 'w'), ensure_ascii=False, indent=1)
