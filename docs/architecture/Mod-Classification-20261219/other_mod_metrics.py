"""Resource and hero metrics for small mods (content standard sections 1/4/7). usage: python3 -I other_mod_metrics.py <classify_config.json> <content_stats.json> <ovc_profiles.json> <ovc_deltas.json> <out.json>"""
import csv, json, os, re, sys, glob, collections
cfg = json.load(open(sys.argv[1])); CS = json.load(open(sys.argv[2])); PR = json.load(open(sys.argv[3])); DL = json.load(open(sys.argv[4]))
def strip(p):
    p = p.replace('\\', '/'); m = re.match(r'dlc/[^/]+/(features/[^/]+/)?', p); return p[m.end():] if m else p
dd = {}
for r in csv.DictReader(open(cfg['DD1_inventory'], encoding='utf-8-sig')):
    p = r['relpath'].replace('\\', '/')
    if p.startswith(('mods/', '_windows')) or any(p.startswith(x) for x in cfg.get('DD1_exclude', [])): continue
    dd.setdefault(strip(p).lower(), set()).add(r['sha256'])
out = {}
for name, spec in cfg['mods'].items():
    if not name.startswith(('OM_', 'OM2_')): continue
    rows = []
    for r in csv.DictReader(open(spec['inventory'], encoding='utf-8-sig')):
        p = r['relpath'].replace('\\', '/')
        if any(p.startswith(s) for s in spec.get('skip', [])): continue
        pre = spec.get('strip_prefix', '')
        if pre:
            if not p.startswith(pre): continue
            p = p[len(pre):]
        if spec.get('strip_features'): p = re.sub(r'^features/[^/]+/', '', p)
        rows.append((p, r['sha256']))
    R = collections.Counter()
    for p, h in rows:
        e = os.path.splitext(p)[1].lower(); lp = p.lower()
        st = '덮어쓰기' if lp in dd else '추가'
        same = lp in dd and h in dd[lp]
        kind = {'.png': '이미지', '.skel': 'Spine', '.ogv': '영상', '.bank': '오디오 뱅크', '.loc2': '현지화', '.darkest': 'darkest 데이터', '.json': 'json 데이터', '.dll': 'DLL'}.get(e)
        if kind is None: continue
        if e == '.json' and '/audio/' in '/' + lp: kind = '오디오 연결(json)'
        R[f'{kind} {st}'] += 1
        if same: R[f'{kind} 원본과 같은 사본'] += 1
    cs = CS.get(name, {}); pr = PR.get(name, {}); dl = DL.get(name, {})
    heroes = {n: {'combat_skills': sorted(h['skills']), 'modes': sorted(h['modes'])} for n, h in (cs.get('heroes') or {}).items()}
    out[name] = {'resources': dict(sorted(R.items())), 'heroes': heroes,
                 'effects': pr.get('effect_count', 0), 'buffs': pr.get('buff_count', 0), 'quirks': cs.get('quirks', {}).get('ids', []),
                 'trinkets': cs.get('trinkets', {}).get('count', 0), 'trinket_rarities': cs.get('trinkets', {}).get('rarities', []),
                 'trinket_sets': cs.get('trinket_sets', []), 'town_events': cs.get('town', {}).get('event_ids', []),
                 'building_diff': cs.get('building_diff', {}), 'new_fields': {k: v for k, v in dl.items() if k.startswith('new_') and v},
                 'actor_dot_ids': dl.get('actor_dot_ids', [])}
json.dump(out, open(sys.argv[5], 'w'), ensure_ascii=False, indent=1)
for k, v in out.items(): print(k, v['resources'], {h: len(x['combat_skills']) for h, x in v['heroes'].items()}, v['effects'], v['buffs'])
