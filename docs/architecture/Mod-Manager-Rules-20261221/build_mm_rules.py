"""Build the unified mod-manager rule table (mod_manager_rules.json).
usage: python3 -I build_mm_rules.py <compat_rules.json> <engine_validation_rules.json> <out.json>"""
import json, sys
compat = {r['id']: r for r in json.load(open(sys.argv[1]))['규칙']}
ev = {r['id']: r for r in json.load(open(sys.argv[2]))['rules']}
R = []
def rule(id, 갈래, 이름, 검사, 방법, 근거, 수준, 심각도, 해결, 기법=(), EV=()):
    for e in EV: assert e in ev, e
    R.append({'id': id, '갈래': 갈래, '이름': 이름, '검사': 검사, '검사 방법': 방법, '근거': 근거, '확인 수준': 수준,
              '심각도': 심각도, '해결 안내': 해결, '관련 기법': list(기법), '관련 엔진 규칙': list(EV)})
S, LG, BOTH = '정적(파일)', '로그(app.log)', '정적+로그'
# L: install / structure
rule('L01', '설치·구조', '폴더 깊이 잘못', '게임 데이터 폴더(heroes·shared 등)가 mods\\<모드>\\ 바로 아래에 없음', S, '엔진은 mods\\<폴더>\\ 바로 아래만 읽음(Hero Skin Viewer 사례: ZIP 구조째 한 단계 깊게 설치)', '확인', 3, '안쪽 폴더 내용을 한 단계 위로 올려 설치')
rule('L02', '설치·구조', 'project.xml 없음', 'project.xml이 없음', S, '게임 안 모드 목록·Workshop 업로더는 project.xml로 모드를 식별. 없으면 이름·순서 관리가 어려움', '추정', 1, '프로그램이 기본 project.xml을 만들어 줌(내용 파일은 그대로)')
rule('L03', '설치·구조', '모드 안 dlc 경로', '모드가 dlc\\ 경로 파일을 가짐', S, '모드 분류 기준 종류 5(비공식 dlc 설치) 판정 규칙', '추정', 2, 'DLC 설치 여부 확인. 설치 폴더 교체형이면 안내만 제공(사용자 결정 2026-12-19)', ['T10', 'T20'])
rule('L04', '설치·구조', 'DLL 포함', '모드 폴더에 .dll이 있음', S, 'DDModLoader가 읽는 DLL 모드이거나 도구 부속(LLE localization\\*.dll). 틀 밖 기능', '확인', 1, 'DDModLoader 설치·cfg 확인 안내. 도구 부속이면 무시', ['T22'])
rule('L05', '설치·구조', '같은 모드 다른 판 동시 사용', '두 켜진 모드의 데이터 파일이 80% 이상 같은 경로·같은 내용', S, '같은 판 판정 규칙(Sunward↔nm_062, Vermintide↔nm_055 실측)', '확인', 2, '둘 중 하나만 켬', ['T24'])
rule('L06', '설치·구조', '엔진이 안 읽는 파일 이름', '파일 이름이 엔진 탐색 규칙에 맞지 않음(예: *.trait_library.override.json)', S, 'exe 탐색 정규식 .*trait_library.json(mod-load-rules). 영웅 제작 틀 일괄 검사: nm_102·nm_110', '추정', 2, '파일 이름을 <이름>.trait_library.json으로 바꿈')
rule('L07', '설치·구조', '파일 문법 문제', '"값".필드 띄어쓰기 빠짐, string_table.xml 문법 오류, .darkest에 JSON 내용', S, '영웅 제작 틀 일괄 검사: 영웅 22명 51건, XML 오류 6명, nm_070 .buffs.darkest. 여러 줄 레코드(다음 줄이 .필드)는 정상으로 이어 읽음', '추정', 2, '띄어쓰기·주석 수정, 형식에 맞는 확장자로 변경')
# C: compat C01–C09 (from compat_rules.json)
names = {'C01': '공용 목록 파일 충돌', 'C02': '영웅·몬스터 정의 파일 충돌', 'C03': '편성(mash) 파일 충돌', 'C04': '기타 데이터 파일 충돌', 'C05': '같은 id 다른 정의', 'C06': '원본 사본이 다른 모드 변경을 덮음', 'C07': '같은 영웅·몬스터 폴더 id', 'C08': '리소스·현지화 같은 경로', 'C09': '같은 내용(무해)'}
lvl = {'C05': '확인', 'C01': '확인'}
for cid, c in compat.items():
    rule(cid, '모드 간 충돌', names[cid], c['검사'], S, '나중에 읽힌 정의가 이김(모드 목록 위 > 아래 > DLC > 원본, 같은 모드 안은 파일 이름 뒤쪽). GR-LAB F/G 실측. 승자: ' + c['승자'], '확인', c['심각도'], c['해결'], {'C01': ['T07'], 'C06': ['T02'], 'C07': ['T04', 'T04m']}.get(cid, []))
rule('C10', '모드 간 충돌', '공용 캠핑 스킬 재정의(정상)', '공용 캠핑 스킬(encourage·first_aid·pep_talk)을 같은 id + hero_classes 새 영웅으로 다시 적음', S, '공식 Fire\'s Edge duelist 파일과 같은 방식. 영웅 모드 51명 사용(영웅 제작 틀 일괄 검사)', '확인', 0, '경고 안 함(정상 기법)', ['T04'])
rule('O01', '모드 간 충돌', '순서 예외: 장신구 등급 중복', '같은 장신구 등급(rarity) id가 여러 번 정의됨', S, '장신구 등급 중복만은 먼저 읽힌 정의가 남음(GR-LAB H 실측) — 일반 규칙의 예외', '확인', 1, '프로그램 순서 안내에서 이 항목만 반대로 표시', ['T15'])
# T: technique warnings
rule('T02', '기법 경고', '원본과 같은 사본', '원본과 바이트까지 같은 데이터 파일을 모드가 가짐', S, '기법 T02. 위에 두면 아래 모드의 같은 파일 변경을 되돌림(C06의 원인)', '확인', 1, '사본 파일 제외 또는 이 모드를 아래로', ['T02'])
rule('T07', '기법 경고', '공용 목록 통째 덮어쓰기', '공용 목록 파일(trait_library 등 18개)을 원본 경로 그대로 바꿈', S, '기법 T07. 161종 중 59종. trait_library 통째 덮어쓰기 9종 실측(다른 모드 성향 사라짐)', '확인', 2, '병합 패치로 합치기. 모드 제작 때는 접미사 파일(T03) 권장', ['T07', 'T03'])
rule('T07C', '기법 경고', '원본 색상표 덮어쓰기', 'colours/base.colours.darkest를 바꿈', S, '41종이 덮어씀, 그중 34종은 접미사 색상 파일도 가짐 → 덮어쓰기 불필요한 경우 많음. 옛 판 기반이면 burn·daze 등 줄 누락(병합 패치 발견)', '확인', 2, '병합 패치가 원본 줄 복원. 제작 때는 *.colours.darkest 접미사만 사용', ['T07', 'T03'])
rule('T04R', '기법 경고', 'info 없는 새 영웅 폴더', '새 영웅 폴더에 <영웅>.info.darkest가 없음', S, '기법 T04r. 게임에 영웅으로 안 나옴(스프라이트만). LLE duchess·lamia 등 실측', '확인', 0, '다른 모드의 부속 리소스인지 확인(정보 표시만)', ['T04r'])
rule('T06', '기법 경고', 'ID 재정의', '원본 id를 다른 파일에서 다시 정의', '카드 데이터', '기법 T06. 나중에 읽힌 정의가 이김', '확인', 1, '의도된 변경인지 표시. 다른 모드와 겹치면 C05', ['T06'])
rule('T19X', '기법 경고', '엔진이 모르는 값', '엔진 문자열 목록에 없는 필드·값 사용', BOTH, '기법 T19x. exe 문자열 목록 대조. 로그 EV-002 Member not found로 확인 가능', '추정', 1, '오타 후보 표시(BR crit_doet_apply_to_roll 34곳 등)', ['T19x'], ['EV-002'])
rule('T25', '기법 경고', '엔진이 합치는 부분 파일', 'scripts/raid_settings.json 등 엔진 key 병합 파일', S, '공식 DLC가 같은 경로에 자기 key만 담음 → 엔진이 key 단위로 합친다고 추정. 같은 key 승자 미확인', '추정', 0, '같은 key가 겹칠 때만 경고', ['T25'])
# R: references across enabled mods + original
rule('R01', '참조', '보장 이벤트가 없음', 'quest_type_event_guarantees의 event_id가 켜진 모드·원본 이벤트에 없음', BOTH, '12-21 64비트 로그: 병합 패치가 LLE 이벤트를 보장하는데 LLE가 꺼져 6건 "Invalid quest type event guarantee"', '확인', 2, '참조된 모드(예: LLE)를 켜거나, 그 모드 없이 만든 패치를 씀', ['T21'], ['EV-045'])
rule('R02', '참조', '장신구 세트 2개 미만', '세트에 속한 장신구가 2개 미만', BOTH, '엔진 검증 문자열', '확인', 1, '세트 장신구를 가진 모드가 꺼졌는지 확인', ['T15'], ['EV-153'])
rule('R03', '참조', '없는 기벽을 상호 배제', 'incompatible_quirks가 없는 기벽을 가리킴', BOTH, '12-21 로그 EV-122 20건', '확인', 1, '기벽 정의 모드를 켜거나 병합 패치에서 정리', ['T16'], ['EV-122'])
rule('R04', '참조', '기벽 상호 배제 비대칭', 'A가 B를 배제하는데 B는 A를 배제 안 함', BOTH, '12-21 로그 EV-121 44건', '확인', 0, '정보 표시(게임 동작에는 큰 영향 없음 추정)', ['T16'], ['EV-121'])
rule('R05', '참조', 'DLC 필요', '모드가 DLC 전용 id·경로를 참조(CC baron life_link 등)', '카드 데이터', '분류 결과: LLE·Nightmare DLC 의존 후보', '추정', 2, '필요 DLC 표시', ['T20'])
rule('R06', '참조', '다른 모드 필요', '폴더 주인 30% 규칙으로 다른 모드 의존 판정', '카드 데이터', '분류 규칙 보정 2', '확인', 2, '필요 모드 함께 켜기 안내', ['T21'])
rule('R07', '참조', '장신구의 잘못된 버프', '장신구 buffs가 없는 버프 id이거나 쓸 수 없는 버프', LG, '12-21 로그 새 패턴 63건 "Trinket X has invalid buff Y because …" (엔진 규칙 목록에 없음 → 후보 추가)', '확인', 1, '버프 정의 모드 확인')
# E: effect / skill validation
rule('E01', '효과·스킬', '모르는 필드', '엔진이 모르는 필드 이름', LG, '12-21 로그 EV-002 38건', '확인', 1, 'T19X와 같이 표시', ['T19x'], ['EV-002'])
rule('E02', '효과·스킬', '스트레스 효과 queue 없음', '.stress 값이 있는 효과에 .queue true 없음', BOTH, '12-21 로그 EV-140 12건(Vermintide Totem Stress Hand 등)', '확인', 2, '.queue true 추가(병합 패치/수정 패치)', [], ['EV-140'])
rule('E03', '효과·스킬', 'on_hit/on_miss 없음', '효과에 .on_hit과 .on_miss가 둘 다 없음', BOTH, '12-21 로그 EV-141 10건', '확인', 2, '.on_hit true 추가', [], ['EV-141'])
rule('E04', '효과·스킬', '다중 대상 스킬의 대상 무관 효과', '다중 대상 스킬에 대상 무관 효과 → 대상 수만큼 중복 적용', LG, '12-21 로그 EV-057 848건(가장 많음)', '확인', 0, '정보 표시(원본 게임에도 있는 경고)', [], ['EV-057'])
rule('E05', '효과·스킬', '훔치기 효과 대상', '훔치기 효과의 .target이 target이 아님', LG, '12-21 로그 새 패턴 4건 "is steal effect needs .target set to target" (엔진 규칙 목록에 없음 → 후보 추가)', '확인', 1, '.target target으로 수정')
rule('E06', '효과·스킬', '보호 스킬 self_target', '보호 스킬에 self_target_valid true', LG, '엔진 검증 문자열', '확인', 1, 'self_target_valid false', [], ['EV-063'])
rule('E07', '효과·스킬', '설명 문자열 없음', '버프 설명 번역 누락', LG, '12-21 로그 EV-215/217 8건', '확인', 0, '번역 기능에서 누락 문자열 추가', ['T09'], ['EV-215', 'EV-216', 'EV-217'])
# P: merge patch
rule('P01', '병합 패치', '패치가 병합 대상보다 아래', '병합 패치가 병합한 모드보다 아래에 있음', S, '병합 패치 규칙: 패치는 병합 대상보다 위(위가 이김)', '확인', 3, '패치를 맨 위로')
rule('P02', '병합 패치', '병합 대상 모드가 꺼짐', '패치가 병합한 모드가 켜져 있지 않음', BOTH, '12-21 로그: LLE 꺼진 실행에서 R01 6건 발생', '확인', 2, '병합 대상 모드를 모두 켜거나 패치를 다시 만듦')
rule('P03', '병합 패치', '원본 항목 누락(옛 판 기반)', '모드에 원본 항목이 빠져 있음(병합 패치가 복원함)', S, '병합 패치 발견: 색상 burn·daze 5줄, 대사 runaway·duelist 누락', '확인', 1, '병합 패치 사용(KEEP_BASE) 또는 모드 제작자에게 알림')
WHOLE = ['shared/trait/trait_library.json', 'shared/quirk/quirk_library.json', 'raid/camping/default.camping_skills.json', 'shared/rules.json', 'campaign/town_events/base.town_events.events.json', 'campaign/quest/quest.plot_quests.json', 'campaign/quest/quest.types.json', 'campaign/quest/number.quest.generation.json', 'campaign/town_events/town_events.quest_type_event_guarantees.json', 'colours/base.colours.darkest', 'campaign/heirloom_exchange/heirloom_exchange.json', 'campaign/estate/estate.json', 'campaign/town/buildings/abbey/abbey.building.json', 'campaign/town/buildings/tavern/tavern.building.json', 'campaign/roster/roster.json', 'campaign/town/stage_coach/stage_coach.json', 'scripts/statue_media_info.json', 'shared/trinket/base.entries.trinkets.json']
LOG_EXTRA = [{'id': 'LX-01', 'regex': r'Trinket (\S+) has invalid buff (\S+) because', '규칙': 'R07'},
             {'id': 'LX-02', 'regex': r'Effect:(.+?) is steal effect needs \.target set to target', '규칙': 'E05'},
             {'id': 'LX-03', 'regex': r'(?i)narration.*entry type', '규칙': None}]
out = {'schema': 'dd1.mod_manager_rules/1', '작성': '2026-12-21',
       '읽는 법': {'심각도': '0 정보, 1 주의, 2 경고, 3 심각(실행·로드 문제 가능)', '확인 수준': '확인 = 실측·로그·엔진 문자열로 확인, 추정 = 정황 근거, 미확인 = 가설',
                 '검사 방법': '정적(파일) = 켜진 모드 폴더만 읽음, 로그 = 게임 실행 후 app.log 대조, 카드 데이터 = 모드 분류 카드 재사용'},
       '순서 규칙': '나중에 읽힌 정의가 이김: 모드 목록 위 > 아래 > DLC > 원본. 같은 모드 안은 파일 이름 뒤쪽. 예외 O01(장신구 등급 중복은 먼저 읽힌 것).',
       '엔진 규칙 연결': {'파일': 'DD1_engine_validation_rules_v1.json', '개수': len(ev), '로그 대조': '각 EV의 log_regex로 app.log 줄을 규칙에 연결. 연결 규칙이 없는 EV는 엔진 규칙 id 그대로 표시'},
       '로그 추가 패턴': LOG_EXTRA, '공용 목록 파일': WHOLE, '규칙': R}
json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1)
import collections
print(len(R), collections.Counter(r['갈래'] for r in R))
