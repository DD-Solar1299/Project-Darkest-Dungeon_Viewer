import re,json,glob,sys
TYPE={'BM01':'대형 오버홀','BM04':'대형 오버홀','BM05':'대형 오버홀','BM02':'지역·콘텐츠 추가','BM03':'지역·콘텐츠 추가','BM07':'지역·콘텐츠 추가','BM06':'밸런스·난이도'}
REQ={'대형 오버홀':['영웅','몬스터','지역','전투','아이템','마을'],'지역·콘텐츠 추가':['몬스터','지역','전투','아이템'],'밸런스·난이도':['몬스터','전투','아이템'],
 '영웅 추가':['영웅','전투','리소스'],'공식 DLC(참고)':['영웅','전투','리소스'],'기능 라이브러리/DLL':['리소스'],'외형·리소스':['리소스'],'지도·편의·UI':['리소스'],'기능 라이브러리':['리소스']}
REQ.update({'지역·콘텐츠 추가/지역 추가':['몬스터','지역','전투','아이템'],'지역·콘텐츠 추가/몬스터·보스 추가':['몬스터','지역','전투'],
 '지역·콘텐츠 추가/아이템·기벽 추가':['아이템','전투'],'지역·콘텐츠 추가/마을 건물 추가':['마을','리소스'],'밸런스·난이도/영웅 조정':['영웅','전투'],
 '밸런스·난이도/편성·규칙 조정':['지역','전투'],'밸런스·난이도/다른 모드 조정':['몬스터','전투','아이템']})
# section -> header regex
HDR={'영웅':r'영웅$','몬스터':r'몬스터','지역':r'지역','전투':r'(전투 체계|기상·붕괴)','아이템':r'(아이템|장신구|기벽·질병)','마을':r'마을','리소스':r'리소스'}
MET={'영웅':[['전투 스킬 수','해당 없음'],['같은 id','해당 없음'],['mode','해당 없음']],
 '몬스터':[['스킬 선언'],['고유 스킬'],['스킬 필드'],['새 계열','신규 폴더','변형'],['디버프']],
 '지역':[['주요','편성'],['퀘스트 유형'],['플롯'],['정의가 없는'],['DD1 대비 편성']],
 '전투':[['기상·붕괴'],['rules'],['고유 상태'],['buff stat']],
 '아이템':[['장신구'],['등급'],['세트'],['긍정'],['질병'],['소모품']],
 '마을':[['건물'],['이벤트'],['비용']],
 '리소스':[['이미지','텍스처','스프라이트'],['Spine','스파인'],['오디오','사운드']]}
def sections(txt):
    out={};cur=None
    for l in txt.split('\n'):
        if l.startswith('## '): cur=l[3:].strip(); out[cur]=[]
        elif cur: out[cur].append(l)
    return out
def score_doc(path,typ):
    txt=open(path,encoding='utf-8').read(); secs=sections(txt); res=[]
    for s in REQ[typ]:
        body=[]; names=[]
        for h,b in secs.items():
            if re.search(HDR[s],h) and not h.startswith(('0.','1. 요약')): body+=b; names.append(h)
        t='\n'.join(body)
        first=next((l for l in body if l.strip()),'')
        q=int(bool(first) and not first.startswith('|'))
        miss=[m[0] for m in MET[s] if not any(k in t for k in m)]
        n=int(bool(body) and not miss)
        prose='\n'.join(l for l in body if not l.startswith('- 필수 수치'))
        d=int(bool(re.search(r'(DD1|원본|BR 원본|→)', prose)))
        e=int(bool(re.search(r'(확인|추정|미확인)',t)) and '`' in t)
        res.append(dict(section=s,headers=names,질문응답=q,수치완비=n,DD1대비=d,근거표시=e,missing=miss,points=q+n+d+e))
    tot=sum(r['points'] for r in res); mx=4*len(res)
    return dict(type=typ,sections=res,points=tot,max=mx,pct=round(100*tot/mx,1),passed=tot/mx>=0.8 and all(r['수치완비'] for r in res))
if __name__=='__main__':
    import argparse,os
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
    ap=argparse.ArgumentParser(); ap.add_argument('dir'); ap.add_argument('out'); ap.add_argument('--types'); ap.add_argument('--recount')
    a=ap.parse_args(); types=json.load(open(a.types)) if a.types else TYPE
    rc=json.load(open(a.recount)) if a.recount else {}
    out={}
    for f in sorted(glob.glob(a.dir+'/*_06_Content_Analysis_Rev2.md')):
        tag=f.split('/')[-1].split('_06_')[0]; r=score_doc(f,types[tag])
        for sec in r['sections']:
            bad=[c['expect'] for c in rc.get(tag,[]) if c['section']==sec['section'] and not c['found']]
            sec['recount_mismatch']=bad
            if bad and sec['수치완비']: sec['수치완비']=0; sec['points']-=1
        r['points']=sum(x['points'] for x in r['sections']); r['pct']=round(100*r['points']/r['max'],1)
        r['passed']=r['pct']>=80 and all(x['수치완비'] for x in r['sections'])
        out[tag]=r
    json.dump(out,open(a.out,'w'),ensure_ascii=False,indent=1)
    for k,v in out.items():
        print(k,v['type'],v['points'],'/',v['max'],v['pct'],'PASS' if v['passed'] else 'FAIL',[(x['section'],x['points'],x['missing'],x['recount_mismatch']) for x in v['sections'] if x['points']<4])
