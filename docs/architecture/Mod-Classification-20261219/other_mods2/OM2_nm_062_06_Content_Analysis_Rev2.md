# 선워드 (던전 모드) [nm_062] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 지역·콘텐츠 추가 / 지역 추가, 형태 데이터, 모드 종류 추가 + 1 + 2 + 3, 출처 로컬 모음(노말 모드모음): 04_sunward Isle, 파일 1172개 136.8 MB(카드 자동 판정, 확인).
- BM02 Sunward Isles와 같은 모드의 다른 판이다(확인: 폴더 겹침). nm_056 선워드 재조정, nm_063 NKCC, nm_064 라이쥬, nm_040 선워드 스킨이 이 모드를 전제로 한다(추정: 폴더 사용).
- 같은 모드의 다른 판으로 보이는 표본: Sunward Isles(확인: 폴더 80% 이상 겹침).
- 충돌(설치 표본 간): Sunward Isles 높음(같은 경로 1161, 통째 겹침 shared/quirk/east_town.quirk_library.json, shared/quirk/olden_mod.quirk_library.json); 몬스터 스킨 모드 (선워드) [nm_040] 높음(같은 경로 272); 선워드 재조정 [nm_056] 높음(같은 경로 50, 통째 겹침 shared/quirk/east_town.quirk_library.json, shared/quirk/olden_mod.quirk_library.json); Pitch Black Dungeon 중간(같은 경로 27) 외 80개.

## 2. 몬스터

몬스터 정의(info·art)와 스킬을 넣거나 바꾼다(확인).
- 필수 수치(확인): 몬스터 스킬 선언 212개, 고유 스킬 81개, DD1에 없는 스킬 필드 2(can_crit_heal, per_battle_limit), 새 계열(신규 폴더) 19개·원본 계열 파일 덮어쓰기 5개·원본 폴더에 변형 추가 0개, 디버프·버프 스킬 68개(출혈 26, 중독 16, 기절 22). 목록: `content_stats_v2.json`의 OM2_nm_062.monster_families.
- 계열(변형 수): shambler(3), collector(3), dorotabo_burrowed(3), skeleton_common(3), kappa(3), bozu(1), onamazu(1), stone_lioness(1), maggot(3), tsuchigumo(3) 외(확인).
- DD1 원본 몬스터와 비교: 덮어쓴 원본 계열 collector, maggot, shambler, skeleton_common, spider_spitter(확인).

## 3. 지역·편성·퀘스트

던전 편성(mash)·퀘스트를 더하거나 바꾼다(확인).
- 필수 수치(확인): 주요 편성 ship: 편성 파일 14개, 주요 몬스터 oni(736), kappa(689), yurei(619), heike_crab(615), shorogoro(609). 퀘스트 유형 4개, 플롯 퀘스트 5개, 편성에서 부르지만 정의가 없는 몬스터 id 2개 (onamazu_B, onamazu_C). 목록: `content_stats_v2.json`의 OM2_nm_062.regions.
- DD1 대비 편성: 원본 지역 이름의 편성 파일 0곳(없음), 새 지역 1곳(확인: 경로 이름, 추정: 원본 편성 대체 여부는 파일 이름이 additional/conditional이면 추가).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 8 (bloodied1, bloodied2, bloodied3, eyestick), 효과 321개, 버프 364개, DD1에 없는 buff stat 8(guard_duration_received_percent, hp_dot_bleed_amount_percent, hp_dot_bleed_amount_received_percent, hp_dot_poison_amount_percent, hp_dot_poison_amount_received_percent, hp_heal_amount)·rule 2(target_hpabove, target_hpbelow)·Effect 필드 1(cure_disease). 목록: `other_metrics_v2.json`의 OM2_nm_062.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): buff 1, effect 1(확인).

## 5. 아이템·장신구·기벽·질병

장신구·기벽·소모품을 더하거나 바꾼다(확인).
- 필수 수치(확인): 장신구 43개, 등급 9종(sakura 20, rare 4, trophy 4, uncommon 4, very_common 3, ancestral 3), 세트 1개, 기벽 긍정 31·부정 21·질병 18, 새 소모품 16개 (estate, estate, estate, estate, estate). 목록: `content_stats_v2.json`의 OM2_nm_062.trinkets.
- DD1 원본 대비: 원본 장신구 파일 덮어쓰기 여부는 카드의 덮어쓰기 목록으로 본다. 직업 전용 장신구 18개(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 445·덮어쓰기 15(그중 원본과 같은 사본 11), Spine 추가 242·덮어쓰기 0, 오디오 뱅크 4·오디오 연결 json 3, 영상 0, DLL 0, darkest 데이터 추가 132·덮어쓰기 21(같은 사본 5), json 데이터 추가 34·덮어쓰기 3, 현지화 16. 목록: `other_metrics_v2.json`의 OM2_nm_062.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 40개(그중 원본과 바이트까지 같은 사본 14개, 실제로 바뀌는 것 26개), 원본에 없는 새 경로 1132개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
