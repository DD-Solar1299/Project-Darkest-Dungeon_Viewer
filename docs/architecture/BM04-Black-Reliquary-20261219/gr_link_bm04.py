import csv, json, hashlib, re, os, sys, glob, collections
csv.field_size_limit(10**9)
GR='/tmp/gr/dict'; EV=GR+'/ev'; BR='/tmp/brdata/BR'; DD='/tmp/brdata/DD1'; OUT='/tmp/grlink'
INVBR=sys.argv[1]; INVDD=sys.argv[2]
def rcsv(p):
    with open(p,encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
inv_br={r['relpath']:r['sha256'] for r in rcsv(INVBR)}
inv_dd={r['relpath']:r['sha256'] for r in rcsv(INVDD)}
def mappath(a,m):
    if a=='rules.json': return 'shared/rules.json'
    if a=='gr_audit/quirk_library.json': return 'shared/quirk/quirk_library.json'
    if a=='buffs.zip': return 'shared/buffs/'+m
    return a[:-4]+'/'+m
links=[]; delta=[]
# A. file-level
fstat=collections.Counter(); fstat_dd=collections.Counter()
for r in rcsv(GR+'/source_manifest.csv'):
    p=mappath(r['archive'],r['member']); g=r['sha256']
    b=inv_br.get(p); d=inv_dd.get(p)
    s='SAME_HASH' if b==g else ('CHANGED' if b else 'ABSENT_IN_BR')
    sd='SAME_HASH' if d==g else ('CHANGED' if d else 'ABSENT_IN_DD1_CURRENT')
    fstat[s]+=1; fstat_dd[sd]+=1
    links.append(dict(level='file',gr_id='GR-SRC',dictionary_version='v1.0',table='source_manifest.csv',row_key=f"{r['archive']}|{r['member']}",gr_sha256=g,br_path=p,br_sha256=b,comparison_status=s,dd1_current_status=sd,evidence_level='EXACT_HASH',runtime_status='NOT_RUN'))
# helpers
def dsl_records(path,kind):
    out=[]
    try: txt=open(path,encoding='utf-8',errors='replace').read()
    except: return out
    for i,line in enumerate(txt.splitlines(),1):
        s=line.strip()
        if s.startswith(kind+':'):
            m=re.search(r'\.(?:name|id)\s+(?:"([^"]*)"|(\S+))',s)
            if m: out.append((m.group(1) if m.group(1) is not None else m.group(2),i,s))
    return out
def rel(p,root): return os.path.relpath(p,root).replace(os.sep,'/')
summary={}
# B. GR-03 effects
gr_eff={}
for r in rcsv(EV+'/GR-03_04_audit_v0.5/effect_definitions.csv'):
    gr_eff.setdefault(r['id'],r)
def effects_of(root):
    d={}
    for p in glob.glob(root+'/**/*.effects.darkest',recursive=True):
        for n,i,s in dsl_records(p,'effect'): d.setdefault(n,(rel(p,root),i,s))
    return d
br_eff=effects_of(BR)
def fieldset(s): return dict((k,v.strip()) for k,v in re.findall(r'\.(\w+)\s+((?:"[^"]*"\s*)+|[^.\s][^\s]*)',s))
c=collections.Counter()
for n,g in gr_eff.items():
    if n in br_eff:
        p,i,s=br_eff[n]; gf={k:' '.join(' '.join(x) for x in v) for k,v in json.loads(g['fields_json']).items()}
        bf=fieldset(s); norm=lambda x:x.replace('"','').replace(' ','')
        diff=sorted(k for k in set(gf)|set(bf) if norm(gf.get(k,''))!=norm(bf.get(k,'')))
        st='EXACT_FIELDS' if not diff else 'VARIANT'
        links.append(dict(level='record',gr_id='GR-03',table='GR-03_04_audit_v0.5/effect_definitions.csv',row_key=n,gr_locator=g['path']+'|'+g['locator'],br_path=p,br_pointer=f'line:{i}',comparison_status=st,changed_fields=diff[:20],evidence_level='STATIC_TEXT',runtime_status='NOT_RUN'))
    else:
        st='GR_ONLY_NOT_FOUND_IN_BR'; links.append(dict(level='record',gr_id='GR-03',table='effect_definitions.csv',row_key=n,comparison_status=st,evidence_level='STATIC_TEXT',runtime_status='NOT_RUN'))
    c[st]+=1
new_eff=[n for n in br_eff if n not in gr_eff]; c['BR_ONLY_NEW']=len(new_eff)
for n in new_eff:
    p,i,s=br_eff[n]; delta.append(dict(gr_id='GR-03',kind='new_effect_id',id=n,br_path=p,br_pointer=f'line:{i}',reason='BR effect name not in GR v1.0 Base/Radiant/NG+ definitions'))
summary['GR-03_effects']=dict(c,gr_total=len(gr_eff),br_total=len(br_eff))
# GR-04 buffs
gr_buff={}
for r in rcsv(EV+'/GR-03_04_audit_v0.5/buff_definitions.csv'): gr_buff.setdefault(r['id'],r)
br_buff={}
for p in glob.glob(BR+'/**/*.buffs.json',recursive=True):
    try: j=json.load(open(p,encoding='utf-8-sig'))
    except Exception as e: continue
    for k,b in enumerate(j.get('buffs',[])):
        if isinstance(b,dict) and 'id' in b: br_buff.setdefault(b['id'],(rel(p,BR),f'/buffs/{k}',b))
c=collections.Counter(); keys=['stat_type','stat_sub_type','amount','duration_type','duration','rule_type']
def nz(v):
    if v in (None,''): return ''
    try: return str(float(v))
    except: return str(v)
for n,g in gr_buff.items():
    if n in br_buff:
        p,ptr,b=br_buff[n]
        bv={'stat_type':b.get('stat_type'),'stat_sub_type':b.get('stat_sub_type'),'amount':b.get('amount'),'duration_type':b.get('duration_type'),'duration':b.get('duration'),'rule_type':(b.get('rule_type') )}
        diff=[k for k in keys if nz(g.get(k))!=nz(bv.get(k))]
        st='EXACT_FIELDS' if not diff else 'VARIANT'
        links.append(dict(level='record',gr_id='GR-04',table='GR-03_04_audit_v0.5/buff_definitions.csv',row_key=n,gr_locator=g['path']+'|'+g['locator'],br_path=p,br_pointer=ptr,comparison_status=st,changed_fields=diff,gr_values={k:g.get(k) for k in diff},br_values={k:bv.get(k) for k in diff},evidence_level='STATIC_JSON',runtime_status='NOT_RUN'))
    else: st='GR_ONLY_NOT_FOUND_IN_BR'; links.append(dict(level='record',gr_id='GR-04',table='buff_definitions.csv',row_key=n,comparison_status=st,evidence_level='STATIC_JSON',runtime_status='NOT_RUN'))
    c[st]+=1
nb=[n for n in br_buff if n not in gr_buff]; c['BR_ONLY_NEW']=len(nb)
gr_stat_types=set(r['stat_type'] for r in gr_buff.values()); gr_rules=set(r['rule_type'] for r in gr_buff.values())
nst=collections.Counter(); nrt=collections.Counter()
for n in nb:
    p,ptr,b=br_buff[n]
    if b.get('stat_type') not in gr_stat_types: nst[b.get('stat_type')]+=1
    if b.get('rule_type') not in gr_rules: nrt[b.get('rule_type')]+=1
for v,k in nst.items(): delta.append(dict(gr_id='GR-04',kind='new_buff_stat_type',id=v,count=k,reason='stat_type value not observed in GR v1.0 buff definitions'))
for v,k in nrt.items(): delta.append(dict(gr_id='GR-04',kind='new_buff_rule_type',id=v,count=k,reason='rule_type value not observed in GR v1.0 buff definitions'))
summary['GR-04_buffs']=dict(c,gr_total=len(gr_buff),br_total=len(br_buff),new_stat_types=dict(nst),new_rule_types=dict(nrt))
# GR-07 quirks
gq={}
for r in rcsv(EV+'/GR-07_dictionary_v0.1/quirk_records.csv'):
    k=r.get('id') or r.get('quirk_id'); 
    if k: gq.setdefault(k,r)
bq={}
for p in glob.glob(BR+'/**/*quirk_library*.json',recursive=True):
    try: j=json.load(open(p,encoding='utf-8-sig'))
    except: continue
    for k,q in enumerate(j.get('quirks',[])):
        if isinstance(q,dict) and 'id' in q: bq.setdefault(q['id'],(rel(p,BR),f'/quirks/{k}',q))
c=collections.Counter()
for n in gq:
    st='ID_PRESENT_IN_BR' if n in bq else 'GR_ONLY_NOT_FOUND_IN_BR'; c[st]+=1
    links.append(dict(level='record',gr_id='GR-07',table='GR-07_dictionary_v0.1/quirk_records.csv',row_key=n,br_path=bq[n][0] if n in bq else None,br_pointer=bq[n][1] if n in bq else None,comparison_status=st,evidence_level='STATIC_JSON_ID',runtime_status='NOT_RUN'))
c['BR_ONLY_NEW']=sum(1 for n in bq if n not in gq)
for n in bq:
    if n not in gq: delta.append(dict(gr_id='GR-07',kind='new_quirk_id',id=n,br_path=bq[n][0],br_pointer=bq[n][1],is_disease=bq[n][2].get('is_disease'),reason='quirk id not in GR-07 v0.1'))
summary['GR-07_quirks']=dict(c,gr_total=len(gq),br_total=len(bq),gr_id_column_sample=list(rcsv(EV+'/GR-07_dictionary_v0.1/quirk_records.csv')[0].keys())[:6])
# GR-02 skills (actor, skill_id, level) and GR-01 heroes
gs=set(); gact=collections.defaultdict(set)
for r in rcsv(EV+'/GR-02_08_v0.10/skills.csv'):
    t={'heroes':'hero','monsters':'monster'}.get(r['actor_type'],r['actor_type']); gs.add((t,r['actor'],r['skill_id'].strip('"'),r['field_level'].strip('"'))); gact[t].add(r['actor'])
bs={}
for t,folder in (('hero','heroes'),('monster','monsters')):
    for p in glob.glob(f'{BR}/{folder}/**/*.info.darkest',recursive=True)+glob.glob(f'{BR}/mods/**/{folder}/**/*.info.darkest',recursive=True):
        actor=os.path.basename(p).split('.')[0]
        for i,line in enumerate(open(p,encoding='utf-8',errors='replace'),1):
            s=line.strip()
            if s.split(':',1)[0] in ('combat_skill','skill','combat_move_skill','riposte_skill') and ':' in s:
                mi=re.search(r'\.id\s+"?([^"\s]+)"?',s); ml=re.search(r'\.level\s+(\d+)',s)
                if mi: bs.setdefault((t,actor,mi.group(1),ml.group(1) if ml else ''),(rel(p,BR),i))
c=collections.Counter()
for k in gs:
    st='KEY_PRESENT_IN_BR' if k in bs else 'GR_ONLY_NOT_FOUND_IN_BR'; c[st]+=1
c['BR_ONLY_NEW']=sum(1 for k in bs if k not in gs)
summary['GR-02_skills']=dict(c,gr_total=len(gs),br_total=len(bs),gr_hero_actors=len(gact.get('hero',())),gr_monster_actors=len(gact.get('monster',())))
br_heroes=sorted(set(k[1] for k in bs if k[0]=='hero')); gr_heroes=sorted(gact.get('hero',()))
summary['GR-01_heroes']=dict(gr=gr_heroes,br=br_heroes,br_only=[h for h in br_heroes if h not in gr_heroes],gr_only=[h for h in gr_heroes if h not in br_heroes])
for h in summary['GR-01_heroes']['br_only']: delta.append(dict(gr_id='GR-01',kind='new_hero_class',id=h,reason='hero class with combat skills in BR, absent from GR v1.0 15-class scope'))
# GR-08 AI brains
gb=set(r.get('brain_id') or r.get('id') or '' for r in rcsv(EV+'/GR-02_08_v0.10/ai_brains.csv'))
bb={}
for p in glob.glob(BR+'/**/*.monster_brains.json',recursive=True):
    try: j=json.load(open(p,encoding='utf-8-sig'))
    except: continue
    for k,b in enumerate(j.get('monster_brains',[])):
        if isinstance(b,dict) and 'id' in b: bb.setdefault(b['id'],rel(p,BR))
summary['GR-08_ai_brains']=dict(gr_total=len(gb),br_total=len(bb),shared=len(gb&set(bb)),br_only=len(set(bb)-gb),gr_only=len(gb-set(bb)),gr_columns=list(rcsv(EV+'/GR-02_08_v0.10/ai_brains.csv')[0].keys())[:6])
# GR-11 campaign values unified: pointer compare
def jptr(j,ptr):
    cur=j
    for part in ptr.split('/')[1:]:
        part=part.replace('~1','/').replace('~0','~')
        if isinstance(cur,list):
            try: cur=cur[int(part)]
            except: return ('MISSING',None)
        elif isinstance(cur,dict):
            if part not in cur: return ('MISSING',None)
            cur=cur[part]
        else: return ('MISSING',None)
    return ('OK',cur)
cache={}; c=collections.Counter(); per_file=collections.Counter()
for r in rcsv(GR+'/campaign_values_unified.csv'):
    p=mappath(r['archive'],r['member'])
    if p not in cache:
        fp=os.path.join(BR,p)
        try: cache[p]=json.load(open(fp,encoding='utf-8-sig'))
        except Exception: cache[p]=None
    j=cache[p]
    if j is None: st='FILE_ABSENT_OR_UNREADABLE_IN_BR'; bv=None
    else:
        ok,bv=jptr(j,r['pointer'])
        if ok=='MISSING': st='POINTER_MISSING_IN_BR'
        else:
            gv=json.loads(r['value_json'])
            st='EQUAL' if gv==bv else 'CHANGED'
    c[st]+=1; per_file[(p,st)]+=1
    if st!='EQUAL':
        links.append(dict(level='value',gr_id='GR-11',table='campaign_values_unified.csv',row_key=f"{r['archive']}|{r['member']}|{r['pointer']}",br_path=p,br_pointer=r['pointer'],comparison_status=st,gr_value=json.loads(r['value_json']),br_value=bv if st=='CHANGED' else None,evidence_level='EXACT_JSON_POINTER',runtime_status='NOT_RUN'))
summary['GR-11_campaign_values']=dict(c,total=sum(c.values()))
summary['GR-11_by_file']={f'{p}|{s}':n for (p,s),n in sorted(per_file.items())}
# rules.json keys
def flat(j,pre=''):
    if isinstance(j,dict):
        for k,v in j.items(): yield from flat(v,pre+'/'+k)
    else: yield pre,j
try:
    gr_rules_j=None
    br_r=json.load(open(BR+'/shared/rules.json',encoding='utf-8-sig')); dd_r=json.load(open(DD+'/shared/rules.json',encoding='utf-8-sig'))
    bf=dict(flat(br_r)); df=dict(flat(dd_r))
    ch=[k for k in df if k in bf and bf[k]!=df[k]]; add=[k for k in bf if k not in df]; rem=[k for k in df if k not in bf]
    summary['GR-12_rules_json_vs_DD1_current']=dict(dd1_keys=len(df),br_keys=len(bf),changed=len(ch),br_only=len(add),dd1_only=len(rem))
    for k in ch: links.append(dict(level='value',gr_id='GR-12',table='shared/rules.json(DD1 current, GR file hash checked)',row_key=k,br_path='shared/rules.json',comparison_status='CHANGED',gr_value=df[k],br_value=bf[k],evidence_level='EXACT_JSON_POINTER',runtime_status='NOT_RUN'))
    for k in add: delta.append(dict(gr_id='GR-12',kind='new_rules_key',id=k,value=bf[k],br_path='shared/rules.json',reason='rules key absent in DD1 current rules.json'))
except Exception as e: summary['GR-12_rules_json_error']=str(e)
summary['file_level']=dict(br=dict(fstat),dd1_current=dict(fstat_dd),gr_sources=sum(fstat.values()))
os.makedirs(OUT,exist_ok=True)
with open(OUT+'/23_GR_Dictionary_Linkage.jsonl','w',encoding='utf-8') as f:
    for l in links: f.write(json.dumps(l,ensure_ascii=False)+'\n')
with open(OUT+'/25_GR_Dictionary_Delta_Candidates.jsonl','w',encoding='utf-8') as f:
    for l in delta: f.write(json.dumps(l,ensure_ascii=False)+'\n')
json.dump(summary,open(OUT+'/gr_link_summary.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(json.dumps({k:v for k,v in summary.items() if k!='GR-11_by_file'},ensure_ascii=False,indent=1)[:6000]); print(len(links),len(delta))
