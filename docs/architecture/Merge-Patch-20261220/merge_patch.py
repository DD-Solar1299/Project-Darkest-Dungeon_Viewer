"""Merge patch builder (prototype): 3-way merge of same-path data files from several mods against the DD1 original.
Output = an installable patch mod folder (files at the same relative paths) + a merge report.
Priority: mods are given highest first, like the in-game mod list (the patch itself must sit ABOVE them all).
usage: python3 -I merge_patch.py <dd1_root> <out_dir> <patch_title> <name=root> [<name=root> ...] [--files a,b,...]
JSON: dict keys merged recursively; lists of dicts merged by an identity key (id/key/name/... or the whole item);
      same-length scalar lists merged by position; other lists = union in order.
.darkest: lines merged by record key (kind + .id/.name/...); comments and blank lines follow the base file.
A conflict (two mods change the same value differently) takes the highest-priority mod and is written to the report."""
import json, os, re, sys, collections

args = [a for a in sys.argv[1:] if not a.startswith('--')]
opts = dict(a[2:].split('=', 1) for a in sys.argv[1:] if a.startswith('--') and '=' in a)
DD1, OUT, TITLE = args[0], args[1], args[2]
MODS = [tuple(a.split('=', 1)) for a in args[3:]]
MISSING = object()
CONFLICTS, NOTES, RESTORED, FIELD_MERGED, LIST_MERGED = [], [], [], [], []
LIST_FIELDS = {'.effect', '.effects', '.tags', '.types', '.incompatible_quirks', '.curio_tags'}
KEEP_BASE = opts.get('keep-base', '1') != '0'   # default: an entry that exists in the original but is missing in a mod is kept
# File modes. engine_key = the engine itself merges this file across DLC/mods by entry key, so no patch file is needed;
# only same-key/different-data collisions are reported. Evidence level is written to the report.
FILE_MODES = [
    (re.compile(r'(^|/)scripts/[^/]*raid_settings\.json$'), 'engine_key',
     '공식 DLC 4종이 같은 경로에 자기 key 항목만 담음 + exe 경로 패턴(.*scripts/.*raid_settings.json). 런타임 미확인'),
]
FILE_MODES.append((re.compile(r'(^|/)dungeons/.*\.mash\.darkest$'), 'mash_add_new',
    '전투 조합표는 모드마다 확률을 통째로 다시 짬 → 위 모드 표를 그대로 쓰고, 다른 모드 줄 중 위 모드 표에 없는 몬스터가 나오는 줄만 덧붙임(그 모드 새 몬스터가 등장하도록)'))
def mash_types(line):
    m = re.search(r'\.types\s+(.*?)(\s\.[a-z_]+\s|$)', line.split('//')[0])
    return set(m.group(1).split()) if m else set()
def merge_mash(vers, rel):
    top_n, top = next((n, t) for n, t in vers if t is not None)
    lines = top.splitlines(); known = set().union(*[mash_types(l) for l in lines])
    added = []
    for n, t in vers:
        if t is None or n == top_n: continue
        for l in t.splitlines():
            ts = mash_types(l)
            if ts and not ts <= known and l.strip() not in {x.strip() for x in lines + added}:
                added.append(l)
        if added: NOTES.append(f'{rel}: {top_n} 표 사용 + {n} 새 몬스터 줄 {len(added)}개 추가')
    CONFLICTS.append({'위치': rel, '선택': top_n, '후보': {n: (f'{len(t.splitlines())}줄' if t else None) for n, t in vers}, '처리': '조합표 통째 선택 + 새 몬스터 줄 추가'})
    out = lines + ([f'// --- merged additions ({TITLE})'] + added if added else [])
    return '\n'.join(out) + '\n'
def file_mode(rel):
    for rx, mode, why in FILE_MODES:
        if rx.search(rel): return mode, why
    return 'replace_3way', '같은 경로 파일은 통째로 대체됨(MOD-SPEC 규칙). 원본 기준 3자 병합'

def load_json(p):
    try: return json.load(open(p, encoding='utf-8-sig'))
    except Exception as e:
        txt = open(p, encoding='utf-8-sig', errors='replace').read()
        txt = re.sub(r',\s*([}\]])', r'\1', txt)  # trailing commas are common in DD1 json
        return json.loads(txt)

ID_KEYS = ('id', 'key', 'name', 'quest_type', 'dungeon', 'type')
def ident_key(lists):
    items = [x for L in lists if isinstance(L, list) for x in L]
    if not items or not all(isinstance(x, dict) for x in items): return None
    for k in ID_KEYS:
        vals = [json.dumps(x.get(k), sort_keys=True) for x in items if k in x]
        if len(vals) == len(items):
            per = [[json.dumps(x.get(k), sort_keys=True) for x in L] for L in lists if isinstance(L, list) and L]
            # a real identity key: (almost) unique in every list; the rare duplicate gets an occurrence number (see keyed)
            if all(len(set(v)) >= 0.9 * len(v) for v in per): return k
    return '__whole__'

def ikey(x, k): return json.dumps(x, sort_keys=True, ensure_ascii=False) if k == '__whole__' else json.dumps(x.get(k), sort_keys=True)
def keyed(L, k):
    out, cnt = {}, collections.Counter()
    for x in L:
        i = ikey(x, k); cnt[i] += 1
        out[i if cnt[i] == 1 else f'{i}#{cnt[i]}'] = x
    return out

def merge(base, vers, path):
    """vers: list of (name, value) highest priority first; value may be MISSING."""
    if KEEP_BASE and base is not MISSING and any(v is MISSING for _, v in vers):
        RESTORED.append({'위치': path, '빠진 모드': [n for n, v in vers if v is MISSING]})
        vers = [(n, base if v is MISSING else v) for n, v in vers]
    changed = [(n, v) for n, v in vers if v != base]
    if not changed: return base
    if len({json.dumps(v, sort_keys=True, default=str) for _, v in changed}) == 1: return changed[0][1]
    vals = [v for _, v in changed if v is not MISSING]
    if all(isinstance(v, dict) for v in vals) and (base is MISSING or isinstance(base, dict)) and len(vals) == len(changed):
        b = base if isinstance(base, dict) else {}
        keys = list(b) + [k for _, v in changed for k in v if k not in b]
        out = {}
        for k in dict.fromkeys(keys):
            r = merge(b.get(k, MISSING), [(n, v.get(k, MISSING) if isinstance(v, dict) else MISSING) for n, v in vers], f'{path}.{k}')
            if r is not MISSING: out[k] = r
        return out
    if all(isinstance(v, list) for v in vals) and (base is MISSING or isinstance(base, list)) and len(vals) == len(changed):
        b = base if isinstance(base, list) else []
        allv = [b] + [v for _, v in vers if isinstance(v, list)]
        k = ident_key(allv)
        if k:
            bm = keyed(b, k)
            vm = [(n, keyed(v, k) if isinstance(v, list) else None) for n, v in vers]
            order = list(bm) + [i for _, m in vm if m for i in m if i not in bm]
            out = []
            for i in dict.fromkeys(order):
                r = merge(bm.get(i, MISSING), [(n, (m.get(i, MISSING) if m is not None else bm.get(i, MISSING))) for n, m in vm], f'{path}[{k}={i}]')
                if r is not MISSING: out.append(r)
            return out
        lens = {len(v) for v in allv}
        if len(lens) == 1:
            return [merge(b[j], [(n, v[j] if isinstance(v, list) else b[j]) for n, v in vers], f'{path}[{j}]') for j in range(len(b))]
        out = list(b)
        for v in vals:
            for x in v:
                if x not in out: out.append(x)
        NOTES.append(f'{path}: 길이가 다른 목록이라 합집합으로 합침')
        return out
    win = changed[0]; ent = {'위치': path, '선택': win[0], '후보': {n: (None if v is MISSING else v) for n, v in changed}}
    nums = [v for _, v in changed if isinstance(v, (int, float)) and not isinstance(v, bool)]
    if len(nums) == len(changed) and isinstance(base, (int, float)) and not isinstance(base, bool):
        alt = {'우선순위': win[1], '최댓값': max(nums), '최솟값': min(nums), '원본+증감 합산': base + sum(v - base for v in nums)}
        ent['대안'] = alt
        strat = {'max': '최댓값', 'min': '최솟값', 'sum_delta': '원본+증감 합산'}.get(opts.get('numeric', ''))
        if strat:
            ent['선택'] = strat; CONFLICTS.append(ent); return alt[strat]
    CONFLICTS.append(ent)
    return win[1]

REC = re.compile(r'^\s*([A-Za-z_][\w]*)\s*:(.*)$')
def dkey(line):
    m = REC.match(line.split('//')[0])
    if not m: return None
    kind, rest = m.group(1), m.group(2)
    for k in ('id', 'name', 'type', 'key'):
        mm = re.search(r'\.' + k + r'\s+("[^"]*"|\S+)', rest)
        if mm: return f'{kind}:{k}={mm.group(1)}'
    return kind   # no id: the n-th line of this kind (values must not be part of the key)

def drecs(text):
    recs = collections.OrderedDict(); cnt = collections.Counter()
    for line in text.splitlines():
        k = dkey(line)
        if k is None: continue
        cnt[k] += 1; recs[(k, cnt[k])] = line
    return recs

def norm(l): return ' '.join(l.split()) if isinstance(l, str) else l

TOK = re.compile(r'"[^"]*"|\S+')
def parse_fields(line):
    m = REC.match(line.split('//')[0])
    if not m: return None
    kind, out, cur = m.group(1), collections.OrderedDict(), None
    for t in TOK.findall(m.group(2)):
        if re.fullmatch(r'\.[A-Za-z_]\w*', t):
            if t in out: return None          # repeated field: give up, whole-line rule applies
            cur = t; out[cur] = []
        elif cur is None: return None
        else: out[cur].append(t)
    return kind, collections.OrderedDict((f, ' '.join(v)) for f, v in out.items())
def field_merge(b, cand, where):
    # same record changed by two mods: merge field by field (.field value), 3-way against the original line
    global KEEP_BASE
    if b is MISSING or any(v is MISSING for _, v in cand): return None
    pb = parse_fields(b); pv = [(n, parse_fields(v)) for n, v in cand]
    if pb is None or any(p is None or p[0] != pb[0] for _, p in pv): return None
    # list fields such as .effect "a" "b": 3-way merge of the token list (removals and additions of every mod)
    bt = pb[1]
    for f in list(bt) + [f for _, p in pv for f in p[1] if f not in bt]:
        vals = [p[1].get(f) for _, p in pv]
        if f in LIST_FIELDS and len({v for v in vals}) > 1 and all(v is not None for v in vals):
            btok = TOK.findall(bt.get(f, '')); toks = [TOK.findall(v) for v in vals]
            out = list(toks[0])
            for t in toks[1:]:
                out = [x for x in out if not (x in btok and x not in t)] + [x for x in t if x not in btok and x not in out]
            merged = ' '.join(out)
            LIST_MERGED.append({'위치': f'{where}.{f}', '결과': merged, '후보': {n: v for (n, _), v in zip(pv, vals)}})
            for _, p in pv: p[1][f] = merged
    kb, KEEP_BASE = KEEP_BASE, False          # a field a mod removed stays removed
    try: res = merge(pb[1], [(n, p[1]) for n, p in pv], where)
    finally: KEEP_BASE = kb
    FIELD_MERGED.append(where)
    return f'{pb[0]}: ' + ' '.join(f'{f} {v}'.rstrip() for f, v in res.items())
def merge_darkest(btxt, vers, rel):
    B = drecs(btxt); V = [(n, drecs(t) if t is not None else None) for n, t in vers]
    out_lines = []; done = set()
    def pick(k):
        b = B.get(k, MISSING)
        cand = [(n, (m.get(k, MISSING) if m is not None else b)) for n, m in V]
        if KEEP_BASE and b is not MISSING and any(v is MISSING for _, v in cand):
            RESTORED.append({'위치': f'{rel}:{k[0]}#{k[1]}', '빠진 모드': [n for n, v in cand if v is MISSING]})
            cand = [(n, b if v is MISSING else v) for n, v in cand]
        changed = [(n, v) for n, v in cand if norm(v) != norm(b)]
        if not changed: return b
        if len({norm(v) if v is not MISSING else '<삭제>' for _, v in changed}) == 1: return changed[0][1]
        fm = field_merge(b, cand, f'{rel}:{k[0]}#{k[1]}')
        if fm is not None: return fm
        CONFLICTS.append({'위치': f'{rel}:{k[0]}#{k[1]}', '선택': changed[0][0], '후보': {n: (None if v is MISSING else v.strip()) for n, v in changed}})
        return changed[0][1]
    cnt = collections.Counter()
    for line in btxt.splitlines():
        k = dkey(line)
        if k is None: out_lines.append(line); continue
        cnt[k] += 1; key = (k, cnt[k]); done.add(key)
        r = pick(key)
        if r is not MISSING: out_lines.append(r)
    added = [key for _, m in V if m for key in m if key not in B and key not in done]
    if added: out_lines.append(''); out_lines.append(f'// --- merged additions ({TITLE})')
    for key in dict.fromkeys(added):
        r = pick(key)
        if r is not MISSING: out_lines.append(r)
    return '\n'.join(out_lines) + '\n'

IDX = {}
def index_of(root):
    # Windows (where the game runs) ignores letter case in paths: index by lower-case path
    if root not in IDX:
        m = {}
        for dp, _, fn in os.walk(root):
            for f in fn:
                rel = os.path.relpath(os.path.join(dp, f), root).replace('\\', '/')
                m.setdefault(rel.lower(), os.path.join(dp, f))
        IDX[root] = m
    return IDX[root]
def find(root, rel):
    return index_of(root).get(rel.lower())
def files_of(root):
    return {k for k in index_of(root) if k.endswith(('.json', '.darkest'))}

if 'files' in opts: targets = opts['files'].split(',')
else:
    c = collections.Counter(p for _, r in MODS for p in files_of(r))
    targets = sorted(p for p, n in c.items() if n >= 2)
report = {'패치': TITLE, '우선순위(위가 이김)': [n for n, _ in MODS], '파일': []}
os.makedirs(OUT, exist_ok=True)
for rel in targets:
    have = [(n, find(r, rel)) for n, r in MODS if find(r, rel)]
    if len(have) < 2: continue
    raw = {n: open(p, 'rb').read() for n, p in have}
    if len(set(raw.values())) == 1: continue
    bp = find(DD1, rel) or os.path.join(DD1, rel)
    if find(DD1, rel): rel = os.path.relpath(bp, DD1).replace('\\', '/')   # keep the original's letter case
    c0 = len(CONFLICTS); r0 = len(RESTORED)
    mode, why = file_mode(rel)
    if mode == 'engine_key':
        seen = {}
        for n, p in have:
            d = load_json(p)
            for tbl, rows in d.items():
                if not isinstance(rows, list): continue
                for row in rows:
                    if isinstance(row, dict) and 'key' in row: seen.setdefault((tbl, row['key']), []).append((n, row))
        col = 0
        for (tbl, k), rows in seen.items():
            if len({json.dumps(r, sort_keys=True) for _, r in rows}) > 1:
                col += 1
                CONFLICTS.append({'위치': f'{rel}:{tbl}[key={k}]', '선택': '(엔진 순서: 목록 위 모드 추정)', '후보': {n: r for n, r in rows}})
        report['파일'].append({'경로': rel, '방식': mode, '근거': why, '참여 모드': [n for n, _ in have], '패치 파일': '만들지 않음(엔진이 합침)', '충돌 수': col})
        continue
    if rel.endswith('.json'):
        base = load_json(bp) if os.path.exists(bp) else MISSING
        vers = [(n, load_json(find(r, rel)) if find(r, rel) else base) for n, r in MODS]
        res = merge(base, vers, rel)
        txt = json.dumps(res, ensure_ascii=False, indent=4)
    else:
        btxt = open(bp, encoding='utf-8-sig', errors='replace').read() if os.path.exists(bp) else ''
        vers = [(n, open(find(r, rel), encoding='utf-8-sig', errors='replace').read() if find(r, rel) else None) for n, r in MODS]
        txt = merge_mash(vers, rel) if mode == 'mash_add_new' else merge_darkest(btxt, vers, rel)
    op = os.path.join(OUT, rel); os.makedirs(os.path.dirname(op), exist_ok=True)
    open(op, 'w', encoding='utf-8').write(txt)
    report['파일'].append({'경로': rel, '참여 모드': [n for n, _ in have], '방식': mode, '근거': why, '원본 있음': os.path.exists(bp), '충돌 수': len(CONFLICTS) - c0, '원본 복원 수': len(RESTORED) - r0})
open(os.path.join(OUT, 'project.xml'), 'w', encoding='utf-8').write(
    f'<?xml version="1.0" encoding="utf-8"?>\n<project>\n    <Title>{TITLE}</Title>\n    <Language>english</Language>\n    <ItemDescription>Merge patch generated by the DD1 program prototype. Place it ABOVE: {", ".join(n for n, _ in MODS)}.</ItemDescription>\n    <Visibility>private</Visibility>\n    <UploadMode>dont_submit</UploadMode>\n    <VersionMajor>0</VersionMajor>\n    <VersionMinor>1</VersionMinor>\n    <TargetBuild>0</TargetBuild>\n    <Tags/>\n</project>\n')
report['충돌'] = CONFLICTS; report['원본 복원(모드에서 빠진 원본 항목, 구버전 기반 의심)'] = RESTORED; report['필드 단위로 합친 줄'] = len(FIELD_MERGED); report['목록 필드 자동 합침(확인 권장)'] = LIST_MERGED; report['메모'] = NOTES
json.dump(report, open(os.path.join(os.path.dirname(OUT.rstrip('/')), os.path.basename(OUT.rstrip('/')) + '_report.json'), 'w'), ensure_ascii=False, indent=1)
print(len(report['파일']), 'files,', len(CONFLICTS), 'conflicts,', len(RESTORED), 'restored')
for f in report['파일']: print(' ', f)
