# 버민타이드 (던전 모드) [nm_055] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 지역·콘텐츠 추가 / 지역 추가, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(노말 모드모음): 04_03_vermintide, 파일 1904개 177.3 MB(카드 자동 판정, 확인).
- BM07 Vermintide와 같은 모드의 다른 판이다(폴더 80% 이상 겹침, 확인). 두 판을 함께 켜면 같은 경로가 대량으로 겹친다.
- 같은 모드의 다른 판으로 보이는 표본: Vermintide(확인: 폴더 80% 이상 겹침).
- 충돌(설치 표본 간): Vermintide 높음(같은 경로 1752, 통째 겹침 shared/quirk/vermintide.quirk_library.json); 퀘스트 화면 조정 [nm_013] 중간(같은 경로 24); Lustiest Lair Expanded v1.8.7 중간(같은 경로 20); Lustiest Lair: Expanded UI Overhaul 낮음(같은 경로 14) 외 31개.

## 2. 몬스터

몬스터 정의(info·art)와 스킬을 넣거나 바꾼다(확인).
- 필수 수치(확인): 몬스터 스킬 선언 2686개, 고유 스킬 200개, DD1에 없는 스킬 필드 14(dw_eager_eager_effects, dw_eager_shaken_effects, dw_eager_steady_effects, dw_shaken_eager_effects, dw_shaken_shaken_effects, dw_shaken_steady_effects, dw_steady_eager_effects, dw_steady_shaken_effects, dw_steady_steady_effects, ignore_guard, is_continue_turn, large_e_effects, large_n_effects, per_battle_limit), 새 계열(신규 폴더) 44개·원본 계열 파일 덮어쓰기 0개·원본 폴더에 변형 추가 1개, 디버프·버프 스킬 532개(출혈 125, 중독 146, 기절 31). 목록: `content_stats_v2.json`의 OM2_nm_055.monster_families.
- 계열(변형 수): stormfiend(6), stormfiend_stalactite_u(3), rat_ogre_rage(2), hell_pit_heart(1), council_guard(1), clanrat_warrior(5), plague_monk_swordsman(5), plague_priest_censer(2), stormvermin_warrior(4), wolf_rat(3) 외(확인).
- DD1 원본 몬스터와 비교: 덮어쓴 원본 계열 없음(확인).

## 3. 지역·편성·퀘스트

던전 편성(mash)·퀘스트를 더하거나 바꾼다(확인).
- 필수 수치(확인): 주요 편성 vmt_sewer: 편성 파일 7개, 주요 몬스터 plague_monk_swordsman(258), plague_monk_maceman(228), plague_censer_keeper(194), gutter_runner(128), clanrat_warrior(117); vmt_mine: 편성 파일 25개, 주요 몬스터 clanrat_warrior(476), clanrat_halberdier(455), clanrat_maceman(421), warpfire_thrower(283), ratling_gunner(232); vmt_town: 편성 파일 2개, 주요 몬스터 plague_monk_maceman(34), plague_monk_swordsman(30), clanrat_warrior(23), clanrat_halberdier(21), globadier(18). 퀘스트 유형 3개, 플롯 퀘스트 16개, 편성에서 부르지만 정의가 없는 몬스터 id 1개 (plague_priest_B). 목록: `content_stats_v2.json`의 OM2_nm_055.regions.
- DD1 대비 편성: 원본 지역 이름의 편성 파일 0곳(없음), 새 지역 3곳(확인: 경로 이름, 추정: 원본 편성 대체 여부는 파일 이름이 additional/conditional이면 추가).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 7 (DM_beyond_time_attack, DM_beyond_time_friendly, DM_beyond_time_kill, censer_last_will), 효과 707개, 버프 372개, DD1에 없는 buff stat 15(ambush_chance, cure_bleed_received_chance, cure_poison_received_chance, deathblow_chance, heartattack_stress_heal_percent, hp_dot_bleed_duration_percent)·rule 2(in_room, target_hpbelow)·Effect 필드 3(buff_sub_type, can_miss, daze). 목록: `other_metrics_v2.json`의 OM2_nm_055.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 5. 아이템·장신구·기벽·질병

장신구·기벽·소모품을 더하거나 바꾼다(확인).
- 필수 수치(확인): 장신구 33개, 등급 10종(trinket_vermintide 9, trophy 5, uncommon 5, rare 4, common 3, vmt_hybrid 2), 세트 12개, 기벽 긍정 20·부정 16·질병 15, 새 소모품 12개 (estate, estate, gem, gem, quest_item). 목록: `content_stats_v2.json`의 OM2_nm_055.trinkets.
- DD1 원본 대비: 원본 장신구 파일 덮어쓰기 여부는 카드의 덮어쓰기 목록으로 본다. 직업 전용 장신구 0개(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 711·덮어쓰기 11(그중 원본과 같은 사본 1), Spine 추가 349·덮어쓰기 4, 오디오 뱅크 3·오디오 연결 json 3, 영상 1, DLL 0, darkest 데이터 추가 388·덮어쓰기 5(같은 사본 3), json 데이터 추가 27·덮어쓰기 3, 현지화 13. 목록: `other_metrics_v2.json`의 OM2_nm_055.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 26개(그중 원본과 바이트까지 같은 사본 12개, 실제로 바뀌는 것 14개), 원본에 없는 새 경로 1878개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
