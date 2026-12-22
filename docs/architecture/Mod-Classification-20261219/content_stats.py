"""Content measurements for the DD1 content-analysis standard (sections 1-6), per overhaul vs DD1. Static only.
usage: python3 -I content_stats.py <ovc_config.json> <out.json>"""
import json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
import overhaul_compare as oc
cfg = json.load(open(sys.argv[1]))

def load_all_json_raw(root, skip):
    out = []
    for dp, dn, fn in os.walk(root):
        rel = os.path.relpath(dp, root).replace('\\', '/')
        if any(rel == s or rel.startswith(s + '/') for s in skip): continue
        for f in fn:
            if f.endswith('.json'):
                full = os.path.join(dp, f); rp = os.path.relpath(full, root).replace('\\', '/')
                try: out.append({'path': rp, 'npath': oc.norm_path(rp), 'object': json.load(open(full, encoding='utf-8-sig'))})
                except Exception: pass
    return out

def load(spec):
    if spec['type'] == 'raw':
        recs, js = [], []
        for root in spec['roots']:
            a, _ = oc.load_raw(root, spec.get('skip', [])); recs += a
            js += load_all_json_raw(root, spec.get('skip', []))
        return recs, js
    recs, _ = oc.load_decl(spec['dsl'], spec['json'])
    js = []
    for l in open(spec['json'], encoding='utf-8'):
        o = json.loads(l)
        if o.get('container') == 'root': js.append({'path': o['path'], 'npath': oc.norm_path(o['path']), 'object': o['object']})
    return recs, js

def stats(recs, js):
    S = {}
    H = collections.defaultdict(lambda: {'skills': set(), 'modes': set(), 'info': False})
    for r in recs:
        m = re.match(r'heroes/([^/]+)/\1\.info\.darkest$', r['npath'])
        if not m: continue
        h = H[m.group(1)]; h['info'] = True
        if r['kind'] == 'combat_skill':
            i = oc.first(r['props'], 'id')
            if i: h['skills'].add(i)
        elif r['kind'] == 'mode':
            i = oc.first(r['props'], 'id')
            if i: h['modes'].add(i)
    S['heroes'] = {k: {'skills': sorted(v['skills']), 'modes': sorted(v['modes'])} for k, v in H.items() if v['info']}
    fam = collections.defaultdict(set); ms = collections.defaultdict(set)
    for r in recs:
        m = re.match(r'monsters/([^/]+)/([^/]+)/', r['npath'])
        if m:
            fam[m.group(1)].add(m.group(2))
            if r['kind'] in ('skill', 'combat_move_skill', 'riposte_skill') and r['npath'].endswith('.info.darkest'):
                i = oc.first(r['props'], 'id')
                if i: ms[m.group(1)].add(i)
    S['monster_families'] = {k: sorted(v) for k, v in fam.items()}
    S['monster_skills_by_family'] = {k: len(v) for k, v in ms.items()}
    # mash encounters
    enc = collections.defaultdict(collections.Counter); mash_files = collections.defaultdict(set)
    for r in recs:
        m = re.match(r'dungeons/([^/]+)/([^/]+\.mash\.darkest)$', r['npath'])
        if m and r['kind'] in ('hall', 'room', 'boss', 'hunger', 'named', 'stall'):
            mash_files[m.group(1)].add(m.group(2))
            for t in r['props'].get('types', []):
                f = re.sub(r'_[A-Za-z]$', '', t)
                enc[m.group(1)][f] += int(oc.first(r['props'], 'chance', '1') or 1) if str(oc.first(r['props'], 'chance', '1')).isdigit() else 1
    S['regions'] = {k: {'mash_files': len(mash_files[k]), 'top_monsters': enc[k].most_common(10)} for k in enc}
    S['dungeon_dirs'] = sorted({r['npath'].split('/')[1] for r in recs if r['npath'].startswith('dungeons/') and r['npath'].count('/') >= 2} |
                               {j['npath'].split('/')[1] for j in js if j['npath'].startswith('dungeons/') and j['npath'].count('/') >= 2})
    trink = []; quirks = []; events = []; qtypes = {}; buildings = []; plots = []
    for j in js:
        o = j['object']; p = j['npath']
        if not isinstance(o, dict): continue
        if p.endswith('trinkets.json') and isinstance(o.get('entries'), list):
            trink += [dict(e, _path=p) for e in o['entries'] if isinstance(e, dict)]
        if isinstance(o.get('quirks'), list): quirks += [q for q in o['quirks'] if isinstance(q, dict)]
        if p.endswith('town_events.events.json') and isinstance(o.get('events'), list): events += [dict(e, _path=p) for e in o['events'] if isinstance(e, dict)]
        if p.endswith('quest.types.json') and isinstance(o.get('types'), list):
            for t in o['types']:
                if isinstance(t, dict) and t.get('id'): qtypes[t['id']] = t.get('dungeon_types') or t.get('dungeons') or []
        if p.endswith('quest.plot_quests.json'):
            pq = o.get('plot_quests') or o.get('quests') or []
            plots += [x.get('id') for x in pq if isinstance(x, dict)]
        if p.endswith('.building.json'): buildings.append(p.split('/')[-1])
    sets = [x for j in js if 'trinkets' in j['npath'] and isinstance(j['object'], dict) for x in (j['object'].get('sets') or []) if isinstance(x, dict)]
    S['trinket_sets'] = sorted({x.get('id') for x in sets if x.get('id')})
    S['inventory_items'] = sorted({(oc.first(r['props'], 'type', ''), oc.first(r['props'], 'id', '')) for r in recs if r['kind'] == 'inventory_item'})
    variants = {v for f in fam.values() for v in f}
    mash_refs = collections.Counter()
    for r in recs:
        if r['npath'].startswith('dungeons/') and r['npath'].endswith('.mash.darkest'):
            for t in r['props'].get('types', []): mash_refs[t] += 1
    S['_mash_refs'] = dict(mash_refs); S['_variants'] = sorted(variants)
    bld = {}
    for j in js:
        if j['npath'].endswith('.building.json'): bld[j['npath'].split('/')[-1]] = j['object']
    S['_buildings'] = bld
    S['trinkets'] = {'count': len({t.get('id') for t in trink}), 'rarities': collections.Counter(t.get('rarity') for t in trink).most_common(),
                     'files': sorted({t['_path'] for t in trink}), 'class_locked': sum(1 for t in trink if t.get('hero_class_requirements'))}
    S['quirks'] = {'positive': sum(1 for q in quirks if q.get('is_positive') and not q.get('is_disease')),
                   'negative': sum(1 for q in quirks if not q.get('is_positive') and not q.get('is_disease')),
                   'disease': sum(1 for q in quirks if q.get('is_disease')), 'ids': sorted({q.get('id') for q in quirks if q.get('id')})}
    S['town'] = {'events': len(events), 'event_files': sorted({e['_path'] for e in events}), 'event_ids': sorted({e.get('id') for e in events if e.get('id')}),
                 'buildings': sorted(set(buildings)), 'quest_types': sorted(qtypes), 'plot_quests': len(plots)}
    return S

def flat(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from flat(v, p + '/' + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from flat(v, p + '/' + str(i))
    else: yield p, o

res = {}
for name, spec in cfg.items():
    recs, js = load(spec)
    res[name] = stats(recs, js)
    if name == 'DD1': continue
    b, s = res['DD1'], res[name]
    known = set(b['_variants']) | set(s['_variants'])
    s['orphan_mash_refs'] = sorted(t for t in s['_mash_refs'] if t not in known)
    bd = {}
    for fn, o in s['_buildings'].items():
        if fn in b['_buildings']:
            A = dict(flat(b['_buildings'][fn])); B = dict(flat(o))
            bd[fn] = {'changed': sum(1 for k in A if k in B and A[k] != B[k]), 'added': sum(1 for k in B if k not in A), 'removed': sum(1 for k in A if k not in B)}
        else: bd[fn] = 'new'
    s['building_diff'] = bd
    s['new_trinket_sets'] = sorted(set(s['trinket_sets']) - set(b['trinket_sets']))
    s['new_inventory_items'] = sorted(set(map(tuple, s['inventory_items'])) - set(map(tuple, b['inventory_items'])))
for v in res.values():
    for k in ('_mash_refs', '_variants', '_buildings'): v.pop(k, None)
    s = res[name]
    print(name, 'heroes', len(s['heroes']), 'families', len(s['monster_families']), 'regions', list(s['regions'])[:8], 'trinkets', s['trinkets']['count'],
          'quirks', {k: v for k, v in s['quirks'].items() if k != 'ids'}, 'events', s['town']['events'], 'qtypes', len(s['town']['quest_types']), file=sys.stderr)
json.dump(res, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1, default=list)
