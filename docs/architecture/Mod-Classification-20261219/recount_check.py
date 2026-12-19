import json,re,glob,sys
d=json.load(open('work/content_stats.json'))
KEY={'BM01':'BM01_LLE','BM02':'BM02_Sunward','BM03':'BM03_KCC','BM04':'BM04_BR','BM05':'BM05_PBD','BM06':'BM06_Nightmare','BM07':'BM07_Vermintide'}
def checks(v):
    t=v['trinkets'];q=v['quirks'];tw=v['town']
    return [('아이템',f"장신구 {t['count']}개"),('아이템',f"등급 {len(t['rarities'])}종"),('아이템',f"세트 {len(v['trinket_sets'])}개"),
     ('아이템',f"긍정 {q['positive']}"),('아이템',f"부정 {q['negative']}"),('아이템',f"질병 {q['disease']}"),
     ('지역',f"퀘스트 유형 {len(tw['quest_types'])}개"),('지역',f"플롯 퀘스트 {tw['plot_quests']}개"),
     ('지역',f"정의가 없는 몬스터 id {len(v['orphan_mash_refs'])}개"),
     ('마을',f"마을 이벤트 {tw['events']}개"),
     ('몬스터',f"{sum(v['monster_skills_by_family'].values())}개")]
out={}
for f in sorted(glob.glob(sys.argv[1]+'/*_06_Content_Analysis_Rev2.md')):
    tag=f.split('/')[-1][:4]; s=open(f,encoding='utf-8').read().replace(',','')
    res=[(sec,c,c.replace(',','') in s) for sec,c in checks(d[KEY[tag]])]
    out[tag]=[{'section':a,'expect':b,'found':c} for a,b,c in res]
    print(tag,[ (a,b) for a,b,c in res if not c])
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
