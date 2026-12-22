"""Build ovc + classify config entries for other-mods batch 2. usage: python3 -I build_om2_config.py <raw_dir> <text_dir> <out_dir>"""
import csv, json, os, re, sys, html
RAW, TXT, OUT = sys.argv[1:4]
units = list(csv.DictReader(open(os.path.join(RAW, 'units.csv'), encoding='utf-8-sig')))
GROUP = {'workshop': 'Workshop', '노말 모드모음': '로컬 모음(노말 모드모음)', '데오볼렌테': '로컬 모음(데오볼렌테)'}
ovc, cls = {}, {}
for u in units:
    t = u['tag']
    if t == 'nm_root': continue
    root = os.path.join(TXT, t); pre = ''; skip = []
    if t == 'dv_006': pre = 'Eos_MainPage/'; root = os.path.join(TXT, t, 'Eos_MainPage')
    if t == 'nm_005': skip = ['Originals']
    title = ''
    px = os.path.join(root, 'project.xml')
    if os.path.exists(px):
        m = re.search(r'<Title>(.*?)</Title>', open(px, encoding='utf-8-sig', errors='replace').read(), re.S)
        if m: title = html.unescape(m.group(1)).strip()
    name = u['name']
    disp = (title or name)[:60]
    if t.startswith('ws_'): origin = f'Workshop {name}'
    else: origin = f"{GROUP[u['group']]}: {name}"
    k = 'OM2_' + t
    ovc[k] = {'type': 'raw', 'roots': [root], 'skip': skip}
    spec = {'title': f'{disp} [{t}]', 'origin': origin, 'inventory': os.path.join(RAW, f'inventory_{t}.csv'),
            'text': [root + '/**/*'], 'profile_key': k, 'loader': {'type': 'raw', 'roots': [root]}}
    if skip: spec['skip'] = [s + '/' for s in skip]
    if pre: spec['strip_prefix'] = pre; spec['skip'] = ['NSFWContent/']
    cls[k] = spec
json.dump(ovc, open(os.path.join(OUT, 'ovc_om2.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(cls, open(os.path.join(OUT, 'cls_om2.json'), 'w'), ensure_ascii=False, indent=1)
print(len(ovc))
for k, v in cls.items(): print(k, v['title'])
