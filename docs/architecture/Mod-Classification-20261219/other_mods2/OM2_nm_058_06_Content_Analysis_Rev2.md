# 도살자의 서커스 (던전 모드) [nm_058] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 지역·콘텐츠 추가 / 지역 추가, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(노말 모드모음): 04_circus, 파일 1383개 107.0 MB(카드 자동 판정, 확인).
- 충돌(설치 표본 간): 몬스터 스킨 모드 (서커스 던전) [nm_037] 높음(같은 경로 1161); Pitch Black Dungeon 높음(같은 경로 778); 수정체 전령관 (영웅 모드) [nm_074] 낮음(같은 경로 13); 선워드 (던전 모드) [nm_062] 낮음(같은 경로 13) 외 60개.

## 2. 몬스터

몬스터 정의(info·art)와 스킬을 넣거나 바꾼다(확인).
- 필수 수치(확인): 몬스터 스킬 선언 395개, 고유 스킬 79개, DD1에 없는 스킬 필드 4(ignore_guard, is_continue_turn, is_stall_invalidating, per_battle_limit), 새 계열(신규 폴더) 18개·원본 계열 파일 덮어쓰기 0개·원본 폴더에 변형 추가 1개, 디버프·버프 스킬 108개(출혈 53, 중독 17, 기절 20). 목록: `content_stats_v2.json`의 OM2_nm_058.monster_families.
- 계열(변형 수): shieldbreaker(5), antiquarian(5), occultist(5), plague_doctor(5), leper(5), abomination(5), bounty_hunter(5), highwayman(5), grave_robber(5), flagellant(5) 외(확인).
- DD1 원본 몬스터와 비교: 덮어쓴 원본 계열 없음(확인).

## 3. 지역·편성·퀘스트

던전 편성(mash)·퀘스트를 더하거나 바꾼다(확인).
- 필수 수치(확인): 주요 편성 circus: 편성 파일 4개, 주요 몬스터 houndmaster(21), vestal(21), man_at_arms(20), bounty_hunter(17), highwayman(17). 퀘스트 유형 0개, 플롯 퀘스트 5개, 편성에서 부르지만 정의가 없는 몬스터 id 0개. 목록: `content_stats_v2.json`의 OM2_nm_058.regions.
- DD1 대비 편성: 원본 지역 이름의 편성 파일 0곳(없음), 새 지역 1곳(확인: 경로 이름, 추정: 원본 편성 대체 여부는 파일 이름이 additional/conditional이면 추가).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 0, 효과 76개, 버프 405개, DD1에 없는 buff stat 4(heartattack_stress_heal_percent, hp_heal_amount, ignore_guard, stress_dot_duration_received_percent)·rule 3(activated_first, activated_last, target_hpbelow)·Effect 필드 1(daze). 목록: `other_metrics_v2.json`의 OM2_nm_058.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 5. 아이템·장신구·기벽·질병

장신구·기벽·소모품을 더하거나 바꾼다(확인).
- 필수 수치(확인): 장신구 103개, 등급 8종(circus_apprentice_class 18, circus_veteran_class 18, circus_champion_class 18, circus_ringmaster_class 12, circus_darkest_class 12, circus_apprentice_noclass 9), 세트 0개, 기벽 긍정 0·부정 0·질병 0, 새 소모품 0개. 목록: `content_stats_v2.json`의 OM2_nm_058.trinkets.
- DD1 원본 대비: 원본 장신구 파일 덮어쓰기 여부는 카드의 덮어쓰기 목록으로 본다. 직업 전용 장신구 78개(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 470·덮어쓰기 9(그중 원본과 같은 사본 6), Spine 추가 327·덮어쓰기 1, 오디오 뱅크 3·오디오 연결 json 3, 영상 0, DLL 0, darkest 데이터 추가 191·덮어쓰기 6(같은 사본 5), json 데이터 추가 14·덮어쓰기 1, 현지화 2. 목록: `other_metrics_v2.json`의 OM2_nm_058.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 16개(그중 원본과 바이트까지 같은 사본 9개, 실제로 바뀌는 것 7개), 원본에 없는 새 경로 1367개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
