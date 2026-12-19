# 저택 (던전 모드) [nm_061] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 지역·콘텐츠 추가 / 지역 추가, 형태 데이터, 모드 종류 추가 + 1 + 2 + 3, 출처 로컬 모음(노말 모드모음): 04_manor, 파일 841개 114.3 MB(카드 자동 판정, 확인).
- 충돌(설치 표본 간): 몬스터 스킨 모드 (저택) [nm_039] 높음(같은 경로 657); Pitch Black Dungeon 낮음(같은 경로 11); 몬스터 스킨 모드 [nm_036] 낮음(같은 경로 9); 보스 원정 반복 [nm_030] 낮음(같은 경로 8) 외 50개.

## 2. 몬스터

몬스터 정의(info·art)와 스킬을 넣거나 바꾼다(확인).
- 필수 수치(확인): 몬스터 스킬 선언 243개, 고유 스킬 93개, DD1에 없는 스킬 필드 0(없음), 새 계열(신규 폴더) 14개·원본 계열 파일 덮어쓰기 1개·원본 폴더에 변형 추가 11개, 디버프·버프 스킬 139개(출혈 31, 중독 21, 기절 17). 목록: `content_stats_v2.json`의 OM2_nm_061.monster_families.
- 계열(변형 수): cultist_harpy(3), cultist_watcher(3), cultist_shrouded(3), cultist_cardinal(3), manor_bgm_hallway(1), cultist_gunner(3), cultist_archpriest(3), errant_flesh_bat(3), cultist_warlord(3), cyst(3) 외(확인).
- DD1 원본 몬스터와 비교: 덮어쓴 원본 계열 cultist_brawler(확인).

## 3. 지역·편성·퀘스트

던전 편성(mash)·퀘스트를 더하거나 바꾼다(확인).
- 필수 수치(확인): 주요 편성 manor: 편성 파일 12개, 주요 몬스터 cultist_brawler(468), cultist_harpy(378), errant_flesh_bat(372), cultist_warlord(342), cultist_shrouded(318). 퀘스트 유형 1개, 플롯 퀘스트 8개, 편성에서 부르지만 정의가 없는 몬스터 id 0개. 목록: `content_stats_v2.json`의 OM2_nm_061.regions.
- DD1 대비 편성: 원본 지역 이름의 편성 파일 0곳(없음), 새 지역 1곳(확인: 경로 이름, 추정: 원본 편성 대체 여부는 파일 이름이 additional/conditional이면 추가).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 0, 효과 351개, 버프 257개, DD1에 없는 buff stat 8(hp_dot_bleed_amount_percent, hp_dot_bleed_duration_percent, hp_dot_bleed_duration_received_percent, hp_dot_poison_amount_percent, hp_dot_poison_amount_received_percent, hp_heal_amount)·rule 2(stress_below, target_hpbelow)·Effect 필드 3(daze, duration_type, is_knowledgeable). 목록: `other_metrics_v2.json`의 OM2_nm_061.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): buff 1(확인).

## 5. 아이템·장신구·기벽·질병

장신구·기벽·소모품을 더하거나 바꾼다(확인).
- 필수 수치(확인): 장신구 10개, 등급 1종(manor 10), 세트 1개, 기벽 긍정 8·부정 1·질병 0, 새 소모품 25개 (supply, supply, supply, supply, supply). 목록: `content_stats_v2.json`의 OM2_nm_061.trinkets.
- DD1 원본 대비: 원본 장신구 파일 덮어쓰기 여부는 카드의 덮어쓰기 목록으로 본다. 직업 전용 장신구 0개(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 334·덮어쓰기 4(그중 원본과 같은 사본 3), Spine 추가 156·덮어쓰기 0, 오디오 뱅크 3·오디오 연결 json 5, 영상 0, DLL 0, darkest 데이터 추가 152·덮어쓰기 12(같은 사본 8), json 데이터 추가 16·덮어쓰기 0, 현지화 2. 목록: `other_metrics_v2.json`의 OM2_nm_061.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 14개(그중 원본과 바이트까지 같은 사본 9개, 실제로 바뀌는 것 5개), 원본에 없는 새 경로 827개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
