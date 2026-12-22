# BM07 Vermintide — 콘텐츠 분석 Rev.2 (2026-12-19)

기존 `06_Content_Analysis.md`(Rev.3 본문)는 그대로 둔다. DD1 모드 콘텐츠 분석 기준(공통 절 0~8)으로 다시 썼다. 정적 분석, 게임 미실행.

## 0. 요약
- 유형: 지역·콘텐츠 추가. 모드 종류 추가 + 1(26파일, 마을 이미지 등) + 3. 파일 1,820개, 123 MB. ID 재정의 없음.
- 스케이븐(쥐인간) 세력 43계열과 새 지역 3개(vmt_mine, vmt_sewer, vmt_town)를 더한다. 새 buff stat 17종으로 원본 미사용 엔진 기능을 가장 많이 쓴 모드 중 하나다.
- 콘텐츠 덮어쓰기 0.7%로 독립성이 높다(최고 충돌 중간, LLE와 같은 경로 20개).

## 1. 영웅
- 영웅 info 변경 없음. 기존 18명 폴더에 효과 스프라이트(quirk_vmt_self_AD, observer_trink_sound)만 추가한다. Vermintide 기벽·장신구 연출용이다(확인: 파일명, 추정: 용도).
- 필수 수치 보강: info.darkest가 있는 영웅 클래스 0개(해당 없음, 확인). 전체 목록: `content_metrics.json`.

## 2. 몬스터·스킬
- 새 계열 43개: plague 7(plague_monk_maceman/swordsman, plague_censer_keeper, plague_crawler 등), hell 4(hell_pit_abomination 등), clanrat 3, stormfiend 3, unclean 3, council 2, deathmaster 2, doomwheel 2, rat 2(rat_ogre_bonebreaker 등), slave 2, stormvermin 2, wolf 2, globadier, grey_seer, warpfire_thrower, ratling_gunner.
- 원본은 corpse_large에 변형 3개(Q·R·S)만 추가.
- 고유 스킬 191개. 메커니즘: 디버프 469, 자기 이동 177, 처치 141, 스트레스 DoT 139, 역병 121, 출혈 110, 표식 96, 소환 89.
- 스킬이 많은 몬스터: doomwheel 31, hell_pit_abomination 11, grey_seer 9, stormfiend 8.
- 필수 수치 보강: 몬스터 스킬 선언 2462개, 고유 스킬(폴더+id) 191개(반격 스킬 포함, 일반 스킬만 세면 183개), DD1에 없는 스킬 필드 dw_eager_eager_effects, dw_eager_shaken_effects, dw_eager_steady_effects, dw_shaken_eager_effects, dw_shaken_shaken_effects, dw_shaken_steady_effects, dw_steady_eager_effects, dw_steady_shaken_effects, dw_steady_steady_effects, ignore_guard, is_continue_turn, large_e_effects, large_n_effects, per_battle_limit(확인). 스킬별 분류는 `../Overhaul-Mechanics-Comparison-20261219/per_skill.jsonl`, 계열 목록은 `content_metrics.json`의 monster_families.

## 3. 지역·편성·퀘스트

새 지역 3개(vmt_mine, vmt_sewer, vmt_town)를 추가했고 편성은 거의 전부 새 계열이다(97~100%, 확인). 기존 4개 지역은 바꾸지 않는다.

| 지역 | 편성 파일 | 주요 몬스터 |
|---|---:|---|
| vmt_mine | 25 | clanrat_warrior 476, clanrat_halberdier 455, clanrat_maceman 421 |
| vmt_sewer | 7 | plague_monk_swordsman 750, plague_monk_maceman 573 |
| vmt_town·town | 2씩 | plague_monk, clanrat, globadier |
- farmest 폴더도 있다(편성 없음, 용도 미확인). 퀘스트 유형 3개(vmt_gather, vmt_inventory_activate, kill_boss), 플롯 퀘스트 16개.
- 필수 수치 보강: 편성(mash)에서 참조하지만 이 모드와 DD1 어디에도 정의가 없는 몬스터 id 6개: plague_censer_keepslave_rat_swordsman_A, plague_censer_keepslave_rat_swordsman_B, plague_censer_keepslave_rat_swordsman_C, plague_priest_B, stormvermin_halberdier_Bs, stormvermin_halberdier_Cs. 잔존 데이터·오타 후보다(미확인: 게임이 무시하는지 오류를 내는지). 퀘스트 유형 3개, 플롯 퀘스트 16개. 전체 목록: `content_metrics.json`의 regions·orphan_mash_refs.
- DD1 대비 편성 변화(편성 참조 중 DD1에 없는 몬스터 계열 비율, 괄호는 참조 수, 확인): town 100%(229), vmt_mine 97%(3443), vmt_sewer 100%(3261), vmt_town 100%(239).

## 4. 전투 체계
- 붕괴·rules 변경 없음.
- 특수 상태 7개(quirk_vmt_self_AD, poetid_scar, priest_plague_curse, censer_last_will, DM_beyond_time_attack/friendly/kill). 새 갱신 방식 after_turn_attack_kill, after_turn_friendly.
- 새 buff stat 17종(deathblow_chance, ignore_guard, heartattack_stress_heal_percent, cure_bleed_received_chance 등)과 rule 2종(in_room, target_hpbelow), 모두 Darkest.exe에 있음 → 3.
- 필수 수치 보강: 기상·붕괴 신규 0/변경 0/같음 0, rules.json 바뀐 키 0개, 고유 상태 7개, DD1에 없는 buff stat 17·rule 2·Effect 필드 buff_sub_type, daze(확인). 전체 목록: `../Overhaul-Mechanics-Comparison-20261219/overhaul_deltas_vs_DD1.json`.

## 5. 아이템
- 장신구 33개(vermintide.entries.trinkets.json): trinket_vermintide 9, trophy 5, 몬스터 세트(vmt_hybrid, vmt_gutterrunner, vmt_ratogre).
- 기벽 48개 전부 신규(vmt_ 접두사): 긍정 21·부정 16·질병 11(vmt_black_lung 등).
- 필수 수치 보강: 장신구 33개, 등급 10종, 세트 12개(vmt_brokenpendant_lore, vmt_bugman_lore, vmt_grease_lore, vmt_gutter_set, vmt_hybrid_set, vmt_masterpiece_lore …), 기벽 긍정 21/부정 16/질병 11, 신규 소모품·마을 아이템 19개(vmt_executioner_loot, vmt_mistwalker_loot, vmt_nemesis_loot, warp_stone, warpstone_cure, vmt_hint_2 …)(확인). 전체 목록: `content_metrics.json`의 trinkets·quirks·new_inventory_items.
- DD1 대비(확인): 장신구는 추가형 파일이라 DD1 615개를 유지하고 33개를 더한다. 등급 10종 중 DD1에 없는 등급 5종(trinket_vermintide, vmt_hybrid, vmt_gutterrunner, vmt_ratogre, vmt_very_rare). 기벽은 DD1 213개(긍정 91·부정 93·질병 29)에 48개를 더한다(DD1과 같은 id 0개).

## 6. 마을
- 마을 이벤트 18개(vermintide.town_events.events.json). 건물 변경 없음. 마을 이미지 11개 덮어씀.
- 필수 수치 보강: 마을 이벤트 18개, 건물 정의 차이(DD1 같은 파일 대비 값 단위): 없음(확인; 값이 비용인지 효과인지는 미분류). 전체 목록: `content_metrics.json`의 building_diff.

## 7. 리소스
- 이미지 708, Spine 347쌍, 현지화 loc2 13, 골동품 csv 11.

## 8. 확인 필요
- farmest 폴더 용도.
- 새 buff stat 17종의 실제 동작(문자열 존재만 확인).
- LLE와 겹치는 마을 이미지 20개는 목록 위 모드가 이긴다.
