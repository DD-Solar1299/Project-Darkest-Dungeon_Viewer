# BM03 KCC (Koala's Crusader Collection) — 콘텐츠 분석 Rev.2 (2026-12-19)

기존 `06_Content_Analysis.md`는 그대로 둔다. DD1 모드 콘텐츠 분석 기준(공통 절 0~8)으로 다시 썼다. 정적 분석, 게임 미실행.

## 0. 요약
- 유형: 지역·콘텐츠 추가. 모드 종류 추가 + 1(29파일) + 3. 파일 971개, 61 MB. ID 재정의 없음.
- 새 몬스터 20계열을 기존 4개 지역(cove·crypts·warrens·weald)에 섞어 넣는다. 새 지역은 없다.
- 콘텐츠 파일 덮어쓰기 비율 0.7%로 가장 독립적이다(최고 충돌 등급 낮음).

## 1. 영웅
- 영웅 info 변경 없음. bounty_hunter·grave_robber·jester 폴더에 효과용 스프라이트만 추가(장신구 효과 연출로 추정).

## 2. 몬스터·스킬
- 새 계열 20개: eyeball 6종(ghast, normal, bleed, dream 등), shriekling 2(bird, bug), swine 2(swine_leader 등), kcc 2, albino_bats, blood_leech, drowned_gunner, fish_captain, fountain, fungal_deer, pile, stingray.
- 원본 siren 파일 1곳만 덮어쓴다.
- 고유 스킬 106개. 메커니즘: 디버프 130, 질병 58, 자기 이동 53, 스트레스 52, 출혈 34, 훔치기 27, 표식 21, 소환 21.
- 스킬이 많은 몬스터: shriekling_bird 15, swine_leader 11, eyeball_dream 8.

## 3. 지역·편성·퀘스트
| 지역 | 편성 파일 | 새 몬스터가 들어간 예 |
|---|---:|---|
| cove | 15 | fish_captain 359, drowned_gunner 296, eyeball_ghast 284 |
| crypts | 15 | eyeball_ghast 346, albino_bats 232 |
| warrens | 15 | blood_leech 372, swine_leader 284 |
| weald | 15 | shriekling_bird 462, shriekling_bug 372, fungal_deer 345 |
- 퀘스트 유형 추가 없음, 플롯 퀘스트 2개. eyeball 계열은 4개 지역 모두에 나온다.

## 4. 전투 체계
- 붕괴·rules 변경 없음. 특수 상태 6개(kcc_dazzled_1/3/5, kcc_shriek_gib, kcc_sting_3/5).
- 새 buff stat 6종(질병·DoT 지속·수치 받는 쪽 비율, quirk_tag_evolution_duration), 모두 Darkest.exe에 있음 → 3.

## 5. 아이템
- 장신구 10개(koalapack.entries.trinkets.json): kcc_fishplague 4, kcc_eyeballs 3 세트 등.
- 기벽 15개: 혈통 질병(kcc_deep_blood, kcc_fungal_blood, kcc_swine_blood 등)과 watched→watched_evolved 진화형.

## 6. 마을
- 마을 이벤트 6개(koalapack.town_events.events.json). 건물 변경 없음. provision 이미지 일부 덮어씀.

## 7. 리소스
- 이미지 330, Spine 193쌍, 현지화 loc2 14, 오디오 뱅크 2.

## 8. 확인 필요
- watched 진화형 기벽의 진화 조건(quirk_tag_evolution_duration) 동작.
- siren 덮어쓰기가 원본 해안 보스에 주는 영향.
