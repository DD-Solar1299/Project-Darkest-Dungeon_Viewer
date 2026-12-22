"""Overhaul comparison: virtue/affliction traits, special debuffs, monster skills.
Static only. Inputs: raw folders (DD1, BR, LLE) and BM declaration jsonl (BM02/03/05/06/07).
usage: python3 -I overhaul_compare.py <config.json> <outdir>
"""
import json, os, re, sys, collections, glob

TOK = re.compile(r'"([^"]*)"|(\S+)')

def parse_darkest(text):
    out = []
    for ln, line in enumerate(text.splitlines(), 1):
        line = line.split('//')[0].strip()
        m = re.match(r'^([A-Za-z_][\w]*)\s*:\s*(.*)$', line)
        if not m:
            continue
        kind, rest = m.group(1), m.group(2)
        props = collections.OrderedDict(); cur = None
        for t in TOK.finditer(rest):
            q, w = t.group(1), t.group(2)
            if q is None and w.startswith('.') and len(w) > 1 and not re.match(r'^\.\d', w):
                cur = w[1:]; props.setdefault(cur, [])
            elif cur is not None:
                props[cur].append(q if q is not None else w)
        out.append({'kind': kind, 'props': dict(props), 'line': ln})
    return out

def norm_path(p):
    p = p.replace('\\', '/')
    m = re.match(r'^dlc/[^/]+/(?:features/[^/]+/)?(.*)$', p)
    if m: p = m.group(1)
    m = re.match(r'^mods/[^/]+/(.*)$', p)
    if m: p = m.group(1)
    return p

def load_raw(root, skip=()):
    recs, jsons = [], []
    for dp, dn, fn in os.walk(root):
        rel = os.path.relpath(dp, root).replace('\\', '/')
        if any(rel == s or rel.startswith(s + '/') for s in skip):
            continue
        for f in fn:
            full = os.path.join(dp, f); rp = os.path.relpath(full, root).replace('\\', '/')
            if f.endswith('.darkest'):
                try: txt = open(full, encoding='utf-8-sig', errors='replace').read()
                except OSError: continue
                for r in parse_darkest(txt):
                    r['path'] = rp; r['npath'] = norm_path(rp); recs.append(r)
            elif f.endswith('.json') and any(k in f for k in ('buffs', 'trait_library', 'quirk_library', 'monster_brains', 'actor_dot', 'rules')):
                try: obj = json.load(open(full, encoding='utf-8-sig'))
                except Exception: continue
                jsons.append({'path': rp, 'npath': norm_path(rp), 'object': obj})
    return recs, jsons

def load_decl(dsl, jsn):
    recs, jsons = [], []
    for l in open(dsl, encoding='utf-8'):
        o = json.loads(l)
        k = o['kind'].split(':', 1)[-1]
        recs.append({'kind': k, 'props': o.get('props') or {}, 'path': o['path'], 'npath': norm_path(o['path']), 'line': o.get('location')})
    for l in open(jsn, encoding='utf-8'):
        o = json.loads(l)
        if o.get('container') == 'root':
            jsons.append({'path': o['path'], 'npath': norm_path(o['path']), 'object': o['object']})
    return recs, jsons

def first(p, k, d=None):
    v = p.get(k)
    return v[0] if v else d

def collect(recs, jsons):
    S = {}
    # effects
    eff = {}
    for r in recs:
        if r['kind'] == 'effect':
            n = first(r['props'], 'name')
            if n: eff[n] = r
    S['effects'] = eff
    # monster skills (.info.darkest under monsters/)
    ms = []
    for r in recs:
        if r['kind'] in ('skill', 'combat_move_skill', 'riposte_skill') and r['npath'].startswith('monsters/') and r['npath'].endswith('.info.darkest'):
            ms.append(r)
    S['monster_skills'] = ms
    hs = [r for r in recs if r['kind'] in ('combat_skill', 'riposte_skill', 'combat_move_skill') and r['npath'].startswith('heroes/') and r['npath'].endswith('.info.darkest')]
    S['hero_skills'] = hs
    buffs, traits, quirks, dots, rules = [], [], [], [], {}
    for j in jsons:
        o = j['object']; p = j['npath']
        if isinstance(o, dict):
            if isinstance(o.get('buffs'), list):
                for b in o['buffs']:
                    if isinstance(b, dict): buffs.append(dict(b, _path=p))
            if isinstance(o.get('traits'), list):
                for t in o['traits']:
                    if isinstance(t, dict): traits.append(dict(t, _path=p))
            if isinstance(o.get('quirks'), list):
                for q in o['quirks']:
                    if isinstance(q, dict): quirks.append(dict(q, _path=p))
            if 'actor_dot' in p: dots.append({'path': p, 'object': o})
            if p == 'shared/rules.json': rules = o
    S.update(buffs=buffs, traits=traits, quirks=quirks, actor_dots=dots, rules=rules)
    return S

MECH = [
    ('stress', ('stress',)), ('stress_heal', ('healstress',)), ('stun', ('stun',)), ('dot_bleed', ('bleed', 'dotBleed')),
    ('dot_blight', ('poison', 'dotPoison')), ('dot_stress', ('dotStress',)), ('debuff_buff', ('buff_ids', 'combat_stat_buff', 'debuff')),
    ('push_pull', ('push', 'pull')), ('summon', ('summon_monsters', 'summon_count', 'summon_chances')), ('capture', ('capture', 'capture_remove_from_party')),
    ('mark', ('tag',)), ('guard', ('guard',)), ('heal', ('heal', 'heal_percent')), ('kill', ('kill', 'kill_enemy_types')),
    ('disease', ('disease',)), ('riposte', ('riposte',)), ('shuffle', ('shuffle_target', 'shuffle_party')), ('cure', ('cure', 'cure_bleed', 'cure_poison')),
    ('instant_death', ('instant_death',)), ('daze_special', ('swap_source_and_target', 'rank_target')), ('torch', ('torch_decrease', 'torch_increase')),
    ('quirk_apply', ('quirk', 'remove_quirk')), ('control', ('control',)), ('steal', ('steal_buff_source_type', 'steal_buff_stat_type')),
]

def mech_of(fields):
    out = set()
    for tag, keys in MECH:
        if any(k in fields for k in keys): out.add(tag)
    return out

def analyze(name, S, base=None):
    R = {'source': name}
    eff = S['effects']
    eff_fields = collections.Counter(f for e in eff.values() for f in e['props'])
    R['effect_count'] = len(eff)
    R['effect_field_counts'] = dict(eff_fields)
    # monster skills
    ms = S['monster_skills']
    skill_ids = collections.Counter(); skill_fields = collections.Counter(); mech = collections.Counter()
    monsters = set(); unresolved = 0; per_skill = []
    for r in ms:
        p = r['props']; sid = first(p, 'id', '?')
        mon = r['npath'].split('/')[1]; monsters.add(mon)
        skill_ids[(mon, sid)] += 1
        for f in p: skill_fields[f] += 1
        fs = set()
        for en in p.get('effect', []):
            e = eff.get(en) or (base['effects'].get(en) if base else None)
            if e is None: unresolved += 1; continue
            fs |= set(e['props'])
        m = mech_of(fs)
        if 'move' in p: m.add('self_move')
        for t in m: mech[t] += 1
        per_skill.append({'monster': mon, 'skill': sid, 'kind': r['kind'], 'effects': p.get('effect', []), 'mechanics': sorted(m), 'path': r['npath']})
    R['monster_dirs'] = len(monsters)
    R['monster_skill_records'] = len(ms)
    R['monster_skill_unique'] = len(skill_ids)
    R['monster_skill_unresolved_effect_refs'] = unresolved
    R['monster_skill_field_counts'] = dict(skill_fields)
    R['monster_skill_mechanics'] = dict(mech)
    R['_per_skill'] = per_skill
    # buffs
    bs = S['buffs']
    R['buff_count'] = len(bs)
    R['buff_stat_types'] = dict(collections.Counter(b.get('stat_type') for b in bs))
    R['buff_rule_types'] = dict(collections.Counter(b.get('rule_type') for b in bs))
    # traits
    tr = []
    for t in S['traits']:
        tr.append({'id': t.get('id'), 'type': t.get('overstress_type'), 'path': t['_path'], 'buff_ids': t.get('buff_ids', []),
                   'start_turn': {a.get('id'): a.get('chance') for a in t.get('combat_start_turn_act_outs', []) if isinstance(a, dict) and a.get('chance')},
                   'reaction': {a.get('id'): a.get('chance') for a in t.get('reaction_act_outs', []) if isinstance(a, dict) and a.get('chance')},
                   'class_limits': sorted({c for a in t.get('combat_start_turn_act_outs', []) if isinstance(a, dict) for c in a.get('valid_hero_class_ids', [])}),
                   'act_out_ids': sorted({a.get('id') for a in t.get('combat_start_turn_act_outs', []) + t.get('reaction_act_outs', []) if isinstance(a, dict)})})
    R['traits'] = tr
    R['quirk_count'] = len(S['quirks'])
    R['disease_count'] = sum(1 for q in S['quirks'] if q.get('is_disease'))
    R['actor_dot_files'] = [d['path'] for d in S['actor_dots']]
    R['actor_dot_entries'] = [{'id': e.get('id'), 'update_duration_type': e.get('update_duration_type'), 'path': d['path']}
                              for d in S['actor_dots'] for e in (d['object'].get('entries') or []) if isinstance(e, dict)]
    rk = ['stress_resist_chance', 'affliction_chance', 'virtue_chance']
    R['rules'] = S['rules']
    return R

def delta(R, B):
    D = {'source': R['source']}
    D['new_effect_fields'] = sorted(set(R['effect_field_counts']) - set(B['effect_field_counts']))
    D['new_monster_skill_fields'] = sorted(set(R['monster_skill_field_counts']) - set(B['monster_skill_field_counts']))
    D['new_buff_stat_types'] = sorted(k for k in set(R['buff_stat_types']) - set(B['buff_stat_types']) if k)
    D['new_buff_rule_types'] = sorted(k for k in set(R['buff_rule_types']) - set(B['buff_rule_types']) if k)
    bt = {t['id']: t for t in B['traits']}
    td = []
    for t in R['traits']:
        b = bt.get(t['id'])
        if not b: td.append({'id': t['id'], 'type': t['type'], 'status': 'new', 'path': t['path'], 'buff_ids': t['buff_ids'], 'act_out_ids': t['act_out_ids']}); continue
        ch = {}
        if t['buff_ids'] != b['buff_ids']: ch['buff_ids'] = {'base': b['buff_ids'], 'mod': t['buff_ids']}
        if t['start_turn'] != b['start_turn']: ch['start_turn_chances'] = {'base': b['start_turn'], 'mod': t['start_turn']}
        if t['reaction'] != b['reaction']: ch['reaction_chances'] = {'base': b['reaction'], 'mod': t['reaction']}
        newids = sorted(set(t['act_out_ids']) - set(b['act_out_ids']))
        if newids: ch['new_act_out_ids'] = newids
        td.append({'id': t['id'], 'type': t['type'], 'status': 'changed' if ch else 'same', 'changes': ch})
    D['trait_delta'] = td
    rd = {}
    br, rr = B.get('rules') or {}, R.get('rules') or {}
    def flat(o, pre=''):
        if isinstance(o, dict):
            for k, v in o.items(): yield from flat(v, f'{pre}/{k}')
        else: yield pre, o
    fb, fr = dict(flat(br)), dict(flat(rr))
    if rr:
        for k in sorted(set(fb) | set(fr)):
            if fb.get(k) != fr.get(k) and not isinstance(fr.get(k), list):
                rd[k] = {'base': fb.get(k), 'mod': fr.get(k)}
    D['rules_changed'] = rd
    bu = {e['update_duration_type'] for e in B['actor_dot_entries']}
    D['new_actor_dot_update_types'] = sorted({e['update_duration_type'] for e in R['actor_dot_entries']} - bu - {None})
    D['actor_dot_ids'] = sorted({e['id'] for e in R['actor_dot_entries']} - {e['id'] for e in B['actor_dot_entries']} - {None})
    base_mech = {(s['monster'], s['skill']) for s in B['_per_skill']}
    D['monster_skills_new'] = sum(1 for s in R['_per_skill'] if (s['monster'], s['skill']) not in base_mech)
    D['monster_dirs_new'] = len({s['monster'] for s in R['_per_skill']} - {s['monster'] for s in B['_per_skill']})
    return D

def main():
    cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    res = {}; deltas = {}
    base = None; baseS = None
    for name, spec in cfg.items():
        if spec['type'] == 'raw':
            recs, js = [], []
            for root in spec['roots']:
                a, b = load_raw(root, spec.get('skip', [])); recs += a; js += b
        else:
            recs, js = load_decl(spec['dsl'], spec['json'])
        S = collect(recs, js)
        if spec.get('layer_on_base') and baseS:
            # overhaul-on-base mods (decl or partial raw): unresolved effect names fall back to base
            pass
        R = analyze(name, S, baseS)
        res[name] = R
        if base is None: base, baseS = R, S
        else: deltas[name] = delta(R, base)
        print(name, 'effects', R['effect_count'], 'mskill', R['monster_skill_records'], 'buffs', R['buff_count'], 'traits', len(R['traits']), file=sys.stderr)
    with open(os.path.join(out, 'per_skill.jsonl'), 'w', encoding='utf-8') as f:
        for n, R in res.items():
            for s in R.pop('_per_skill'): f.write(json.dumps(dict(s, source=n), ensure_ascii=False) + '\n')
    for R in res.values(): R.pop('rules', None)
    json.dump(res, open(os.path.join(out, 'overhaul_profiles.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(deltas, open(os.path.join(out, 'overhaul_deltas_vs_DD1.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
