# BM06 The Nightmare — 콘텐츠 분석 Rev.2 (2026-12-19)

기존 `06_Content_Analysis.md`는 그대로 둔다. DD1 모드 콘텐츠 분석 기준(공통 절 0~8)으로 다시 썼다. 정적 분석, 게임 미실행.

## 0. 요약
- 유형: 밸런스·난이도. 모드 종류 추가 + 1(30파일) + 2(buff 39) + 3. 파일 608개, 34 MB.
- **원본 몬스터를 덮어쓰지 않는다.** 원본 85계열에 강화 변형 폴더(대부분 `_N`, 일부 D·E)를 새로 추가하고 편성에서 그 변형을 쓴다. 원본 파일을 덮어쓴 곳은 skeleton_bearer 3파일 등 30개뿐이다(이전 분류의 "DD1 몬스터 폴더 덮어쓰기"를 정정).
- 새 영웅·지역·기벽은 없다. 장신구 122개와 buff 2,132개가 추가된다.

## 1. 영웅
- 영웅 변경 없음(확인). 클래스 전용 장신구 8개.

## 2. 몬스터·스킬
- 원본 85계열에 새 변형(skeleton_bearer는 원본 파일도 덮어씀): ancestor_heart_E, bloated_corpse_N, brigand_blood_N, brigand_cannon_D, brigand_cutthroat_N 등.
- Crimson Court 계열(courtesan, esquire, steward, sycophant)도 변형을 갖고, `life_link .base_class baron`을 참조한다 → CC DLC 의존 후보.
- 고유 스킬 219개(변형별 재정의). 메커니즘: 디버프 76, 자기 이동 57, 스트레스 55, 기절 27, 출혈·밀기 24, 역병 21, 소환·표식·질병 19.

## 3. 지역·편성·퀘스트
| 지역 | 편성 파일 | 주요 몬스터 |
|---|---:|---|
| town | 8 | cultist_brawler 94, fishman_harpoon 67, cultist_witch 41 |
| darkestdungeon | 6 | cultist_shrouded 103, errant_flesh_bat 74 |
| courtyard | 1 | steward 47, sycophant 35, esquire 31 |
| cove·crypts·warrens·weald | 2씩 | 원본 몬스터의 _N 변형 |
- town을 전투 지역처럼 쓰는 편성이 가장 많다(마을 습격류 퀘스트로 추정). 퀘스트 유형 추가 없음. quest.generation·restriction은 덮어쓴다.

## 4. 전투 체계
- 붕괴·rules 변경 없음, 특수 상태 없음.
- buff 2,132개 중 2,087개 신규, 39개는 원본 id를 추가형 파일에서 재정의(모드 종류 2, 7종 중 가장 많음).
- 새 buff stat 4종(hp_dot_bleed_amount_percent, transfer_buff_from_attacker_chance 등) → 3.

## 5. 아이템
- 장신구 122개(hell·hell_com.entries.trinkets.json): seasonal 25, tarot 22, mythical 20, collector 12, mythical_trophy 등. 기벽 없음.

## 6. 마을
- 마을 이벤트·건물 변경 없음.

## 7. 리소스
- 이미지 318, Spine 7쌍(적음 → 변형은 원본 애니메이션 재사용으로 추정), 현지화 loc2 9.

## 8. 확인 필요
- buff 39개 재정의가 원본 수치를 바꾸는지(모드 목록 위치에 따라 결과가 달라짐).
- PBD와 같은 buff id 1,221개, 장신구 80개가 겹친다. 함께 쓰면 목록 위 모드가 이긴다.
- CC 없이 courtyard 변형이 동작하는지.
