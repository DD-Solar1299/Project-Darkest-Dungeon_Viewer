import json, os, sys
C = json.load(open('work/mod_cards.json')); M = json.load(open('work/other_metrics.json'))
CM = json.load(open('work/conflict_matrix.json'))
OUT = sys.argv[1]
HEAD = "정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`."
def res_line(k):
    r = M[k]['resources']
    g = lambda key: r.get(key, 0)
    return (f"- 필수 수치(확인): 이미지 추가 {g('이미지 추가')}·덮어쓰기 {g('이미지 덮어쓰기')}(그중 원본과 같은 사본 {g('이미지 원본과 같은 사본')}), "
            f"Spine 추가 {g('Spine 추가')}·덮어쓰기 {g('Spine 덮어쓰기')}(같은 사본 {g('Spine 원본과 같은 사본')}), "
            f"오디오 뱅크 {g('오디오 뱅크 추가')}·오디오 연결 json {g('오디오 연결(json) 추가')}, 영상 {g('영상 추가')}, DLL {g('DLL 추가')}, "
            f"darkest 데이터 추가 {g('darkest 데이터 추가')}·덮어쓰기 {g('darkest 데이터 덮어쓰기')}(같은 사본 {g('darkest 데이터 원본과 같은 사본')}), json 데이터 추가 {g('json 데이터 추가')}·덮어쓰기 {g('json 데이터 덮어쓰기')}, 현지화 {g('현지화 추가') + g('현지화 덮어쓰기')}. 파일별 목록: `other_mod_metrics.json`의 {k}.resources, 카드 `mod_cards_all.json`.")
def dd1_line(k):
    c = C[k]['모드 종류 근거']; over = c['덮어쓰기 파일']; same = c['덮어쓰기 중 원본과 같은 내용']; add = c['추가 파일']
    return f"- DD1 대비: 원본 경로를 덮어쓰는 파일 {over}개(그중 원본과 바이트까지 같은 사본 {same}개, 실제로 바뀌는 것 {over - same}개), 원본에 없는 새 경로 {add}개(확인)."
def conflicts(k):
    rows = []
    for pair, v in CM.items():
        a, b = pair.split('|')
        if k in (a, b) and v['등급'] != '없음':
            o = b if a == k else a
            rows.append((['없음','낮음','중간','높음'].index(v['등급']), f"{C[o]['기본']['이름']} {v['등급']}(같은 경로 {v['같은 경로 파일']}{', 통째 겹침 ' + ', '.join(v['통째 파일 겹침']) if v['통째 파일 겹침'] else ''})"))
    rows.sort(reverse=True)
    return '; '.join(x for _, x in rows[:4]) or '설치 표본 중 겹침 없음'
def hero_block(k, extra):
    L = []
    for h, x in M[k]['heroes'].items():
        L.append(f"- {h}: 전투 스킬 수 {len(x['combat_skills'])}({', '.join(x['combat_skills'])}), DD1과 같은 id 0, mode {len(x['modes'])}개{(' (' + ', '.join(x['modes'][:8]) + (' …' if len(x['modes']) > 8 else '') + ')') if x['modes'] else ''}(확인, `other_mod_metrics.json`의 heroes).")
    return extra[:1] + L + extra[1:]
def combat_line(k, traits_new=0, actor=0):
    nf = M[k]['new_fields']; c = C[k]['모드 종류 근거']
    st = nf.get('new_buff_stat_types', []); ru = nf.get('new_buff_rule_types', []); ef = nf.get('new_effect_fields', [])
    unk = c['엔진 목록에 없는 값(오타·무효 후보)']
    s = (f"- 필수 수치(확인): 기상·붕괴 신규 {traits_new}, rules 변경 0, 고유 상태(actor_dot) {actor}, 효과 {M[k]['effects']}개, 버프 {M[k]['buffs']}개, "
         f"DD1에 없는 buff stat {len(st)}({', '.join(st) or '없음'})·rule {len(ru)}({', '.join(ru) or '없음'})·Effect 필드 {len(ef)}({', '.join(ef) or '없음'}).")
    s += " 목록: `other_mod_metrics.json`의 " + k + ".new_fields."
    if unk: s += f" 다음 값은 Darkest.exe 목록에 없어 오타 후보로 보고 모드 종류 3에서 뺐다: {', '.join(unk)}."
    return s
def card_head(k, summary):
    c = C[k]; b = c['기본']
    return [f"## 0. 요약", f"- 유형: {c['유형']}, 형태 {c['형태']}, 모드 종류 {' + '.join(c['모드 종류'])}, 설치 위치 {b.get('설치 위치','mods')}, 파일 {b['파일 수']}개 {b['크기(MB)']} MB(카드 자동 판정, 확인).", *summary,
            f"- 충돌(설치 표본 간): {conflicts(k)}."]
DOCS = {}
def doc(k, title, summary, sections, checks):
    L = [f"# {title} — 콘텐츠 분석 Rev.2 (2026-12-19)", "", HEAD, ""] + card_head(k, summary) + [""]
    for h, body in sections: L += [h, ""] + body + [""]
    L += ["## 8. 확인 필요", ""] + checks + [""]
    open(os.path.join(OUT, f"{k}_06_Content_Analysis_Rev2.md"), 'w', encoding='utf-8').write('\n'.join(L)); DOCS[k] = title
exec(open(sys.argv[2], encoding='utf-8').read())
json.dump(DOCS, open(os.path.join(OUT, 'docs_index.json'), 'w'), ensure_ascii=False, indent=1)
print(len(DOCS))
