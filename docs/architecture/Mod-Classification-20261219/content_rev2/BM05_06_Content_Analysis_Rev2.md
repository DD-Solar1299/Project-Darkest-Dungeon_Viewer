# BM05 Pitch Black Dungeon — 콘텐츠 분석 Rev.2 (2026-12-19)

기존 `06_Content_Analysis.md`는 그대로 둔다. DD1 모드 콘텐츠 분석 기준(공통 절 0~8)으로 다시 썼다. 정적 분석, 게임 미실행.

## 0. 요약
- 유형: 대형 오버홀(난이도 재설계형). 모드 종류 추가 + 1 + 3. 파일 5,686개, 153 MB. ID 재정의는 없고, 원본 파일을 같은 이름으로 통째로 바꾸는 방식이다.
- 기존 영웅 15명과 원본 몬스터 101계열을 덮어쓰고, 77계열에는 난이도·변형 몬스터(D~P 등)를 대량으로 더했다.
- rules.json 23곳: 무작위 질병을 끄고(질병 최대 확률 0.32→0), 스트레스 판정 확률을 크게 낮췄다.
- base.buffs·base.effects·quirk_library·trait_library·장신구 목록을 통째로 바꿔 다른 대형 모드와 겹침이 크다(LLE·Nightmare와 충돌 높음).

## 1. 영웅
- info 덮어쓴 영웅 15명(DD1 기본 영웅, DLC 영웅 flagellant·musketeer·shieldbreaker 제외). 스킬 id는 그대로다.
- 바뀐 레코드 672개: 스킬 효과 목록 496, 명중 340, 치명 279, 피해 174, 대상 87, 시전 위치 81, 방어구 방어·회피 각 75, 무기 피해·치명 73. 효과 이름을 `pbd_*`로 바꾼 경우가 많다(예: abomination transform의 효과 묶음).
- 영웅별 tag 16개, 저항·치명 레코드 15개씩 바뀌었다.
- 필수 수치 보강(클래스 전투 스킬 수/DD1과 같은 id 수/mode 수, 확인): abomination 7/7/2, antiquarian 7/7/0, arbalest 7/7/0, bounty_hunter 7/7/0, crusader 7/7/0, grave_robber 7/7/0, hellion 7/7/0, highwayman 7/7/0, houndmaster 7/7/0, jester 7/7/0, leper 7/7/0, man_at_arms 7/7/0, occultist 7/7/0, plague_doctor 7/7/0, vestal 7/7/0. 전체 목록: `content_metrics.json`의 heroes.

## 2. 몬스터·스킬
- 새 계열 17개 중 15개가 **영웅 이름의 적**(antiquarian, arbalest, crusader, vestal 등)이다. 일반 편성에서 새 계열 비율이 1% 미만이라, 특정 퀘스트·이벤트 전용 적으로 보인다(추정). 나머지는 ancestor_nebula_corpse, shambler_nebula_full/empty.
- 원본 계열 101개 덮어쓰기, 그중 77개에 새 변형 추가(예: bloated_corpse D~P, brigand_blood D~).
- 고유 스킬 426개. 메커니즘: 디버프 1,399, 스트레스 612, 자기 이동 548, 기절 399, 출혈 394, 밀기·당기기 392, 역병 337, 표식 271, 질병 246, 소환 193. 기절·밀기·표식이 다른 오버홀보다 많다.
- 필수 수치 보강: 몬스터 스킬 선언 3405개, 고유 스킬(폴더+id) 426개, DD1에 없는 스킬 필드 is_user_selected_targets(확인). 스킬별 분류는 `../Overhaul-Mechanics-Comparison-20261219/per_skill.jsonl`, 계열 목록은 `content_metrics.json`의 monster_families.

## 3. 지역·편성·퀘스트

새 지역은 없고, 기존 지역 편성은 원본 몬스터의 변형으로 다시 짰다(DD1에 없는 계열 비율 0~5%). 대신 퀘스트 유형이 90개로 크게 늘었다(확인).

| 지역 | 편성 파일 | 주요 몬스터 |
|---|---:|---|
| cove | 14 | fishman_harpoon 628, fishman_shaman 341, jellyfish 236 |
| crypts | 14 | skeleton_common 445, skeleton_arbalist 422, skeleton_courtier 406 |
| warrens | 14 | carrion_eater 631, swine_wretch 527, swine_reaver 348 |
| weald | 14 | rabid_dog 510, fungal_bloat 382, cultist_witch 356 |
| darkestdungeon·town·_shared | 1~3 | cultist 계열, brigand 계열 |
- 퀘스트 유형 90개(DD1 12개): cleanse2~35, explore·inventory_activate 2~13처럼 같은 목표를 단계별로 나눴다. old_road_explore, tut_explore 같은 전용 유형도 있다. 플롯 퀘스트 35개.
- 필수 수치 보강: 편성(mash)에서 참조하지만 이 모드와 DD1 어디에도 정의가 없는 몬스터 id 17개: carrion_eater_large_A, carrion_eater_large_B, carrion_eater_large_D, carrion_eater_large_E, carrion_eater_large_F, carrion_eater_large_G, carrion_eater_large_H, carrion_eater_large_I …. 잔존 데이터·오타 후보다(미확인: 게임이 무시하는지 오류를 내는지). 퀘스트 유형 90개, 플롯 퀘스트 35개. 전체 목록: `content_metrics.json`의 regions·orphan_mash_refs.
- DD1 대비 편성 변화(편성 참조 중 DD1에 없는 몬스터 계열 비율, 괄호는 참조 수, 확인): _shared 5%(59), cove 0%(2635), crypts 0%(3827), darkestdungeon 0%(180), town 0%(66), warrens 1%(3851), weald 0%(3413).

## 4. 전투 체계
- 붕괴 5종(fearful, paranoid, selfish, masochistic, depressed)의 "아무것도 안 함" 확률을 낮춰 행동 빈도를 올렸다(예: fearful 26→18). 미덕 2종(stalwart, courageous)의 버프를 바꿨다.
- rules.json 23곳(주요): 질병 최대 확률 0.32→0·퀘스트 후 질병 0.05→0, 스트레스 판정 확률(pos/negStress) 약 1/5로 축소, 영웅 사망·주차 제한(NG+) 13·91→9999, 정찰 기본 확률 0.25→0, 부정 기벽 잠금까지 턴 2→4, 치유 버프 상한 2→100.
- 특수 상태(actor_dot) 없음. 새 buff stat 1종(hp_heal_amount), rule 1종(activated_last) → 3.
- 필수 수치 보강: 기상·붕괴 신규 0/변경 7/같음 6, rules.json 바뀐 키 23개, 고유 상태 0개, DD1에 없는 buff stat 1·rule 1·Effect 필드 없음(확인). 전체 목록: `../Overhaul-Mechanics-Comparison-20261219/overhaul_deltas_vs_DD1.json`.

## 5. 아이템
- 장신구 281개, base.entries.trinkets.json을 덮어써 DD1 기본 장신구 목록을 대체한다(DD1 615개 중 base 부분). 등급: common 44, uncommon 43, rare 39, very_rare 27, tarot 22, 시즌(christmas 9, easter·halloween·fourth 각 4). 클래스 전용 87개.
- 기벽: 긍정 79·부정 80·질병 32, 새 기벽 21개(influenza, ergotism, dysthymia 등). quirk_library를 통째로 덮어씀.
- 필수 수치 보강: 장신구 281개, 등급 28종, 세트 2개(lyren, pbd_silvio), 기벽 긍정 79/부정 80/질병 32, 신규 인벤토리 항목(소모품·마을 아이템 등) 384개(보급품 96, 일지 페이지 283, 보석 3, 마을 아이템 2)(확인). 전체 목록: `content_metrics.json`의 trinkets·quirks·new_inventory_items.

## 6. 마을
- 마을 이벤트 86개(새 36개: discount_half_* 할인, embark_party_buff_* 출정 버프 등). radiant 모드용 이벤트 파일도 따로 있다.
- 건물 8종 덮어쓰기(abbey, blacksmith, camping_trainer, guild, nomad_wagon, sanitarium, stage_coach, tavern). campaign/estate 파일 추가 395.
- 필수 수치 보강: 마을 이벤트 86개, 건물 정의 차이(DD1 같은 파일 대비 값 단위): abbey 변경 42·추가 13·제거 4, blacksmith 변경 1·추가 0·제거 0, camping_trainer 변경 1·추가 0·제거 0, guild 변경 1·추가 0·제거 0, nomad_wagon 변경 5·추가 2·제거 0, sanitarium 변경 19·추가 0·제거 0, stage_coach 변경 0·추가 62·제거 73, tavern 변경 73·추가 70·제거 42(확인; 값이 비용인지 효과인지는 미분류). 전체 목록: `content_metrics.json`의 building_diff.
- 건물 값 변경 분류(경로 이름 기준, 추정): 비용·수량 관련 60개, 효과(스트레스·버프·확률 등) 관련 250개, 기타 98개.
- DD1 대비: DD1 마을 이벤트 고유 id 79개 중 같은 id 48개, 새 id 36개(확인). 건물 11종 중 8종을 덮어쓴다.

## 7. 리소스
- .darkest 2,636(대부분 몬스터 변형), 이미지 2,205, Spine 337쌍, 현지화 loc2 29. PDF 설명서 2개는 문서(분류 제외).

## 8. 확인 필요
- 영웅 이름 적 15종이 실제로 어느 편성·퀘스트에서 나오는지.
- 질병 확률 0이 질병을 완전히 끄는지, 다른 경로(몬스터 스킬 질병 246회)로만 얻게 하는지(실행 필요).
- 장신구 base 목록 대체 시 DD1 장신구가 사라지는지.
