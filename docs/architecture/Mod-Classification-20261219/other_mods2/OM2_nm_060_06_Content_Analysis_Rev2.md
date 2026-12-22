# 농장 + (던전 모드) [nm_060] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 지역·콘텐츠 추가 / 지역 추가, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(노말 모드모음): 04_farm+, 파일 635개 50.1 MB(카드 자동 판정, 확인).
- 충돌(설치 표본 간): 몬스터 스킨 모드 (농장+) [nm_038] 중간(같은 경로 78); 퀘스트 화면 조정 [nm_013] 낮음(같은 경로 6); 선워드 (던전 모드) [nm_062] 낮음(같은 경로 2); Sunward Isles 낮음(같은 경로 2) 외 16개.

## 2. 몬스터

몬스터 정의(info·art)와 스킬을 넣거나 바꾼다(확인).
- 필수 수치(확인): 몬스터 스킬 선언 238개, 고유 스킬 80개, DD1에 없는 스킬 필드 0(없음), 새 계열(신규 폴더) 16개·원본 계열 파일 덮어쓰기 10개·원본 폴더에 변형 추가 1개, 디버프·버프 스킬 59개(출혈 17, 중독 30, 기절 17). 목록: `content_stats_v2.json`의 OM2_nm_060.monster_families.
- 계열(변형 수): chicken(3), miller(3), galaxy(1), vine_crops_corpse(1), corpse_farmmod(3), vine_crystals_corpse(1), pumpkin_mimic(1), vine_thorns_corpse(1), vine_crops_boss(6), vine_thorns_boss(6) 외(확인).
- DD1 원본 몬스터와 비교: 덮어쓴 원본 계열 cocoon, corpse_crystal, farmer, foreman, galaxy, miller, plowhorse, revenant(확인).

## 3. 지역·편성·퀘스트

던전 편성(mash)·퀘스트를 더하거나 바꾼다(확인).
- 필수 수치(확인): 주요 편성 farm: 편성 파일 6개, 주요 몬스터 farmer(495), chicken(198), vine_crystals_boss(179), foreman(153), scarecrow(147). 퀘스트 유형 3개, 플롯 퀘스트 8개, 편성에서 부르지만 정의가 없는 몬스터 id 0개. 목록: `content_stats_v2.json`의 OM2_nm_060.regions.
- DD1 대비 편성: 원본 지역 이름의 편성 파일 1곳(farm), 새 지역 0곳(확인: 경로 이름, 추정: 원본 편성 대체 여부는 파일 이름이 additional/conditional이면 추가).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 0, 효과 86개, 버프 50개, DD1에 없는 buff stat 7(hp_dot_bleed_amount_percent, hp_dot_poison_amount_percent, hp_heal_amount, ignore_guard, stealth, stress_dot_duration_received_percent)·rule 0(없음)·Effect 필드 1(cure_disease). 목록: `other_metrics_v2.json`의 OM2_nm_060.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 5. 아이템·장신구·기벽·질병

장신구·기벽·소모품을 더하거나 바꾼다(확인).
- 필수 수치(확인): 장신구 23개, 등급 6종(comet 14, trophy 4, uncommon 2, very_common 1, rare 1, very_rare 1), 세트 0개, 기벽 긍정 31·부정 17·질병 2, 새 소모품 2개 (quest_item, quest_item). 목록: `content_stats_v2.json`의 OM2_nm_060.trinkets.
- DD1 원본 대비: 원본 장신구 파일 덮어쓰기 여부는 카드의 덮어쓰기 목록으로 본다. 직업 전용 장신구 12개(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 218·덮어쓰기 2(그중 원본과 같은 사본 0), Spine 추가 104·덮어쓰기 1, 오디오 뱅크 2·오디오 연결 json 4, 영상 0, DLL 0, darkest 데이터 추가 121·덮어쓰기 31(같은 사본 0), json 데이터 추가 10·덮어쓰기 8, 현지화 13. 목록: `other_metrics_v2.json`의 OM2_nm_060.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 42개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 42개), 원본에 없는 새 경로 593개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
