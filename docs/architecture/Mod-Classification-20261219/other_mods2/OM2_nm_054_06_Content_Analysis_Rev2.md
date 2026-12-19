# 검은 성물 (던전 모드) [nm_054] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 지역·콘텐츠 추가 / 지역 추가, 형태 데이터, 모드 종류 추가 + 1 + 2 + 3, 출처 로컬 모음(노말 모드모음): 04_03_Black Reliquary, 파일 4313개 875.3 MB(카드 자동 판정, 확인).
- Black Reliquary의 DD1 모드판(던전 모드)이다. 독립 실행형 BR(BM04)과 같은 계열이지만 DD1 mods 폴더용이라 비교 대상으로 따로 둔다(추정: 이름·몬스터 89계열 겹침).
- 충돌(설치 표본 간): 퀘스트 화면 조정 [nm_013] 중간(같은 경로 64); 준설자 (영웅 모드) [nm_075] 중간(같은 경로 27); 몬스터 스킨 모드 [nm_036] 중간(같은 경로 27); Lustiest Lair: Expanded UI Overhaul 중간(같은 경로 20) 외 67개.

## 2. 몬스터

몬스터 정의(info·art)와 스킬을 넣거나 바꾼다(확인).
- 필수 수치(확인): 몬스터 스킬 선언 1404개, 고유 스킬 406개, DD1에 없는 스킬 필드 13(beast1_effects, beast3_effects, beast3_mode1_effects, beast5_effects, effec, human1_mode2_effects, human1_mode3_effects, human3_mode2_effects, human3_mode3_effects, human5_mode1_effects, human5_mode2_effects, human5_mode3_effects, ignore_guard), 새 계열(신규 폴더) 89개·원본 계열 파일 덮어쓰기 1개·원본 폴더에 변형 추가 0개, 디버프·버프 스킬 796개(출혈 171, 중독 89, 기절 59). 목록: `content_stats_v2.json`의 OM2_nm_054.monster_families.
- 계열(변형 수): levantine_commander(6), BR_corpse_larger(4), wildlander_raptor(2), kvarotz_grunt(3), trog_cultivator(3), BR_corpse_large(4), kvarotz_mekhrub(7), horned_toad(3), lost_cleric(3), kvarotz_tathuth(3) 외(확인).
- DD1 원본 몬스터와 비교: 덮어쓴 원본 계열 ghoul(확인).

## 3. 지역·편성·퀘스트

던전 편성(mash)·퀘스트를 더하거나 바꾼다(확인).
- 필수 수치(확인): 주요 편성 wildland: 편성 파일 7개, 주요 몬스터 wildlander_reaver(5283), wildlander_dogpack(3136), wildlander_harrier(3056), wildlander_scav(2877), wildlander_hellion(2491); warrens: 편성 파일 3개, 주요 몬스터 ghoul_painweaver(1086), ghoul(320), ghoul_spellblighter(318), ghoul_miser(190), ghoul_mother(4); weald: 편성 파일 3개, 주요 몬스터 ghoul_painweaver(1086), ghoul(320), ghoul_spellblighter(318), ghoul_miser(190), ghoul_mother(4); cove: 편성 파일 3개, 주요 몬스터 ghoul_painweaver(1086), ghoul(320), ghoul_spellblighter(318), ghoul_miser(190), ghoul_mother(4). 퀘스트 유형 11개, 플롯 퀘스트 21개, 편성에서 부르지만 정의가 없는 몬스터 id 2개 (prep_round_acc_low_A, tutorial_size0_A). 목록: `content_stats_v2.json`의 OM2_nm_054.regions.
- DD1 대비 편성: 원본 지역 이름의 편성 파일 5곳(warrens, weald, cove, crypts, courtyard), 새 지역 4곳(확인: 경로 이름, 추정: 원본 편성 대체 여부는 파일 이름이 additional/conditional이면 추가).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 23 (cactonid_kill, enemy_amberblight_1, enemy_amberblight_3, enemy_amberblight_5), 효과 1560개, 버프 2192개, DD1에 없는 buff stat 26(ambush_chance, cure_bleed_chance, cure_bleed_received_chance, cure_poison_chance, guard_duration_received_percent, hp_dot_bleed_amount_percent)·rule 7(activated_first, activated_last, has_item_type, stress_below, target_hpabove, target_hpbelow)·Effect 필드 6(.on_hit, bleed, cure_disease, daze, individual_target_actor_rolls, is_knowledgeable). 목록: `other_metrics_v2.json`의 OM2_nm_054.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): effect 7, quirk 1(확인).

## 5. 아이템·장신구·기벽·질병

장신구·기벽·소모품을 더하거나 바꾼다(확인).
- 필수 수치(확인): 장신구 40개, 등급 3종(BR_catatomb 26, trophy 12, ghoul_mother 2), 세트 9개, 기벽 긍정 55·부정 41·질병 214, 새 소모품 17개 (estate, estate, estate, estate, estate). 목록: `content_stats_v2.json`의 OM2_nm_054.trinkets.
- DD1 원본 대비: 원본 장신구 파일 덮어쓰기 여부는 카드의 덮어쓰기 목록으로 본다. 직업 전용 장신구 0개(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 1538·덮어쓰기 34(그중 원본과 같은 사본 30), Spine 추가 982·덮어쓰기 9, 오디오 뱅크 11·오디오 연결 json 10, 영상 0, DLL 0, darkest 데이터 추가 667·덮어쓰기 15(같은 사본 5), json 데이터 추가 41·덮어쓰기 4, 현지화 2. 목록: `other_metrics_v2.json`의 OM2_nm_054.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 71개(그중 원본과 바이트까지 같은 사본 42개, 실제로 바뀌는 것 29개), 원본에 없는 새 경로 4242개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
