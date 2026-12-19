# BM06 The Nightmare — 콘텐츠 분석 Rev.2 (2026-12-19)

기존 `06_Content_Analysis.md`는 그대로 둔다. DD1 모드 콘텐츠 분석 기준(공통 절 0~8)으로 다시 썼다. 정적 분석, 게임 미실행.

## 0. 요약
- 유형: 밸런스·난이도. 모드 종류 추가 + 1(30파일) + 2(buff 39) + 3. 파일 608개, 34 MB.
- **원본 몬스터를 덮어쓰지 않는다.** 원본 85계열에 강화 변형 폴더(대부분 `_N`, 일부 D·E)를 새로 추가하고 편성에서 그 변형을 쓴다. 원본 파일을 덮어쓴 곳은 skeleton_bearer 3파일 등 30개뿐이다(이전 분류의 "DD1 몬스터 폴더 덮어쓰기"를 정정).
- 새 영웅·지역·기벽은 없다. 장신구 122개와 buff 2,132개가 추가된다.

## 1. 영웅
- 영웅 변경 없음(확인). 클래스 전용 장신구 8개.
- 필수 수치 보강: info.darkest가 있는 영웅 클래스 0개(해당 없음, 확인). 전체 목록: `content_metrics.json`.

## 2. 몬스터·스킬
- 원본 85계열에 새 변형(skeleton_bearer는 원본 파일도 덮어씀): ancestor_heart_E, bloated_corpse_N, brigand_blood_N, brigand_cannon_D, brigand_cutthroat_N 등.
- Crimson Court 계열(courtesan, esquire, steward, sycophant)도 변형을 갖고, `life_link .base_class baron`을 참조한다 → CC DLC 의존 후보.
- 고유 스킬 219개(변형별 재정의). 메커니즘: 디버프 76, 자기 이동 57, 스트레스 55, 기절 27, 출혈·밀기 24, 역병 21, 소환·표식·질병 19.
- 필수 수치 보강: 몬스터 스킬 선언 229개, 고유 스킬(폴더+id) 219개, DD1에 없는 스킬 필드 없음(확인). 스킬별 분류는 `../Overhaul-Mechanics-Comparison-20261219/per_skill.jsonl`, 계열 목록은 `content_metrics.json`의 monster_families.

## 3. 지역·편성·퀘스트

새 지역·퀘스트 유형은 없고, 원본 몬스터의 _N 변형으로 편성을 다시 짰다(DD1에 없는 계열 비율 0%, 확인).

| 지역 | 편성 파일 | 주요 몬스터 |
|---|---:|---|
| town | 8 | cultist_brawler 94, fishman_harpoon 67, cultist_witch 41 |
| darkestdungeon | 6 | cultist_shrouded 103, errant_flesh_bat 74 |
| courtyard | 1 | steward 47, sycophant 35, esquire 31 |
| cove·crypts·warrens·weald | 2씩 | 원본 몬스터의 _N 변형 |
- town을 전투 지역처럼 쓰는 편성이 가장 많다(마을 습격류 퀘스트로 추정). 퀘스트 유형 추가 없음. quest.generation·restriction은 덮어쓴다.
- 필수 수치 보강: 편성(mash)에서 참조하지만 이 모드와 DD1 어디에도 정의가 없는 몬스터 id 3개: brigand_cutthroat_D, brigand_fuseman_D, brigand_fusilier_D. 잔존 데이터·오타 후보다(미확인: 게임이 무시하는지 오류를 내는지). 퀘스트 유형 0개, 플롯 퀘스트 0개. 전체 목록: `content_metrics.json`의 regions·orphan_mash_refs.
- DD1 대비 편성 변화(편성 참조 중 DD1에 없는 몬스터 계열 비율, 괄호는 참조 수, 확인): _shared 0%(2), courtyard 0%(205), cove 0%(224), crypts 0%(258), darkestdungeon 0%(481), town 0%(601), warrens 0%(222), weald 0%(211).

## 4. 전투 체계
- 붕괴·rules 변경 없음, 특수 상태 없음.
- buff 2,132개 중 2,087개 신규, 39개는 원본 id를 추가형 파일에서 재정의(모드 종류 2, 7종 중 가장 많음).
- 새 buff stat 4종(hp_dot_bleed_amount_percent, transfer_buff_from_attacker_chance 등) → 3.
- 필수 수치 보강: 기상·붕괴 신규 0/변경 0/같음 0, rules.json 바뀐 키 0개, 고유 상태 0개, DD1에 없는 buff stat 4·rule 0·Effect 필드 individual_target_actor_rolls(확인). 전체 목록: `../Overhaul-Mechanics-Comparison-20261219/overhaul_deltas_vs_DD1.json`.

## 5. 아이템
- 장신구 122개(hell·hell_com.entries.trinkets.json): seasonal 25, tarot 22, mythical 20, collector 12, mythical_trophy 등. 기벽 없음.
- 필수 수치 보강: 장신구 122개, 등급 25종, 세트 3개(king_forgotten, nightmare_insanity, nightmare_whisper), 기벽 긍정 0/부정 0/질병 0, 신규 소모품·마을 아이템 6개(corrupting_strength2, eldritch_draught2, eyesight_elixir2, heroism_draught2, provoked_protection2, vigorous_concoction2)(확인). 전체 목록: `content_metrics.json`의 trinkets·quirks·new_inventory_items.
- DD1 대비(확인): 장신구는 추가형 파일이라 DD1 615개를 유지하고 122개를 더한다. 등급 25종 중 DD1에 없는 등급 19종(seasonal, tarot, mythical, bone, nightmare, king …). 기벽은 DD1 213개를 그대로 쓴다.

## 6. 마을
- 마을 이벤트·건물 변경 없음.
- 필수 수치 보강: 마을 이벤트 0개, 건물 정의 차이(DD1 같은 파일 대비 값 단위): 없음(확인; 값이 비용인지 효과인지는 미분류). 전체 목록: `content_metrics.json`의 building_diff.

## 7. 리소스
- 이미지 318, Spine 7쌍(적음 → 변형은 원본 애니메이션 재사용으로 추정), 현지화 loc2 9.

## 8. 확인 필요
- buff 39개 재정의가 원본 수치를 바꾸는지(모드 목록 위치에 따라 결과가 달라짐).
- PBD와 같은 buff id 1,221개, 장신구 80개가 겹친다. 함께 쓰면 목록 위 모드가 이긴다.
- CC 없이 courtyard 변형이 동작하는지.
