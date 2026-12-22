# 핏빛 궁정 + (던전 모드) [nm_059] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 지역·콘텐츠 추가 / 몬스터·보스 추가, 형태 데이터, 모드 종류 추가 + 1 + 2 + 3, 출처 로컬 모음(노말 모드모음): 04_court+, 파일 391개 20.2 MB(카드 자동 판정, 확인).
- 1차 자동 판정은 '지도·편의·UI'였고 규칙 보정 2(세부 유형·의존 판정)로 바뀌었다(확인: `mod_cards_v3.json`의 보정 신호).
- 충돌(설치 표본 간): Pitch Black Dungeon 중간(같은 경로 32); 핏빛 저주 약화 [nm_014] 낮음(같은 경로 15); Lustiest Lair Expanded v1.8.7 낮음(같은 경로 14); 선워드 (던전 모드) [nm_062] 낮음(같은 경로 10) 외 59개.

## 2. 몬스터

몬스터 정의(info·art)와 스킬을 넣거나 바꾼다(확인).
- 필수 수치(확인): 몬스터 스킬 선언 106개, 고유 스킬 52개, DD1에 없는 스킬 필드 0(없음), 새 계열(신규 폴더) 4개·원본 계열 파일 덮어쓰기 7개·원본 폴더에 변형 추가 5개, 디버프·버프 스킬 65개(출혈 26, 중독 4, 기절 6). 목록: `content_stats_v2.json`의 OM2_nm_059.monster_families.
- 계열(변형 수): crocodile(5), baron(1), captain_tik(3), statue_head(1), tick(3), cattail(1), blood_fountain(3), fanatic(1), pyre_full(4), tick_zombie(3) 외(확인).
- DD1 원본 몬스터와 비교: 덮어쓴 원본 계열 baron, countess, curtain, pyre_empty, pyre_full, statue_head, tick_zombie(확인).

## 3. 지역·편성·퀘스트

던전 편성(mash)·퀘스트를 더하거나 바꾼다(확인).
- 필수 수치(확인): 주요 편성 warrens: 편성 파일 6개, 주요 몬스터 tick_zombie(102), sycophant(84), carrion_eater(63), pyre_empty(24), fanatic(24); weald: 편성 파일 6개, 주요 몬스터 tick_zombie(105), sycophant(75), chevalier(24), pyre_empty(24), fanatic(24); town: 편성 파일 1개, 주요 몬스터 fanatic(1), pyre_empty(1); cove: 편성 파일 6개, 주요 몬스터 tick_zombie(129), sycophant(75), fishman_harpoon(45), pyre_empty(24), fanatic(24). 퀘스트 유형 4개, 플롯 퀘스트 10개, 편성에서 부르지만 정의가 없는 몬스터 id 0개. 목록: `content_stats_v2.json`의 OM2_nm_059.regions.
- DD1 대비 편성: 원본 지역 이름의 편성 파일 6곳(warrens, weald, town, cove, crypts, courtyard), 새 지역 0곳(확인: 경로 이름, 추정: 원본 편성 대체 여부는 파일 이름이 additional/conditional이면 추가).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 0, 효과 59개, 버프 71개, DD1에 없는 buff stat 1(cure_bleed_received_chance)·rule 0(없음)·Effect 필드 1(individual_actor_rolls). 목록: `other_metrics_v2.json`의 OM2_nm_059.new_fields.
- Darkest.exe 목록에 없는 값(오타·무효 후보, 종류 3에서 뺌): individual_actor_rolls(확인).
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): effect 2(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 90·덮어쓰기 12(그중 원본과 같은 사본 1), Spine 추가 39·덮어쓰기 4, 오디오 뱅크 2·오디오 연결 json 3, 영상 0, DLL 0, darkest 데이터 추가 74·덮어쓰기 53(같은 사본 5), json 데이터 추가 6·덮어쓰기 15, 현지화 14. 목록: `other_metrics_v2.json`의 OM2_nm_059.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 93개(그중 원본과 바이트까지 같은 사본 10개, 실제로 바뀌는 것 83개), 원본에 없는 새 경로 298개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
