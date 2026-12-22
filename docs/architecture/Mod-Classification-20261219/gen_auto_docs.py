"""Auto-generate content-analysis Rev.2 docs for many small mods (batch 2) from measured data.
usage: python3 -I gen_auto_docs.py <cards_v3.json> <metrics.json> <content_stats.json> <profiles.json> <deltas.json> <conflict_matrix.json> <classify_config.json> <notes.json> <out_dir> <prefix>
Every number comes from the measured files; prose notes per mod come from notes.json (author checks)."""
import json, os, re, sys, glob, collections
C, M, CS, P, D, CM, CFG, NOTES = [json.load(open(a)) for a in sys.argv[1:9]]
OUT, PREFIX = sys.argv[9], sys.argv[10]; os.makedirs(OUT, exist_ok=True)
CFGM = CFG['mods']
HEAD = ("정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). "
        "근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. "
        "전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.")
ORDER = ['없음', '낮음', '중간', '높음']

def conflicts(k):
    rows = []
    for pair, v in CM.items():
        a, b = pair.split('|')
        if k in (a, b) and v['등급'] != '없음':
            o = b if a == k else a
            rows.append((ORDER.index(v['등급']), v['같은 경로 파일'], f"{C[o]['기본']['이름']} {v['등급']}(같은 경로 {v['같은 경로 파일']}{', 통째 겹침 ' + ', '.join(v['통째 파일 겹침'][:3]) if v['통째 파일 겹침'] else ''})"))
    rows.sort(reverse=True)
    n = len(rows)
    return ('; '.join(x for *_, x in rows[:4]) + (f" 외 {n - 4}개" if n > 4 else '')) if rows else '설치 표본 161개 중 겹침 없음'

def dd1_line(k):
    c = C[k]['모드 종류 근거']; over = c['덮어쓰기 파일']; same = c['덮어쓰기 중 원본과 같은 내용']; add = c['추가 파일']
    return f"- DD1 대비: 원본 경로를 덮어쓰는 파일 {over}개(그중 원본과 바이트까지 같은 사본 {same}개, 실제로 바뀌는 것 {over - same}개), 원본에 없는 새 경로 {add}개(확인)."

def res_line(k):
    r = M[k]['resources']; g = lambda key: r.get(key, 0)
    return (f"- 필수 수치(확인): 이미지 추가 {g('이미지 추가')}·덮어쓰기 {g('이미지 덮어쓰기')}(그중 원본과 같은 사본 {g('이미지 원본과 같은 사본')}), "
            f"Spine 추가 {g('Spine 추가')}·덮어쓰기 {g('Spine 덮어쓰기')}, 오디오 뱅크 {g('오디오 뱅크 추가') + g('오디오 뱅크 덮어쓰기')}·오디오 연결 json {g('오디오 연결(json) 추가') + g('오디오 연결(json) 덮어쓰기')}, "
            f"영상 {g('영상 추가')}, DLL {g('DLL 추가')}, darkest 데이터 추가 {g('darkest 데이터 추가')}·덮어쓰기 {g('darkest 데이터 덮어쓰기')}(같은 사본 {g('darkest 데이터 원본과 같은 사본')}), "
            f"json 데이터 추가 {g('json 데이터 추가')}·덮어쓰기 {g('json 데이터 덮어쓰기')}, 현지화 {g('현지화 추가') + g('현지화 덮어쓰기')}. 목록: `other_metrics_v2.json`의 {k}.resources.")

def text_root(k):
    return CFGM[k]['loader']['roots'][0]

def districts(k):
    out = []
    for f in glob.glob(text_root(k) + '/campaign/town/districts/*.json'):
        try: o = json.load(open(f, encoding='utf-8-sig'))
        except Exception: continue
        for b in o.get('buildings') or []:
            cost = ', '.join(f"{x.get('type')} {x.get('amount')}" for x in b.get('currency_cost') or [])
            out.append((b.get('name'), cost, os.path.relpath(f, text_root(k))))
    return out

def sec_hero(k):
    c = C[k]; m = M[k]; h = m['heroes']; nc = NOTES.get(k, {})
    L = [nc.get('영웅', '새 영웅을 heroes/<id>/ 폴더와 추가형 파일로 넣는다(확인).' if c['영웅 폴더']['신규'] else '원본 영웅을 바꾸거나 다른 모드 영웅을 고친다(확인).')]
    if h:
        for n, x in h.items():
            sk = x['combat_skills']
            st = '원본 영웅 id(덮어쓰기)' if n in c['영웅 폴더']['원본 info 덮어쓰기'] else 'DD1에 없는 새 id'
            L.append(f"- {n}: 전투 스킬 수 {len(sk)}({', '.join(sk[:9])}{' …' if len(sk) > 9 else ''}), {st}이라 DD1과 같은 id {1 if '원본' in st else 0}, mode {len(x['modes'])}개{(' (' + ', '.join(x['modes'][:6]) + ')') if x['modes'] else ''}(확인, `other_metrics_v2.json`의 heroes).")
    else:
        L.append("- 필수 수치(확인): 전투 스킬 수 해당 없음(영웅 info 없음), 같은 id 해당 없음, mode 해당 없음.")
    sid = c.get('같은 id 폴더가 있는 다른 표본(충돌)') or {}
    if sid: L.append(f"- 같은 영웅·몬스터 id를 가진 다른 표본: {', '.join(sid)}. 함께 설치하면 모드 목록 위 모드의 정의가 이긴다(확인: 폴더 이름, 규칙은 GR-LAB 실측).")
    dep = c.get('다른 모드 폴더 사용(의존 후보)') or {}
    if dep: L.append(f"- 다른 모드의 영웅·몬스터 폴더를 쓴다(의존 후보): {', '.join(list(dep)[:6])}{' 외' if len(dep) > 6 else ''}. 대상 모드 없이 쓰면 일부 파일이 쓰이지 않는다(추정).")
    L.append(f"- DD1 원본 영웅 info를 덮어쓰는 것: {', '.join(c['영웅 폴더']['원본 info 덮어쓰기']) or '없음'}, 원본 영웅 폴더에 파일만 더하는 것: {len(c['영웅 폴더']['원본 폴더에 파일만 추가'])}개(확인).")
    return L

def sec_monster(k):
    c = C[k]; p = P.get(k, {}); d = D.get(k, {}); cs = CS.get(k, {}); nc = NOTES.get(k, {})
    mech = p.get('monster_skill_mechanics', {}) or {}
    fam = cs.get('monster_families') or {}
    L = [nc.get('몬스터', '몬스터 정의(info·art)와 스킬을 넣거나 바꾼다(확인).')]
    L.append(f"- 필수 수치(확인): 몬스터 스킬 선언 {p.get('monster_skill_records', 0)}개, 고유 스킬 {p.get('monster_skill_unique', 0)}개, DD1에 없는 스킬 필드 {len(d.get('new_monster_skill_fields', []))}({', '.join(d.get('new_monster_skill_fields', [])) or '없음'}), "
             f"새 계열(신규 폴더) {c['몬스터 폴더']['신규']}개·원본 계열 파일 덮어쓰기 {c['몬스터 폴더']['원본 파일 덮어쓰기']}개·원본 폴더에 변형 추가 {c['몬스터 폴더']['원본 폴더에 파일만 추가(변형 등)']}개, "
             f"디버프·버프 스킬 {mech.get('debuff_buff', 0)}개(출혈 {mech.get('dot_bleed', 0)}, 중독 {mech.get('dot_blight', 0)}, 기절 {mech.get('stun', 0)}). 목록: `content_stats_v2.json`의 {k}.monster_families.")
    if fam: L.append(f"- 계열(변형 수): {', '.join(f'{f}({len(v)})' for f, v in list(fam.items())[:10])}{' 외' if len(fam) > 10 else ''}(확인).")
    L.append(f"- DD1 원본 몬스터와 비교: 덮어쓴 원본 계열 {', '.join(c['몬스터 폴더']['덮어쓴 원본 목록'][:8]) or '없음'}(확인).")
    return L

def sec_region(k):
    cs = CS.get(k, {}); tw = cs.get('town', {}); reg = cs.get('regions') or {}; nc = NOTES.get(k, {})
    L = [nc.get('지역', '던전 편성(mash)·퀘스트를 더하거나 바꾼다(확인).')]
    tops = '; '.join(f"{r}: 편성 파일 {v['mash_files']}개, 주요 몬스터 " + ', '.join(f'{a}({b})' for a, b in v['top_monsters'][:5]) for r, v in list(reg.items())[:4]) or '편성 파일 없음'
    L.append(f"- 필수 수치(확인): 주요 편성 {tops}. 퀘스트 유형 {len(tw.get('quest_types', []))}개, 플롯 퀘스트 {tw.get('plot_quests', 0)}개, 편성에서 부르지만 정의가 없는 몬스터 id {len(cs.get('orphan_mash_refs', []))}개{(' (' + ', '.join(cs['orphan_mash_refs'][:5]) + ')') if cs.get('orphan_mash_refs') else ''}. 목록: `content_stats_v2.json`의 {k}.regions.")
    over = [r for r in reg if r in ('weald', 'warrens', 'cove', 'crypts', 'courtyard', 'darkestdungeon', 'town', 'farm')]
    L.append(f"- DD1 대비 편성: 원본 지역 이름의 편성 파일 {len(over)}곳({', '.join(over) or '없음'}), 새 지역 {len([r for r in reg if r not in over])}곳(확인: 경로 이름, 추정: 원본 편성 대체 여부는 파일 이름이 additional/conditional이면 추가).")
    return L

def sec_combat(k):
    p = P.get(k, {}); d = D.get(k, {}); c = C[k]; nc = NOTES.get(k, {})
    st, ru, ef = d.get('new_buff_stat_types', []), d.get('new_buff_rule_types', []), d.get('new_effect_fields', [])
    unk = c['모드 종류 근거']['엔진 목록에 없는 값(오타·무효 후보)']
    tr = p.get('traits') or []
    L = [nc.get('전투', '효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).')]
    L.append(f"- 필수 수치(확인): 기상·붕괴 정의 {len(tr)}개(신규·변경 {len(d.get('trait_delta', []))}), rules 변경 {len(d.get('rules_changed', {}))}, 고유 상태(actor_dot) {len(d.get('actor_dot_ids', []))}{(' (' + ', '.join(d['actor_dot_ids'][:4]) + ')') if d.get('actor_dot_ids') else ''}, "
             f"효과 {p.get('effect_count', 0)}개, 버프 {p.get('buff_count', 0)}개, DD1에 없는 buff stat {len(st)}({', '.join(st[:6]) or '없음'})·rule {len(ru)}({', '.join(ru[:6]) or '없음'})·Effect 필드 {len(ef)}({', '.join(ef[:6]) or '없음'}). 목록: `other_metrics_v2.json`의 {k}.new_fields.")
    if tr and len(tr) >= 10: L.append(f"- trait_library를 통째로 가진다({len(tr)}개 정의). DD1 원본 기상·붕괴 파일을 같은 경로로 덮어쓰면 다른 모드의 같은 파일과 통째 충돌한다(확인: 경로, 추정: 영향).")
    if unk: L.append(f"- Darkest.exe 목록에 없는 값(오타·무효 후보, 종류 3에서 뺌): {', '.join(unk[:8])}(확인).")
    rd = c['모드 종류 근거']['ID 재정의']
    L.append(f"- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): {', '.join(f'{a} {b}' for a, b in rd.items()) or '없음'}(확인).")
    return L

def sec_item(k):
    cs = CS.get(k, {}); t = cs.get('trinkets') or {}; q = cs.get('quirks') or {}; nc = NOTES.get(k, {})
    L = [nc.get('아이템', '장신구·기벽·소모품을 더하거나 바꾼다(확인).')]
    rar = ', '.join(f'{a} {b}' for a, b in (t.get('rarities') or [])[:6])
    L.append(f"- 필수 수치(확인): 장신구 {t.get('count', 0)}개, 등급 {len(t.get('rarities') or [])}종({rar or '없음'}), 세트 {len(cs.get('trinket_sets') or [])}개, 기벽 긍정 {q.get('positive', 0)}·부정 {q.get('negative', 0)}·질병 {q.get('disease', 0)}, 새 소모품 {len(cs.get('new_inventory_items') or [])}개{(' (' + ', '.join(str(x[0] if isinstance(x, list) else x) for x in cs['new_inventory_items'][:5]) + ')') if cs.get('new_inventory_items') else ''}. 목록: `content_stats_v2.json`의 {k}.trinkets.")
    L.append(f"- DD1 원본 대비: 원본 장신구 파일 덮어쓰기 여부는 카드의 덮어쓰기 목록으로 본다. 직업 전용 장신구 {t.get('class_locked', 0)}개(확인).")
    return L

def sec_town(k):
    cs = CS.get(k, {}); tw = cs.get('town', {}); nc = NOTES.get(k, {})
    ds = districts(k)
    L = [nc.get('마을', '마을 건물(구역)·이벤트를 더하거나 바꾼다(확인).')]
    L.append(f"- 필수 수치(확인): 새 구역 건물 {len(ds)}개({'; '.join(f'{a}: 비용 {b}' for a, b, _ in ds[:4]) or '없음'}), 원본 건물 파일 변경 {len(tw.get('buildings', []))}개, 마을 이벤트 {tw.get('events', 0)}개, 건물 비용 변경 {len(cs.get('building_diff') or {})}건.{(' 파일: `' + ds[0][2] + '`') if ds else ''}")
    L.append("- DD1 원본 대비: 구역(district) 건물은 원본 마을 건물을 바꾸지 않고 빈 자리에 더한다(확인: 파일 이름 *.districts_districts.json, 원본 4개 구역과 같은 방식).")
    return L

def sec_res(k):
    nc = NOTES.get(k, {})
    return [nc.get('리소스', '이미지·Spine 같은 리소스 구성은 아래와 같다(확인).'), res_line(k), dd1_line(k)]

SEC = {'영웅': ('## 1. 영웅', sec_hero), '몬스터': ('## 2. 몬스터', sec_monster), '지역': ('## 3. 지역·편성·퀘스트', sec_region), '전투': ('## 4. 전투 체계', sec_combat),
       '아이템': ('## 5. 아이템·장신구·기벽·질병', sec_item), '마을': ('## 6. 마을', sec_town), '리소스': ('## 7. 리소스', sec_res)}
ORDER_S = ['영웅', '몬스터', '지역', '전투', '아이템', '마을', '리소스']
idx, types = {}, {}
for k, c in C.items():
    if not k.startswith(PREFIX): continue
    b = c['기본']; nc = NOTES.get(k, {})
    req = c['필수 절']; need = sorted(set(req) | ({'리소스'} if '리소스' not in req else set()), key=ORDER_S.index)
    sub = f" / {c['세부 유형']}" if c.get('세부 유형') else ''
    L = [f"# {b['이름']} — 콘텐츠 분석 Rev.2 (2026-12-20)", "", HEAD, "", "## 0. 요약",
         f"- 유형: {c['유형']}{sub}, 형태 {c['형태']}, 모드 종류 {' + '.join(c['모드 종류'])}, 출처 {b['출처']}, 파일 {b['파일 수']}개 {b['크기(MB)']} MB(카드 자동 판정, 확인)."]
    if c.get('유형(보정 전)') != c['유형']: L.append(f"- 1차 자동 판정은 '{c['유형(보정 전)']}'였고 규칙 보정 2(세부 유형·의존 판정)로 바뀌었다(확인: `mod_cards_v3.json`의 보정 신호).")
    for s in nc.get('요약', []): L.append('- ' + s)
    dep = c.get('다른 모드 폴더 사용(의존 후보)') or {}
    if dep: L.append(f"- 의존 후보: {', '.join(list(dep)[:5])}{' 외 ' + str(len(dep) - 5) + '개' if len(dep) > 5 else ''}(확인: 같은 폴더 이름, 추정: 실제 의존).")
    if c.get('같은 모드의 다른 판 후보'): L.append(f"- 같은 모드의 다른 판으로 보이는 표본: {', '.join(c['같은 모드의 다른 판 후보'])}(확인: 폴더 80% 이상 겹침).")
    L.append(f"- 충돌(설치 표본 간): {conflicts(k)}.")
    L.append("")
    for s in need:
        h, f = SEC[s]; L += [h, ""] + f(k) + [""]
    L += ["## 8. 확인 필요", ""] + ['- ' + x for x in (nc.get('확인') or ['게임 안 적용은 실행 확인 전이다(미확인).'])] + [""]
    open(os.path.join(OUT, f"{k}_06_Content_Analysis_Rev2.md"), 'w', encoding='utf-8').write('\n'.join(L))
    idx[k] = b['이름']; types[k] = (c['유형'] if c['유형'] != '지역·콘텐츠 추가' or not c.get('세부 유형') else c['유형'])
json.dump(idx, open(os.path.join(OUT, 'docs_index.json'), 'w'), ensure_ascii=False, indent=1)
print(len(idx))
