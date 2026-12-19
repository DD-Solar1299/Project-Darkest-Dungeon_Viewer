# BM01 Lustiest Lair Expanded — 콘텐츠 분석 Rev.2 (2026-12-19)

기존 `06_Content_Analysis.md`는 그대로 두고, DD1 모드 콘텐츠 분석 기준(유형별 공통 절 0~8)에 맞춰 새로 쓴 문서다. 정적 분석이며 게임은 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer DLC). 근거 수준: **확인**(파일·선언에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요).

## 0. 요약
- 유형: 대형 오버홀(모드 카드 자동 판정). 모드 종류 추가 + 1 + 2(effect 1) + 3. 파일 5,960개, 1.12 GB.
- 플레이 가능한 새 영웅은 **dollmaid 1명**이다(확인). duchess·lamia·omenseeker·VH_oni 폴더에는 info 파일 없이 스프라이트만 있어 영웅이 아니다(포획·연출용 외형으로 추정).
- 기존 영웅 18명의 info를 모두 덮어썼지만 스킬 id는 그대로다. 바뀐 스킬 레코드 240개 중 210개는 효과 목록에 `ll_*_bark`(대사) 효과만 더한 것이다(확인).
- 새 몬스터 계열 95개(ll_ 접두사 52), 새 지역 workshop, 새 붕괴 estrus, 포획 스킬 107회(DD1 6회)가 핵심이다.

## 1. 영웅

플레이 가능한 새 영웅은 dollmaid 1명이고, 기존 영웅 18명은 info를 덮어썼지만 스킬 id는 DD1과 같다(확인).

| 구분 | 수 | 내용 |
|---|---:|---|
| 새 영웅 | 1 | dollmaid: charm_aroma, clean_cloth, plate_throw, serve_tea, stitch_up, sweep, thwap (7개) |
| info 덮어쓴 기존 영웅 | 18 | 스킬 id 변화 없음. 스킬 레코드 240개 변경(효과 목록 235, launch 20), 무기·방어구 레코드 각 72개 변경 |
| 리소스만 있는 새 폴더 | 4 | duchess, lamia, omenseeker, VH_oni (스킬·info 없음) |
- 무기·방어구 72개는 이름·업그레이드 코드까지 모두 달라, LLE가 다른 DD1 버전의 info를 바탕으로 했을 가능성이 있다(추정, 대조 필요).
- 새 riposte_skill 14개가 추가됐다(확인).
- 필수 수치 보강(클래스 전투 스킬 수/DD1과 같은 id 수/mode 수, 확인): abomination 7/7/2, antiquarian 7/7/0, arbalest 7/7/0, bounty_hunter 7/7/0, crusader 7/7/0, dollmaid 7/0/0, flagellant 7/7/0, grave_robber 7/7/0, hellion 7/7/0, highwayman 7/7/0, houndmaster 7/7/0, jester 7/7/0, leper 7/7/0, man_at_arms 7/7/0, musketeer 7/7/0, occultist 7/7/0, plague_doctor 7/7/0, shieldbreaker 7/7/0, vestal 7/7/0. 전체 목록: `content_metrics.json`의 heroes.

## 2. 몬스터·스킬
- 몬스터 계열 폴더 123개 중 새 계열 95개, 원본 계열 덮어쓰기 26개(carrion_eater·snail_urchin 등은 L~Z 변형도 추가), 원본 계열에 변형만 추가 2개(carrion_eater_big, ectoplasm_large)(확인, 모드 카드와 같은 기준).
- 새 계열 접두사: ll 52, revenant 5, brigand 4, marionette 4, crimson 4, shambler 3, maiden a·b·c, understudy 1~3, puppetmaster, portalgeist, weaver, spectre.
- 고유 몬스터 스킬 422개. 메커니즘: 디버프 496, 스트레스 296, 자기 이동 265, 질병 160, 출혈 137, 처치 128, **포획 107**, 기절 106, 역병 95, 소환 79.
- 스킬이 많은 몬스터: ll_cursed_witch·ll_queen_slaver 14, ll_slaver_lt_empty 10, puppetmaster 9.
- `_full`/`_empty` 쌍 몬스터가 많다. 포획한 상태와 빈 상태를 다른 몬스터로 바꿔 표현한다(추정).
- 필수 수치 보강: 몬스터 스킬 선언 1390개, 고유 스킬(폴더+id) 422개, DD1에 없는 스킬 필드 can_crit_heal, can_display_selection, can_display_skill_name, ignore_guard(확인). 스킬별 분류는 `../Overhaul-Mechanics-Comparison-20261219/per_skill.jsonl`, 계열 목록은 `content_metrics.json`의 monster_families.

## 3. 지역·편성·퀘스트

새 지역 workshop이 추가됐고, 기존 4개 지역 편성은 LLE 몬스터를 섞어 바꿨다(참조의 34~65%가 DD1에 없는 계열, 확인).

| 지역 | 편성 파일 | 주요 몬스터(편성 가중치 상위) |
|---|---:|---|
| workshop(신규) | 19 | weaver 418, marionette 227, tick_zombie, sycophant, spectre |
| cove | 19 | fishman_harpoon 881, fishman_shaman 310, spectre, slave, portalgeist |
| crypts | 19 | revenant_conscript 268, cultist_brawler 237, revenant_arbalest 173 |
| warrens | 19 | carrion_eater 219, swine_wretch 176, slave 171 |
| weald | 19 | rabid_dog 150, tick_zombie, sycophant, ll_goblin_catcher 112 |
| courtyard | 4 | steward, courtesan, chevalier, crimson_cockrider |
- 퀘스트 유형 9개(free_slave, activate_mechanism, gather_keys 신규), 플롯 퀘스트 59개.
- courtyard 편성과 chevalier·sycophant 등은 Crimson Court 몬스터 id를 쓰고, chevalier에 `life_link .base_class baron`이 있어 CC DLC 의존 후보다(확인: 참조, 미확인: DLC 없이 동작).
- 필수 수치 보강: 편성(mash)에서 참조하지만 이 모드와 DD1 어디에도 정의가 없는 몬스터 id 10개: brigand_gunwoman_, countess_A, countess_B, l, maiden_A, maiden_B, maiden_C, occultist_A …. 잔존 데이터·오타 후보다(미확인: 게임이 무시하는지 오류를 내는지). 퀘스트 유형 9개, 플롯 퀘스트 59개. 전체 목록: `content_metrics.json`의 regions·orphan_mash_refs.
- DD1 대비 편성 변화(편성 참조 중 DD1에 없는 몬스터 계열 비율, 괄호는 참조 수, 확인): warrens 41%(2542), weald 37%(1818), workshop 65%(2036), cove 34%(2972), crypts 54%(2953), courtyard 14%(468).

## 4. 전투 체계
- 새 붕괴 **estrus**(hentai_dungeon.trait_library.json): 저항 -15·최대 HP -10%·피해 -25% 등 12개 버프, 행동 33종(확인).
- 특수 상태(actor_dot) 3개: spectre_adotpassive_0/1, cursemarked. 새 갱신 방식 after_turn_friendly.
- 새 buff stat 7종(ambush_chance, quirk_tag_evolution_duration, random_target_friendly_chance 등), 모두 Darkest.exe에 있음 → 모드 종류 3.
- rules.json 2곳: 퀘스트 후 질병 최소 확률 0.05→0.02, 질병 최대 확률 0.32→0.10.
- 필수 수치 보강: 기상·붕괴 신규 1/변경 0/같음 0, rules.json 바뀐 키 2개, 고유 상태 3개, DD1에 없는 buff stat 7·rule 0·Effect 필드 cure_disease(확인). 전체 목록: `../Overhaul-Mechanics-Comparison-20261219/overhaul_deltas_vs_DD1.json`.

## 5. 아이템
- 장신구 90개(lle_trinkets.entries.trinkets.json, 추가형). 등급: uncommon 19, very_rare 17, rare 12, ancestral 10, 신규 세트 living_armor·lewd_sister·mimic 각 5, ll_slaver_brood 3 등. 클래스 전용 9개.
- 기벽: 긍정 85·부정 92·질병 47. 새 기벽 53개, 원본 170개는 quirk_library.json을 통째로 덮어써서 다시 실었다.
- 필수 수치 보강: 장신구 90개, 등급 20종, 세트 7개(ll_bound, ll_kinky, ll_living_armor, ll_living_weapon, ll_lustiest, ll_set_pregnancy …), 기벽 긍정 85/부정 92/질병 47, 신규 소모품·마을 아이템 21개(ll_deluxe_milk, ll_freed_captive_cum, ll_freed_cumslave, ll_holstaurus, ll_madame, ll_natal_suppressant …)(확인). 전체 목록: `content_metrics.json`의 trinkets·quirks·new_inventory_items.

## 6. 마을
- 마을 이벤트 57개(새 10개: the_workshop_opens, bonus_recruit_dollmaid, slaver queen 플롯 이벤트 5개 등). 건물은 abbey·tavern만 덮어씀.
- campaign/town 파일 추가 32·덮어쓰기 109(대부분 마을 이미지·레이아웃).
- 필수 수치 보강: 마을 이벤트 57개, 건물 정의 차이(DD1 같은 파일 대비 값 단위): abbey 변경 35·추가 37·제거 21, tavern 변경 60·추가 93·제거 36(확인; 값이 비용인지 효과인지는 미분류). 전체 목록: `content_metrics.json`의 building_diff.
- 건물 값 변경 분류(경로 이름 기준, 추정): 비용·수량 관련 26개, 효과(스트레스·버프·확률 등) 관련 256개, 기타 0개.
- DD1 대비: DD1 마을 이벤트 고유 id 79개 중 같은 id 47개를 다시 싣고 새 id 10개를 더했다(확인). 건물은 abbey·tavern 2종만 덮어쓰고 나머지 9종은 DD1 그대로다.

## 7. 리소스
- 이미지 3,370, Spine 728쌍, 오디오 뱅크 8, 현지화 추가 31·덮어쓰기 7. localization 폴더의 DLL 5개는 현지화 도구 부속(모드 기능 아님).
- 모드 안 `dlc/` 경로 파일 16개(CC colours·SB 영웅 등): 게임이 모드의 dlc 경로를 적용하는지 미확인.

## 8. 확인 필요
- 무기·방어구 수치 차이가 의도인지, 다른 DD1 버전 기준인지.
- CC 없이 courtyard·chevalier가 동작하는지(실행 필요).
- `dlc/` 경로 파일 적용 여부.
- PBD와 함께 쓰면 quirk_library·rules·camping_skills가 통째로 겹친다(모드 목록 위 모드가 이김).
