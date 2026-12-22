# 실행 로그 대조 결과 (app.log 2026-12-22 00:26 KST, 64비트, 마을까지)

입력: 사용자 app.log 2,834줄(경고·오류 1,076줄). 비교 대상: scenario_B_withLLE.json(패치 맨 위 + LLE 켬).

## 확인된 것
| 항목 | 정적 예측 | 로그 | 판정 |
|---|---|---|---|
| P02 병합 대상 꺼짐 / LLE 보장 이벤트 오류 | 없음 | 없음(LLE 이벤트 오류 0) | 일치 |
| R01 없는 보장 이벤트 | 1건 embark_party_buff_mountain_buff | 같은 1건 | 일치 |
| E02 버민타이드 | 4건 | 4건 모두 + 받은 사본에 없는 2건(Skaven Table Stress, warp_stone, Workshop 판 차이) | 일치 |

## 확인 못 한 것
- **검은 성물 모드(nm_054)**: 로그에 이 모드의 id가 하나도 없음(효과 54종 중 0, matakh·kvarotz·panth 등 0). 이 실행에서 모드 데이터가 읽히지 않은 것으로 보임 → E02 31건·E03 22건 판정 불가.
- **핏빛 궁정+**: Workshop 1419429961 판이 읽힘(courtyardPlus.quirk_library, cplus_joke). 정적 E03 the_cure_district는 로그에 없음.

## 규칙 보정
- **E03(.on_hit/.on_miss 없음)는 정적 판정이 넓음.** LLE 정적 7건(ll_*)도 로그에 없고, 로그 E03 8건은 다른 효과(CRM/DM/DW/HPA/WE False Attr …)였음. 엔진은 모든 효과가 아니라 특정 쓰임(스킬 등)의 효과만 검사하는 것으로 추정. → E03을 "확인"에서 "추정"으로 낮추고, 쓰임 조건을 찾을 때까지 심각도 1.
- E02는 버민타이드 기준 4/4 일치 → "확인" 유지.

## 새로 나온 것
- seidoreiseijyo(영웅 모드)가 켜져 있었음(안내 7개 밖): E02 6건, 다중 대상 스킬 경고 다수.
- `Quest: ...NumberOfQuestsPerTownVisitTable is the wrong size and should be 8` 1건, `GetQuestGenerationDataTable() ... should be 8` 1건. 패치 표는 8칸이라 패치가 원인 아님. 다른 모드의 quest 생성 파일(던전별 표) 칸 수 문제로 추정 → 검사 규칙 후보(표 길이 8 검사).
- 장신구 세트 부족(cplus_joke, vmt_*_lore), 이름 없는 몬스터 hell_pit_*_E 3건, 버프 설명 문자열 깨짐 1건.

## 다음
- 모드 목록 화면 캡처로 검은 성물 모드가 실제로 켜졌는지 확인 → 켜져 있었다면 "모드 폴더 바로 아래에 내용이 없음"(한 단계 깊은 설치) 같은 L 규칙 문제일 가능성.

## 보충: 모드 목록 캡처 (사용자, 12-22 19:37 KST)
켜진 순서: Merge Patch - Hotspots (0.1) → Lustiest Lair: Expanded (1.8) → The Sunward Isles (1.22) → Vermintide Mod → Farmstead Plus → Immersive Weald Backgrounds (3.2) → Courtyard Plus → Hallowed Harvester (1.0) → (캡처 아래 더 있을 수 있음, seidoreiseijyo는 로그로 켜짐 확인).
- 검은 성물 모드는 목록에 없음 → 로그에 흔적이 없던 이유. 검사기 오류 아님.
- 선워드·버민타이드·농장+·궁정+는 Workshop 판이고, 정적 검사는 노말 모드모음 사본(nm_*)으로 함 → 판 차이로 일부 불일치 가능(버민타이드 2건이 그 예).
