# DD1 오버홀 7종 모드 카드 (자동 판정, 2026-12-19)

기준: DD1 모드 분류 기준(Claude Doc) 7축. 판정 스크립트 `mod_classify.py`. 정적 분석이며 게임 실행 없음.
같은 id·같은 경로가 겹치면 게임 안 모드 목록에서 위에 있는 모드가 이긴다(GR-LAB F/G 실측). 같은 모드 안에서는 파일 이름 순서상 뒤 파일이 이긴다.

## 요약표

| 모드 | 모드 종류 | 형태 | 유형 | 콘텐츠 영역 | 의존성 | 출처 | 충돌(표본 간 최고) |
|---|---|---|---|---|---|---|---|
| BM01_LLE Lustiest Lair Expanded v1.8.7 | 추가 + 1 + 2 + 3 | 데이터 | 대형 오버홀 | 6 | Crimson Court(후보) | 로컬(mods) | 높음 |
| BM02_Sunward Sunward Isles | 추가 + 1 + 2 + 3 | 데이터 | 지역·콘텐츠 추가 | 5 | 없음 | Workshop(분석 당시) | 중간 |
| BM03_KCC Koala's Crusader Collection(KCC) | 추가 + 1 + 3 | 데이터 | 지역·콘텐츠 추가 | 6 | 없음 | Workshop(분석 당시) | 낮음 |
| BM04_BR Black Reliquary | 추가 + 1 + 2 + 3 | 데이터 | 대형 오버홀 | 6 | Crimson Court(후보), Color of Madness(후보) | 독립 실행형 | 해당 없음(독립 실행형) |
| BM05_PBD Pitch Black Dungeon | 추가 + 1 + 3 | 데이터 | 대형 오버홀 | 6 | 없음 | Workshop(분석 당시) | 높음 |
| BM06_Nightmare The Nightmare | 추가 + 1 + 2 + 3 | 데이터 | 밸런스·난이도 | 5 | Crimson Court(후보) | Workshop(분석 당시) | 높음 |
| BM07_Vermintide Vermintide | 추가 + 1 + 3 | 데이터 | 지역·콘텐츠 추가 | 6 | 없음 | Workshop(분석 당시) | 중간 |

## 모드 카드

### BM01_LLE Lustiest Lair Expanded v1.8.7

- **기본**: 출처 로컬(mods), 파일 5,960개, 1120.1 MB
- **모드 종류**: 추가 + 1 + 2 + 3 (추가 파일 4,234, 덮어쓰기 파일 1,726, ID 재정의 {'effect': 1}, 원본 미사용 엔진 값 {'new_buff_stat_types': 7, 'new_effect_fields': 1, 'new_monster_skill_fields': 4})
- **형태/유형**: 데이터 / 대형 오버홀. 근거: {'의미 있는 콘텐츠 영역(파일 10개 이상)': ['영웅', '몬스터·스킬', '지역·편성·퀘스트', '전투 체계', '아이템', '마을'], '새 영웅': 1, '원본 영웅 info 덮어쓰기': 18, 'rules.json 덮어쓰기': True, '새 몬스터 계열': 95, '콘텐츠 파일 중 덮어쓰기 비율': 0.29}
- **영향 영역(추가/덮어쓰기)**: 규칙 0/1, 기타 48/43, 리소스 319/106, 마을 32/110, 몬스터·스킬 2728/144, 아이템 28/2, 영웅 948/1241, 전투 체계 11/0, 지역·편성·퀘스트 89/72, 현지화 31/7
- **몬스터 폴더**: 새 계열 95, 원본 파일 덮어쓰기 26, 원본 폴더에 변형만 추가 2
- **영웅 폴더**: 새 영웅 dollmaid(info 없는 새 폴더 duchess, lamia, omenseeker, vh_oni) / 원본 info 덮어쓰기 18개 / 원본 폴더에 파일만 추가 0개
- **요약 수치**: 몬스터 폴더 114, 고유 몬스터 스킬 422, effect 729, buff 285, 기벽 224(질병 47), 고유 상태(actor_dot) 3
- **의존성**: DDModLoader 없음, DLC 참조 후보 [['Crimson Court:baron', 6]]
- **덮어쓴 주요 원본 파일**: dlc/445700_musketeer/heroes/musketeer/musketeer.info.darkest, dlc/580100_crimson_court/features/flagellant/heroes/flagellant/flagellant.info.darkest, dlc/702540_shieldbreaker/heroes/shieldbreaker/shieldbreaker.info.darkest, heroes/abomination/abomination.info.darkest, heroes/antiquarian/antiquarian.info.darkest, heroes/arbalest/arbalest.info.darkest, heroes/bounty_hunter/bounty_hunter.info.darkest, heroes/crusader/crusader.info.darkest, heroes/grave_robber/grave_robber.info.darkest, heroes/hellion/hellion.info.darkest …
- **참고**: localization 폴더의 실행 도구 부속 DLL 5개는 DLL 모드가 아니다.
- **참고**: 모드 안 dlc/ 경로 파일 16개(게임이 적용하는지 미확인).

### BM02_Sunward Sunward Isles

- **기본**: 출처 Workshop(분석 당시), 파일 1,161개, 130.2 MB
- **모드 종류**: 추가 + 1 + 2 + 3 (추가 파일 1,128, 덮어쓰기 파일 33, ID 재정의 {'buff': 1, 'effect': 1}, 원본 미사용 엔진 값 {'new_buff_stat_types': 8, 'new_buff_rule_types': 2, 'new_effect_fields': 1, 'new_monster_skill_fields': 2})
- **형태/유형**: 데이터 / 지역·콘텐츠 추가. 근거: {'의미 있는 콘텐츠 영역(파일 10개 이상)': ['몬스터·스킬', '지역·편성·퀘스트', '전투 체계', '아이템', '마을'], '새 영웅': 0, '원본 영웅 info 덮어쓰기': 0, 'rules.json 덮어쓰기': False, '새 몬스터 계열': 19, '콘텐츠 파일 중 덮어쓰기 비율': 0.023}
- **영향 영역(추가/덮어쓰기)**: 기타 12/4, 리소스 190/8, 마을 32/5, 몬스터·스킬 773/15, 아이템 21/0, 전투 체계 10/0, 지역·편성·퀘스트 72/1, 현지화 18/0
- **몬스터 폴더**: 새 계열 19, 원본 파일 덮어쓰기 5, 원본 폴더에 변형만 추가 0
- **영웅 폴더**: 새 영웅 없음(info 없는 새 폴더 없음) / 원본 info 덮어쓰기 0개 / 원본 폴더에 파일만 추가 0개
- **요약 수치**: 몬스터 폴더 19, 고유 몬스터 스킬 81, effect 321, buff 364, 기벽 70(질병 18), 고유 상태(actor_dot) 8
- **의존성**: DDModLoader 없음, DLC 참조 후보 없음
- **덮어쓴 주요 원본 파일**: 없음

### BM03_KCC Koala's Crusader Collection(KCC)

- **기본**: 출처 Workshop(분석 당시), 파일 971개, 60.8 MB
- **모드 종류**: 추가 + 1 + 3 (추가 파일 942, 덮어쓰기 파일 29, ID 재정의 없음, 원본 미사용 엔진 값 {'new_buff_stat_types': 6, 'new_effect_fields': 1, 'new_monster_skill_fields': 6})
- **형태/유형**: 데이터 / 지역·콘텐츠 추가. 근거: {'의미 있는 콘텐츠 영역(파일 10개 이상)': ['몬스터·스킬', '지역·편성·퀘스트', '마을'], '새 영웅': 0, '원본 영웅 info 덮어쓰기': 0, 'rules.json 덮어쓰기': False, '새 몬스터 계열': 20, '콘텐츠 파일 중 덮어쓰기 비율': 0.007}
- **영향 영역(추가/덮어쓰기)**: 기타 16/4, 리소스 39/19, 마을 11/3, 몬스터·스킬 764/3, 아이템 7/0, 영웅 9/0, 전투 체계 6/0, 지역·편성·퀘스트 70/0, 현지화 20/0
- **몬스터 폴더**: 새 계열 20, 원본 파일 덮어쓰기 1, 원본 폴더에 변형만 추가 0
- **영웅 폴더**: 새 영웅 없음(info 없는 새 폴더 없음) / 원본 info 덮어쓰기 0개 / 원본 폴더에 파일만 추가 3개
- **요약 수치**: 몬스터 폴더 20, 고유 몬스터 스킬 106, effect 334, buff 260, 기벽 15(질병 8), 고유 상태(actor_dot) 6
- **의존성**: DDModLoader 없음, DLC 참조 후보 없음
- **덮어쓴 주요 원본 파일**: 없음

### BM04_BR Black Reliquary

- **기본**: 출처 독립 실행형, 파일 15,031개, 1664.8 MB
- **모드 종류**: 추가 + 1 + 2 + 3 (추가 파일 9,362, 덮어쓰기 파일 5,669, ID 재정의 {'effect': 21, 'quirk': 87}, 원본 미사용 엔진 값 {'new_buff_stat_types': 38, 'new_buff_rule_types': 8, 'new_effect_fields': 9, 'new_monster_skill_fields': 14})
- **형태/유형**: 데이터 / 대형 오버홀. 근거: {'의미 있는 콘텐츠 영역(파일 10개 이상)': ['영웅', '몬스터·스킬', '지역·편성·퀘스트', '전투 체계', '아이템', '마을'], '새 영웅': 2, '원본 영웅 info 덮어쓰기': 18, 'rules.json 덮어쓰기': True, '새 몬스터 계열': 150, '콘텐츠 파일 중 덮어쓰기 비율': 0.319}
- **영향 영역(추가/덮어쓰기)**: 규칙 0/1, 기타 1238/550, 리소스 736/1639, 마을 93/389, 몬스터·스킬 5544/288, 아이템 32/16, 영웅 1574/2377, 전투 체계 40/16, 지역·편성·퀘스트 93/376, 현지화 12/17
- **몬스터 폴더**: 새 계열 150, 원본 파일 덮어쓰기 10, 원본 폴더에 변형만 추가 0
- **영웅 폴더**: 새 영웅 dredge, judicator(info 없는 새 폴더 없음) / 원본 info 덮어쓰기 18개 / 원본 폴더에 파일만 추가 0개
- **요약 수치**: 몬스터 폴더 132, 고유 몬스터 스킬 632, effect 7075, buff 9288, 기벽 408(질병 171), 고유 상태(actor_dot) 26
- **의존성**: DDModLoader 없음, DLC 참조 후보 [['Crimson Court:curtain', 26], ['Color of Madness:sprout', 17], ['Color of Madness:farmer', 11], ['Color of Madness:miller', 10], ['Crimson Court:pyre_empty', 9], ['Crimson Court:pyre_full', 9], ['Crimson Court:statue_shield', 9], ['Color of Madness:foreman', 9]]
- **덮어쓴 주요 원본 파일**: effects/base.effects.darkest, heroes/abomination/abomination.info.darkest, heroes/antiquarian/antiquarian.info.darkest, heroes/arbalest/arbalest.info.darkest, heroes/bounty_hunter/bounty_hunter.info.darkest, heroes/crusader/crusader.info.darkest, heroes/flagellant/flagellant.info.darkest, heroes/grave_robber/grave_robber.info.darkest, heroes/hellion/hellion.info.darkest, heroes/highwayman/highwayman.info.darkest …
- **내장 모드**: br_fasterscouting, br_fasterwalking, br_hexer, br_philo, br_thrall, br_veiled, br_visual_intensity

### BM05_PBD Pitch Black Dungeon

- **기본**: 출처 Workshop(분석 당시), 파일 5,686개, 152.8 MB
- **모드 종류**: 추가 + 1 + 3 (추가 파일 4,631, 덮어쓰기 파일 1,055, ID 재정의 없음, 원본 미사용 엔진 값 {'new_buff_stat_types': 1, 'new_buff_rule_types': 1, 'new_monster_skill_fields': 1})
- **형태/유형**: 데이터 / 대형 오버홀. 근거: {'의미 있는 콘텐츠 영역(파일 10개 이상)': ['영웅', '몬스터·스킬', '지역·편성·퀘스트', '아이템', '마을'], '새 영웅': 0, '원본 영웅 info 덮어쓰기': 15, 'rules.json 덮어쓰기': True, '새 몬스터 계열': 17, '콘텐츠 파일 중 덮어쓰기 비율': 0.189}
- **영향 영역(추가/덮어쓰기)**: 규칙 0/1, 기타 3/64, 리소스 481/22, 마을 395/77, 몬스터·스킬 3701/747, 아이템 2/18, 영웅 0/36, 전투 체계 0/5, 지역·편성·퀘스트 10/74, 현지화 39/11
- **몬스터 폴더**: 새 계열 17, 원본 파일 덮어쓰기 101, 원본 폴더에 변형만 추가 0
- **영웅 폴더**: 새 영웅 없음(info 없는 새 폴더 없음) / 원본 info 덮어쓰기 15개 / 원본 폴더에 파일만 추가 0개
- **요약 수치**: 몬스터 폴더 106, 고유 몬스터 스킬 426, effect 2678, buff 3265, 기벽 191(질병 32), 고유 상태(actor_dot) 0
- **의존성**: DDModLoader 없음, DLC 참조 후보 없음
- **덮어쓴 주요 원본 파일**: effects/base.effects.darkest, heroes/abomination/abomination.info.darkest, heroes/antiquarian/antiquarian.info.darkest, heroes/arbalest/arbalest.info.darkest, heroes/bounty_hunter/bounty_hunter.info.darkest, heroes/crusader/crusader.info.darkest, heroes/grave_robber/grave_robber.info.darkest, heroes/hellion/hellion.info.darkest, heroes/highwayman/highwayman.info.darkest, heroes/houndmaster/houndmaster.info.darkest …

### BM06_Nightmare The Nightmare

- **기본**: 출처 Workshop(분석 당시), 파일 608개, 33.8 MB
- **모드 종류**: 추가 + 1 + 2 + 3 (추가 파일 578, 덮어쓰기 파일 30, ID 재정의 {'buff': 39}, 원본 미사용 엔진 값 {'new_buff_stat_types': 4, 'new_effect_fields': 1})
- **형태/유형**: 데이터 / 밸런스·난이도. 근거: {'의미 있는 콘텐츠 영역(파일 10개 이상)': ['몬스터·스킬', '지역·편성·퀘스트'], '새 영웅': 0, '원본 영웅 info 덮어쓰기': 0, 'rules.json 덮어쓰기': False, '새 몬스터 계열': 0, '콘텐츠 파일 중 덮어쓰기 비율': 0.065}
- **영향 영역(추가/덮어쓰기)**: 기타 4/1, 리소스 183/2, 마을 5/0, 몬스터·스킬 277/9, 아이템 9/0, 전투 체계 8/0, 지역·편성·퀘스트 75/17, 현지화 17/1
- **몬스터 폴더**: 새 계열 0, 원본 파일 덮어쓰기 1, 원본 폴더에 변형만 추가 84
- **영웅 폴더**: 새 영웅 없음(info 없는 새 폴더 없음) / 원본 info 덮어쓰기 0개 / 원본 폴더에 파일만 추가 0개
- **요약 수치**: 몬스터 폴더 81, 고유 몬스터 스킬 219, effect 839, buff 2132, 기벽 0(질병 0), 고유 상태(actor_dot) 0
- **의존성**: DDModLoader 없음, DLC 참조 후보 [['Crimson Court:baron', 14]]
- **덮어쓴 주요 원본 파일**: monsters/skeleton_bearer/skeleton_bearer_A/skeleton_bearer_A.info.darkest, monsters/skeleton_bearer/skeleton_bearer_B/skeleton_bearer_B.info.darkest, monsters/skeleton_bearer/skeleton_bearer_C/skeleton_bearer_C.info.darkest

### BM07_Vermintide Vermintide

- **기본**: 출처 Workshop(분석 당시), 파일 1,820개, 123.1 MB
- **모드 종류**: 추가 + 1 + 3 (추가 파일 1,794, 덮어쓰기 파일 26, ID 재정의 없음, 원본 미사용 엔진 값 {'new_buff_stat_types': 17, 'new_buff_rule_types': 2, 'new_effect_fields': 2, 'new_monster_skill_fields': 14})
- **형태/유형**: 데이터 / 지역·콘텐츠 추가. 근거: {'의미 있는 콘텐츠 영역(파일 10개 이상)': ['영웅', '몬스터·스킬', '지역·편성·퀘스트', '아이템', '마을'], '새 영웅': 0, '원본 영웅 info 덮어쓰기': 0, 'rules.json 덮어쓰기': False, '새 몬스터 계열': 43, '콘텐츠 파일 중 덮어쓰기 비율': 0.007}
- **영향 영역(추가/덮어쓰기)**: 기타 31/2, 리소스 243/13, 마을 36/11, 몬스터·스킬 1238/0, 아이템 16/0, 영웅 54/0, 전투 체계 5/0, 지역·편성·퀘스트 145/0, 현지화 26/0
- **몬스터 폴더**: 새 계열 43, 원본 파일 덮어쓰기 0, 원본 폴더에 변형만 추가 1
- **영웅 폴더**: 새 영웅 없음(info 없는 새 폴더 없음) / 원본 info 덮어쓰기 0개 / 원본 폴더에 파일만 추가 18개
- **요약 수치**: 몬스터 폴더 38, 고유 몬스터 스킬 191, effect 665, buff 395, 기벽 48(질병 11), 고유 상태(actor_dot) 7
- **의존성**: DDModLoader 없음, DLC 참조 후보 없음
- **덮어쓴 주요 원본 파일**: 없음

## 모드 간 충돌표(설치 표본 6종, BR 제외)

| 쌍 | 등급 | 같은 경로 파일 | 같은 id(buff/effect/기벽/장신구) · 함께 건드린 몬스터/영웅 폴더(참고) | 통째로 바뀌는 파일 겹침 |
|---|---|---|---|---|
| BM01_LLE ↔ BM02_Sunward | 낮음 | 11 | 1/0/0/0 · 3/0 | 없음 |
| BM01_LLE ↔ BM03_KCC | 낮음 | 17 | 0/0/0/0 · 0/3 | 없음 |
| BM01_LLE ↔ BM05_PBD | 높음 | 239 | 1/0/170/0 · 26/15 | raid/camping/default.camping_skills.json, shared/quirk/quirk_library.json, shared/rules.json |
| BM01_LLE ↔ BM06_Nightmare | 낮음 | 7 | 0/0/0/0 · 26/0 | 없음 |
| BM01_LLE ↔ BM07_Vermintide | 중간 | 20 | 0/0/0/0 · 0/18 | 없음 |
| BM02_Sunward ↔ BM03_KCC | 낮음 | 10 | 0/0/0/0 · 0/0 | 없음 |
| BM02_Sunward ↔ BM05_PBD | 중간 | 26 | 1/1/0/0 · 5/0 | 없음 |
| BM02_Sunward ↔ BM06_Nightmare | 낮음 | 1 | 0/0/0/0 · 3/0 | 없음 |
| BM02_Sunward ↔ BM07_Vermintide | 낮음 | 6 | 0/0/0/0 · 0/0 | 없음 |
| BM03_KCC ↔ BM05_PBD | 낮음 | 7 | 0/0/0/0 · 1/3 | 없음 |
| BM03_KCC ↔ BM06_Nightmare | 없음 | 0 | 0/0/0/0 · 1/0 | 없음 |
| BM03_KCC ↔ BM07_Vermintide | 낮음 | 6 | 0/0/0/0 · 0/3 | 없음 |
| BM05_PBD ↔ BM06_Nightmare | 높음 | 269 | 1221/6/0/80 · 78/0 | 없음 |
| BM05_PBD ↔ BM07_Vermintide | 낮음 | 11 | 0/0/0/2 · 1/15 | 없음 |
| BM06_Nightmare ↔ BM07_Vermintide | 없음 | 0 | 0/0/0/0 · 0/0 | 없음 |

등급 규칙: 통째로 바뀌는 파일(rules.json, quirk_library.json, trait_library, base.buffs, base.effects, camping_skills)이 겹치거나 같은 경로 파일+같은 id 합계 200 이상 → 높음, 20 이상 → 중간, 1 이상 → 낮음.

## 한계

- 파일 목록은 각 BM 분석 당시(2026-12-08~09) 인벤토리, LLE는 BM01 인벤토리, BR은 2026-12-19 설치본이다.
- DLC 참조는 DLC 폴더에만 있는 몬스터·영웅 id 이름을 모드 텍스트에서 찾은 후보다. 이 PC의 DD1은 일부 DLC 몬스터 사본이 본체 monsters/에도 있어, DLC 폴더와 같은 경로의 본체 파일은 DLC 출처로 보고 판정했다.
- 같은 id 겹침에는 두 모드가 원본 id를 그대로 다시 실은 경우도 포함된다(값이 같아도 셈).
- 다른 모드 의존(정의 없는 id 참조)은 아직 판정하지 않았다.
