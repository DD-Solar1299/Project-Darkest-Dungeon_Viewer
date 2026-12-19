# BM01 Lustiest Lair Expanded — 콘텐츠 분석 Rev.2 (2026-12-19)

기존 `06_Content_Analysis.md`는 그대로 두고, DD1 모드 콘텐츠 분석 기준(유형별 공통 절 0~8)에 맞춰 새로 쓴 문서다. 정적 분석이며 게임은 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer DLC). 근거 수준: **확인**(파일·선언에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요).

## 0. 요약
- 유형: 대형 오버홀(모드 카드 자동 판정). 모드 종류 추가 + 1 + 2(effect 1) + 3. 파일 5,960개, 1.12 GB.
- 플레이 가능한 새 영웅은 **dollmaid 1명**이다(확인). duchess·lamia·omenseeker·VH_oni 폴더에는 info 파일 없이 스프라이트만 있어 영웅이 아니다(포획·연출용 외형으로 추정).
- 기존 영웅 18명의 info를 모두 덮어썼지만 스킬 id는 그대로다. 바뀐 스킬 레코드 240개 중 210개는 효과 목록에 `ll_*_bark`(대사) 효과만 더한 것이다(확인).
- 새 몬스터 계열 95개(ll_ 접두사 52), 새 지역 workshop, 새 붕괴 estrus, 포획 스킬 107회(DD1 6회)가 핵심이다.

## 1. 영웅
| 구분 | 수 | 내용 |
|---|---:|---|
| 새 영웅 | 1 | dollmaid: charm_aroma, clean_cloth, plate_throw, serve_tea, stitch_up, sweep, thwap (7개) |
| info 덮어쓴 기존 영웅 | 18 | 스킬 id 변화 없음. 스킬 레코드 240개 변경(효과 목록 235, launch 20), 무기·방어구 레코드 각 72개 변경 |
| 리소스만 있는 새 폴더 | 4 | duchess, lamia, omenseeker, VH_oni (스킬·info 없음) |
- 무기·방어구 72개는 이름·업그레이드 코드까지 모두 달라, LLE가 다른 DD1 버전의 info를 바탕으로 했을 가능성이 있다(추정, 대조 필요).
- 새 riposte_skill 14개가 추가됐다(확인).

## 2. 몬스터·스킬
- 몬스터 폴더 114개 중 새 계열 95개, 원본 계열 덮어쓰기 26개, 원본 계열에 변형만 추가 5개(carrion_eater·ectoplasm·snail_urchin 등에 L~Z 변형).
- 새 계열 접두사: ll 52, revenant 5, brigand 4, marionette 4, crimson 4, shambler 3, maiden a·b·c, understudy 1~3, puppetmaster, portalgeist, weaver, spectre.
- 고유 몬스터 스킬 422개. 메커니즘: 디버프 496, 스트레스 296, 자기 이동 265, 질병 160, 출혈 137, 처치 128, **포획 107**, 기절 106, 역병 95, 소환 79.
- 스킬이 많은 몬스터: ll_cursed_witch·ll_queen_slaver 14, ll_slaver_lt_empty 10, puppetmaster 9.
- `_full`/`_empty` 쌍 몬스터가 많다. 포획한 상태와 빈 상태를 다른 몬스터로 바꿔 표현한다(추정).

## 3. 지역·편성·퀘스트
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

## 4. 전투 체계
- 새 붕괴 **estrus**(hentai_dungeon.trait_library.json): 저항 -15·최대 HP -10%·피해 -25% 등 12개 버프, 행동 33종(확인).
- 특수 상태(actor_dot) 3개: spectre_adotpassive_0/1, cursemarked. 새 갱신 방식 after_turn_friendly.
- 새 buff stat 7종(ambush_chance, quirk_tag_evolution_duration, random_target_friendly_chance 등), 모두 Darkest.exe에 있음 → 모드 종류 3.
- rules.json 2곳: 퀘스트 후 질병 최소 확률 0.05→0.02, 질병 최대 확률 0.32→0.10.

## 5. 아이템
- 장신구 90개(lle_trinkets.entries.trinkets.json, 추가형). 등급: uncommon 19, very_rare 17, rare 12, ancestral 10, 신규 세트 living_armor·lewd_sister·mimic 각 5, ll_slaver_brood 3 등. 클래스 전용 9개.
- 기벽: 긍정 85·부정 92·질병 47. 새 기벽 53개, 원본 170개는 quirk_library.json을 통째로 덮어써서 다시 실었다.

## 6. 마을
- 마을 이벤트 57개(새 10개: the_workshop_opens, bonus_recruit_dollmaid, slaver queen 플롯 이벤트 5개 등). 건물은 abbey·tavern만 덮어씀.
- campaign/town 파일 추가 32·덮어쓰기 109(대부분 마을 이미지·레이아웃).

## 7. 리소스
- 이미지 3,370, Spine 728쌍, 오디오 뱅크 8, 현지화 추가 31·덮어쓰기 7. localization 폴더의 DLL 5개는 현지화 도구 부속(모드 기능 아님).
- 모드 안 `dlc/` 경로 파일 16개(CC colours·SB 영웅 등): 게임이 모드의 dlc 경로를 적용하는지 미확인.

## 8. 확인 필요
- 무기·방어구 수치 차이가 의도인지, 다른 DD1 버전 기준인지.
- CC 없이 courtyard·chevalier가 동작하는지(실행 필요).
- `dlc/` 경로 파일 적용 여부.
- PBD와 함께 쓰면 quirk_library·rules·camping_skills가 통째로 겹친다(모드 목록 위 모드가 이김).
