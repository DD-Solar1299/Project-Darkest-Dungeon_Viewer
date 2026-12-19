"""Count ID redefinitions (mod type 2) and same-name overwrites (type 1) per overhaul vs DD1.
Additive file = file name differs from every DD1 file at the same folder; ID-redefine = additive file defines an id already defined in DD1."""
import json, sys, os, collections
sys.path.insert(0, os.path.dirname(__file__))
import overhaul_compare as oc
cfg = json.load(open(sys.argv[1])); out = {}
def ids(recs, js):
    I = collections.defaultdict(dict)  # kind -> id -> npath
    for r in recs:
        if r['kind'] == 'effect':
            n = oc.first(r['props'], 'name')
            if n: I['effect'][n] = r['npath']
    for j in js:
        o = j['object']
        if not isinstance(o, dict): continue
        for key, kind in (('buffs', 'buff'), ('quirks', 'quirk'), ('traits', 'trait')):
            for x in o.get(key) or []:
                if isinstance(x, dict) and x.get('id'): I[kind][x['id']] = j['npath']
    return I
base = None; basepaths = None
for name, spec in cfg.items():
    if spec['type'] == 'raw':
        recs, js = [], []
        for root in spec['roots']:
            a, b = oc.load_raw(root, spec.get('skip', [])); recs += a; js += b
    else:
        recs, js = oc.load_decl(spec['dsl'], spec['json'])
    I = ids(recs, js)
    paths = {r['npath'] for r in recs} | {j['npath'] for j in js}
    if base is None:
        base, basepaths = I, paths; continue
    res = {}
    for kind in ('buff', 'effect', 'quirk', 'trait'):
        over = redefine = new = 0
        for i, p in I[kind].items():
            if i in base[kind]:
                if p in basepaths: over += 1
                else: redefine += 1
            else: new += 1
        res[kind] = {'new': new, 'same_name_overwrite': over, 'id_redefine_in_additive_file': redefine}
    res['overwritten_base_files'] = sorted(p for p in paths & basepaths if any(k in p for k in ('buffs.json', 'effects.darkest', 'quirk_library', 'trait_library', 'rules.json', 'camping_skills', 'monster_brains')))
    out[name] = res
    print(name, {k: v for k, v in res.items() if k != 'overwritten_base_files'}, res['overwritten_base_files'][:8], file=sys.stderr)
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
