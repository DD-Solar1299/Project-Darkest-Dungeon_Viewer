# PLAN-01 보완 관리대장

2026-12-04 KST. 사용자 추천안 적용 요청에 따라 관리대장을 생성했다. PLAN-01 진행 중. 각 근거는 기존 판정표와 독립 검토 보고서에서 역추적한다. 담당은 문서 책임 영역이며 개인 배정은 미정이다. 실행 검증은 NOT_RUN이다.

| GAP | 조건 | 역사 ID | 현행 대응 | 책임 영역 | 처분 및 종료 증거 | 상태 |
|---|---|---|---|---|---|---|
| GAP-001 | Revision/change reason | HERO-P016, LOC-P009 | PLAN-001 변경관리; v1.1 변경 이력; PLAN-001 | 변경관리 | 문서 revision·변경 이유·영향·승인 연결 및 VIEW-P156~161 반영 | OPEN |
| GAP-002 | Dropdown roster filename | HERO-P019, VIEW-P040 | HL-002/D-08; REQ-HERO-010~012; REQ-HERO-010~012 roster Portrait | Viewer/Resource | 출처·영웅·스킨·상대경로 및 누락 fallback의 개별 AC | OPEN |
| GAP-003 | Skin roster portrait filenames | VIEW-P063, VIEW-P064, VIEW-P065 | REQ-HERO-030~033 | Viewer/Resource | 스킨별 동일 basename과 출처 충돌을 개별 AC로 연결 | OPEN |
| GAP-004 | Top portrait/name/skin selector | HERO-P033 | REQ-HERO-010~012/030~033 | Frontend | 기능 제공과 배치 결정의 승인 범위 확인 | OPEN |
| GAP-005 | Palette/skin merge | HERO-P040 | HB-003/004/U01/010; HD-001/004/005; HSET-014 | Skin | 팔레트·병합 원문 및 HS 개별 AC·TV 연결 | OPEN |
| GAP-006 | Save record links/missing values | HERO-P098, BUILD-P015 | HB-010/006; HB-010/006; §6; HV-RESULT-002 | Build/Save | 링크·누락 금지·저장/계산 구분·전달의 독립 AC | OPEN |
| GAP-007 | Edit/Preview behavior | HERO-P145, SETTING-P040 | SET-09 Edit/Preview; SET-09 | 공통 UI 편집 | Edit 경계/Hover/팝업 및 Preview 보조 표시 제거 AC | OPEN |
| GAP-008 | Editor vs game hierarchy | HERO-P146, SETTING-P041 | SET-09 계층; HSET §8; SET-09; §8 | 공통 UI 편집/Export | 편집기 그룹과 게임 파일 매핑 및 미지원 출력 차단 AC | OPEN |
| GAP-009 | Viewer localization fallback | VIEW-P042 | REQ-HERO-010~012; LOC 기존 기준 | Localization/Viewer | UI/게임 fallback 적용 범위와 Viewer 호출 AC | OPEN |
| GAP-010 | Description field contract | BUILD-P010 | HB-008; HB-002/007 | Build/설명 | 설명 필드별 존재·부재·관련 링크 표시 AC | OPEN |
| GAP-011 | Shared vs hero UI scope/conflicts | SETTING-P025, SETTING-P042 | §8; SET-09; SET-04/08/09; §5/8 | UI 편집/Validation | 공용/영웅별 적용 범위·충돌 검증 AC | OPEN |
| GAP-012 | Editor search/filter specifics | SETTING-P036 | SET-09 | UI 편집 | 이름/ID 검색 및 문자/이미지/변수/Tooltip 필터 AC | OPEN |
| GAP-013 | Codex related hero navigation | CODEX-P005 | HD-002/U02/U03; 공통 Viewer | Codex/Navigation | 등록 관계 대상 영웅 이동과 복귀 상태 AC | OPEN |
| GAP-014 | HERO-VIS source and HERO-010 ownership | HERO-P011 | 공통 추적표 HERO-001~010/HERO-VIS | 요구사항/영웅 책임 | HERO-VIS 각 원문 확보 및 HERO-010 조회/편집 필드 책임 결정 | OPEN |
| GAP-015 | Source reuse/license/Save parser | HERO-P100, HERO-P122, BUILD-P017, SETTING-P017 | HV-TECH-008; HSET §8; HSET §8; §7 SAVE-01~09; §8 | 참조 소스/Save | 소스별 버전·허가·호환성, Save 파서 범위 별도 증거 | OPEN |
| GAP-016 | Localization mapping and generation precedence | LOC-P016, LOC-P017 | LOC-009/010/011/019/020; XML 처리 기준; LOC-004/018/020; 알고리즘 초안 | Localization | 키/복수 대사/출처 충돌 검증과 후보 생성 우선순위 각각 처리 | OPEN |
| GAP-017 | Common description component/Rank Indicator | BUILD-P011 | HB-008; HV-DESC-001~008; §6 | 공통 UI | 컴포넌트 후보 계약 및 Rank Indicator 승인 범위 | OPEN |

## 종료 조건 점검

| 조건 | 현재 판정 | 남은 증거 |
|---|---|---|
| 대상 버전·범위 고정 | PARTIAL | 42개 범위 검토, 237개 원문 연결 잔여의 개별 처분 |
| 승인 조건 보존 | PARTIAL | 대체24/제외2, 문구 일치19 및 나머지 조건 전수 의미 검사 |
| AC·TV 양방향 추적 | PARTIAL | 808개 후보의 조항별 AC·TV 및 무번호 조건 검증 |
| 공통 책임 및 쓰기 경계 | PARTIAL | HERO-010, UI 공용 범위, 개별 차단·해제 조건 |
| PLAN-01 최종 검토 | OPEN | 위 항목 완료 후 종료 판정. PLAN-02 착수는 사용자 별도 지시 |

## 적용한 정정

VIEW-P032 원본 보호 근거, HERO-P133/SETTING-P028 SET-10 위임 결정을 판정표에 반영했다. AP-07 문구 정정은 완료했다. AP-01~06은 원문·조항별 전수 확인이 남아 있다.

[독립 검토 및 근거](PLAN-01-CODEX-REVIEW-SUPPLEMENT-2026-12-04.md)

## 2026-12-04 잔여 추적성 재대조 결과

현재 단계 PLAN-01, 종료 판정 OPEN.

- 808개 후보 전부의 행을 생성하고 기존 AC 문서 9개와 재대조했다. 직접 ID 행 736개를 확인했으며 처분별 집계는 직접 행 검토 735, 그룹/언급 16, 개별 AC 연결 미확정 54, v1 제외 2, 번호 공백 1이다. 연결은 후보 근거이며 의미 승인 또는 시험 통과를 뜻하지 않는다.
- 원문 미연결 237개 중 45개 문서 URL을 회수해 인벤토리에 반영했다. 전체 1,392개 중 문서 위치 연결 1,200개, 미연결 192개다. 192개를 ID·유형별로 기록했다.
- 범위 검토 42개를 재처리했다. REPORT 현행 원문에서 RPT26개의 v1 제외/v2 Proposed를 직접 확인했다. EXP-CUR10/QUIRK6은 기준선에 따라 전용 상세 v2, v1 필수 데이터 참조 유지로 기록했다.
- 대체24/제외2 전부의 역사행을 재검사표에 보존했다. Vector, GIF, TXT/JSON, Build 책임, 관계 자동 생성 등의 변경과 유지 조건을 명시했다. 나머지 복합 조건의 개별 AC 의미 대조는 OPEN이다.
- 기술 검증 참조가 없는 행은 적용성 검토 대기다. 실제 실행 상태 NOT_RUN. 조항별 의미 전수 검토, 미연결 원문192개, 개별 AC54개와 TV 적용성 검토가 PLAN-01 종료 전 남아 있다.

[808개 후보 AC·TV 표](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/docs/plan-01-traceability/docs/architecture/PLAN-01-808-AC-TV-RECONCILIATION.md)
[원문 및 범위 처분표](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/docs/plan-01-traceability/docs/architecture/PLAN-01-SOURCE-SCOPE-RECONCILIATION.md)
[대체·제외 26행 재검사](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/docs/plan-01-traceability/docs/architecture/PLAN-01-SUPERSESSION-RECHECK.md)
