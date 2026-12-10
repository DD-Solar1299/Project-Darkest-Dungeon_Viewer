# SDD 요구사항·설계 통합 — 현행 작업용 v0.1
2026-12-09 KST / R1~R6 1차 통합 사이클 및 범위 정합성 검수 종료 / Alpha 우선 / 전체 계약 PARTIAL. 기존 승인 원문과 고정 증거의 파생 조회 문서, 새 승인 기준선 또는 새 요구사항 등록부 아님. V1 승인 조항·PLAN01~10의 공통 계약과 기능 범위를 우선 통합하고 V2~6은 개정 및 적용 경계만 관리한다. 원문·ID·검증 상태·기존 Tasks 불변. 단일 활성 조회 요약 + 정확한 출처; 상세 ID 원문은 기존 Inventory/DB/문서에서 조회. 본 파일은 추가 작업 추적 단위가 아니며 이후 같은 파일을 개정한다.

## AI 운영
작업 대상 버전과 기능 → 아래 관련 절 → 필요할 때만 원문 ID/Revision/승인·AC/TV/실제 증거 확인. 충돌 시 명시 승인된 대체 조항을 우선; 불명확하면 OPEN, 임의 병합·추론 금지. 변경은 해당 버전 원문과 영향을 받는 공통 계약만 수정한 뒤 통합 조회를 갱신. 완료 선언은 문서/기술/구현/실제 수락을 구별. 작업 현황은 W14/W43 기존 범위로만 관리하고 새 세부 작업 ID·DB·페이지를 만들지 않는다.

## R6 — 통합 정합성 검수 및 종료 판단

2026-12-09 KST. **1차 통합 본문 작성 및 범위 정합성 검수 종료 / 전체 Master Design 및 개별 추적 PARTIAL.** 기존 승인 원문·Revision·기술/권리·실제 수락·Tasks 권한을 변경하지 않는다. 이번 검수의 기준 고정본 23ce3288b2bba584d9657c6a726d6db980d58635. 원문 전체의 의미 검수나 실제 제품 시험은 아님.

### 현행 조회 진입점
| 작업 | 필요한 위치만 조회 |
| --- | --- |
| 제작자 현황/출시 판단 | [WORK-AREA-001](https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac) |
| 기능·버전·수락 기준 | [Master Requirements](https://app.notion.com/p/430c68f5db4c81e09590d863c53212b2), [기존 Inventory/추적](https://app.notion.com/p/431c68f5db4c818c8129e40ad5d21528) |
| 상위 정책·계약 색인 | [Master Plan/Design Inventory](https://app.notion.com/p/431c68f5db4c8149b60bd490f1d9c111) |
| 데이터·API·저장 | [Common Detail Design 02](https://app.notion.com/p/431c68f5db4c81778404edba9c9250d3) |
| UI/Route·언어 | [Common Detail Design 03](https://app.notion.com/p/431c68f5db4c8157b5aaee0a1f52b5fd) |
| 버전 고유/확장 계약 | [Version Plan 04](https://app.notion.com/p/431c68f5db4c810b85a1c172cafa5ac0) |
| 권한·진단·검증·인계 | [Common Detail Design/Verify 05](https://app.notion.com/p/431c68f5db4c815fb97fe20b57f0793b) |
| 실제 구현 | [TASKS-001](https://app.notion.com/p/42ec68f5db4c81b39cffe0071550cd8b) 및 해당 PR/CI |

최상위 두 통합 정의서의 현행 고정본을 우선. 하위 R1~R5 커밋은 해당 절의 작성 시점 증거이며 최신 전체 상태를 의미하지 않는다. 10만 자 이상인 이 GitHub 통합본은 고정 인계 자료이므로 매 작업마다 전부 읽지 않고 위 영역/원문 절을 선택한다. Common Detail Design의 공통 계약은 버전별로 복제·재승인하지 않는다. 새 DB/페이지/작업 ID 불필요.

### 확인 결과와 범위
| 점검 | 확인 결과 | 남은 한계 |
| --- | --- | --- |
| 저장 근거 | R5 고정본 내 64개 고정 commit/path를 22개 Git tree에서 확인, 누락0, truncated0 | 파일 존재 검증이지 모든 본문·인용의 의미 검증 아님 |
| Notion 구조 | 제작자 관리표·Master/두 통합 정의서·하위 9페이지 총13개 직접 조회, 4개 기존 연결 DB 유지 확인 | 모든 80개 Notion 원문 링크/Registry 행 전수 검수 아님 |
| 요구사항 | 기존 R2 808/805·757 anchor·601 선정 원문·93 V2 등록 부분집합, 예외 보존 | 나머지 개별 의미/Revision/AC/TV·실제 시험 |
| 공통 설계 | MP02 40모듈/97간선, B02 125 raw/120 unique, 15 DTO/16 nested 이름 모두 존재, B03 11+4 index·8 journal 상태·6 진단 후보 이름 모두 존재 | 실제 AST/DI/dispatch 및 타입/DDL/권한 승인·구현/실증 |
| 버전 | B06 V2 7계약/V3 13영역, P09 104행/49·55 및 신규 V3 Route 6개 연결, V4 96/96/40·V5 35/35/17·V6 24/24/14 기준선 확인 | V4~6 후속 요구사항 전수/물리 Plan, V2/V3 실제 predecessor 및 B07~09 |
| 수락 | API-COM COM-AC01~12 원문 역할과 R3/R5 분류 확인, R5 PR76/66 실제 CI 범위 유지 | 독립 QA·제품 AC/TV·UAT·권리·실제 출시 미완 |
| 정합성 개선 | 현행/과거 고정본과 종료 표현 구분, 출처 탐색 순서와 게임 적용 순서의 분리 명시 | 개별 계약의 전체 의미 감사 아님 |

R1/R2 PARTIAL; R3/R4/R5 1차 실내용 통합 완료(각 전체 계약은 PARTIAL); R6 범위 정합성 검수 수행 및 1차 통합 사이클 종료 가능, 전수 의미 감사 PARTIAL. W14/W43 부분 완료, W33 상시 유지. 기존 H01~34 및 B01~09 owner/exit를 변경하지 않고 잔여를 해당 기능 Plan/Tasks/Verify에 귀속. V1 개발/독립 기술 검증 병행, V2/V3 FULL TASKS NO-GO·제한 후보 별도 승인, V4~6 독립 상세 Plan/연구. R5 자동화 최신 실행 조회 실패와 PR merge checkout tree 미확인 한계 유지. 이번 신규 제품 시험·CI/코드/main·승인·정식 ID 없음. 별도 R7/전수 반복 감사 작업을 생성하지 않으며 실제 소비 기능에서 미완 계약/추적을 확인·보완한다. 전체 Master Design 종료 또는 출시 승인은 별도 증거에 따라 판단.

## R1 — Alpha 활성 권위·Revision 확인 (2026-12-09 KST)
범위 검수: PLAN01~10 상위 승인 기록 10/10 및 MP02~09 고정 문서 8/8 재조회, 주요 Registry 개별 페이지 속성 확인, B01~06/P09 7개 고정본 조회. 전체 DB 행·개별 ID/AC/TV·역사 원문 및 후속 버전 전수 권위 검수 아님. 기존 W14/W43만 관리.

### V1 승인 Plan과 적용 기준
[PLAN-001 v1.1](https://app.notion.com/p/42bc68f5db4c812490dfef16ad798921) 속성 Draft/미검증과 12-06 본문 사용자 승인 10/10 조건부 종료는 별개. [V1 기준선 v1.0](https://app.notion.com/p/42bc68f5db4c81f6a45ce87311708a68) Confirmed/검증 필요, FIX15/29와 착수 범위 동결 유지.
| Plan | 승인 원문 | 적용 기준 |
| --- | --- | --- |
| PLAN01 | [목표·추적](https://app.notion.com/p/42cc68f5db4c81c3a0a8e18a5965eea8) | 기존 기능/AC/TV 참조 유지 |
| PLAN02 | [아키텍처](https://app.notion.com/p/42cc68f5db4c81a09e92e89e1ba9928e) | D01~08, 40/97 |
| PLAN03 | [데이터 기반](https://app.notion.com/p/42cc68f5db4c81bbbdfec29e96f46a4f) | Source/Parser/Index/LOC/Relation/Resource |
| PLAN04 | [서비스·인터페이스](https://app.notion.com/p/42cc68f5db4c81fab52dffba322e70a9) | A05→A04-only, I01 CLOSED/I02~08 OPEN |
| PLAN05 | [공통 UI](https://app.notion.com/p/42dc68f5db4c8132be91cec79caa1b5c) | 12-07 Figma 보류, UI 수락 별도 |
| PLAN06 | [Workspace/Validation](https://app.notion.com/p/42dc68f5db4c8130ac1ce37734e80dc6) | D08-A/B, A01 실제 저장/복구 |
| PLAN07 | [영웅](https://app.notion.com/p/42ec68f5db4c8182b30bc3cbf1b9e25d) | HD-U01, OSS-R02/R05 제한 증거 |
| PLAN08 | [도구](https://app.notion.com/p/42ec68f5db4c81f194bbf180bc5ee91f) | 63 적용/2 제외, PPT 제공 완료 |
| PLAN09 | [Export/MCP](https://app.notion.com/p/42ec68f5db4c814f91d7e7786b864249) | 출력 분리·MCP OFF·명시 승인 |
| PLAN10 | [통합 인계](https://app.notion.com/p/42ec68f5db4c817b8452db66b5c4a160) | 조건부 종료 및 기존 Tasks |
[D01~08 PLAN02-10](https://app.notion.com/p/42dc68f5db4c8141b90af7b4fec43202), [PLAN05-10](https://app.notion.com/p/42dc68f5db4c813eac68e15fe0ab83a3), [PLAN06-09](https://app.notion.com/p/42dc68f5db4c81e4b008f6ab8e5740d7), [TASKS-001](https://app.notion.com/p/42ec68f5db4c81b39cffe0071550cd8b) 실제 소비 계약 및 검증 근거. 승인 원문을 대체하지 않는다.

### MP02~09 논리 권위 (실제 물리 승인 아님)
| MP | 고정 원문 | blob | 적용 경계 |
| --- | --- | --- | --- |
| MP02 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/ade8e25dfc9a8e0a00fe1552f6ce7b6be95df24a/docs/architecture/MP-02-INTEGRATED-ARCHITECTURE_v0.1.md) | 0079c2d2cd345a8f7dce437195bc6e2225c0c941 | 40/97 논리 |
| MP03 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/7facca2e20eda397582b041577c617007fda31e5/docs/architecture/MP-03-INTEGRATED-DATA-ARCHITECTURE_v0.1.md) | 4ddab295fd242b035a26f01b98821ff32c6e49c4 | 22 데이터 계약 |
| MP04 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/1a7887564db885a329eea28659b2e583709a3ee6/docs/architecture/MP-04-INTEGRATED-RELATION-ARCHITECTURE_v0.1.md) | 5b3ef340ef54f74991d929e49d5e2db2bc4dc305 | 관계/의존/영향 분리 |
| MP05 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/7a92286a7fcc3128ad2d4e817eb0037ced0e9788/docs/architecture/MP-05-INTEGRATED-SERVICE-ARCHITECTURE_v0.1.md) | 157ac997be72abfbe2d31359d14faa4ca4ef0d1e | 20 서비스·DI 별도 |
| MP06 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/1533880e79a6c2080f3663d58037a55da91f4650/docs/architecture/MP-06-INTEGRATED-UI-UX-ARCHITECTURE_v0.1.md) | ade2ebe8fba58c2af937ff9873276a3ac234403f | 버전 UI, 후속 NAV/P09 우선 |
| MP07 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/7afd8469251ed1d24efc2e7dd5b40ecb0d899315/docs/architecture/MP-07-INTEGRATED-WORKSPACE-ARCHITECTURE_v0.1.md) | ff4cee6ef07a9754d9f8ecc567048c79c7508a76 | 단일 pointer/owner |
| MP08 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/d60ddf22f4d9e61c948df9a79d736c0baf506369/docs/architecture/MP-08-INTEGRATED-VERSION-COMPATIBILITY_v0.1.md) | 48df6322c7378c7ad5aedd6953a98e14a4aad755 | 13 이관 데이터군 |
| MP09 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/cf33a53f266fc4e414f960d0a9e8a34de432d620/docs/architecture/MP-09-LOGICAL-DESIGN-CLOSURE_v0.3.md) | b4d0e4520f17df4576ae8a1d691ab2b4084906a5 | G13 784/G14 93, 정식 추적 OPEN |
MP01/10~12 기존 색인 유지. 전문 의미 전수 재검수 아님.
### 후속 상세 계약의 적용 제한
| 계약 | 고정 참조 | 상태 |
| --- | --- | --- |
| B01 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/6f0f383360fde46450cbd1d63961714efa46a297/docs/architecture/B01-V2-REGISTERED-LEAF-TRACE-AND-AC-ROLE-REVIEW_v0.1.json) · 8cd718cbbc46c0eee097159842e2ba5f2653d23e | leaf·조건 추적 부분 완료 |
| B02 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/6f0f383360fde46450cbd1d63961714efa46a297/docs/architecture/B02-V2-V3-PORT-AND-NESTED-DTO-CONSOLIDATION_v0.1.json) · 384e580dc89c63b58a8bf903f9242a579f80fb7a | API/DTO 실제 binding OPEN |
| B03 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/6f0f383360fde46450cbd1d63961714efa46a297/docs/architecture/B03-V2-V3-PERSISTENCE-TRANSACTION-AND-MIGRATION-CONTRACT_v0.1.json) · c37e5f5d692742e1e6be597c0f68064da4e86415 | 저장·이관 실증 OPEN |
| B04 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/6f0f383360fde46450cbd1d63961714efa46a297/docs/architecture/B04-V2-V3-I11-EXTERNAL-ADAPTER-AND-EXCHANGE-OWNERSHIP-CONTRACT_v0.1.json) · 400e1d78cfffc497034edec0916025aa6801b403 | I11 owner 후보/실제 연동 미승인 |
| B05 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/6f0f383360fde46450cbd1d63961714efa46a297/docs/architecture/B05-V2-V3-I12-TRUST-ADDON-DIAGNOSTICS-AND-LOG-WRITER-CONTRACT_v0.1.json) · 1b931c0959262fabad6dda417e38aed79ae1ec22 | I12 trust/broker/writer 미승인 |
| B06 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/6f0f383360fde46450cbd1d63961714efa46a297/docs/architecture/B06-V2-V3-ACTUAL-PREDECESSOR-CAPABILITY-AUDIT_v0.1.json) · f32c2aeef05f8bcd9294a5f8b2cd26faffdc0929 | 이전 main/CI 시점 증거, 실제 능력 OPEN |
| P09 | [원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/6f0f383360fde46450cbd1d63961714efa46a297/docs/architecture/P09-V2-V3-ROUTE-UIUX-AND-SERVICE-INTEGRATION-CONTRACT_v0.1.json) · 94bce4b0332b25365c6642762cf472fdf98f770f | 49/55·130방향, 동적/미해결25·보류8 |
B02~05 승인된 대상 버전·권한·실증 전 V1 자동 소급 금지. V2 10/10·V3 13/13 논리 종료, 전체 Tasks NO-GO.

### 충돌/역사 표시의 현행 처분
| 관측 | 적용 기준 |
| --- | --- |
| PLAN-001 속성 Draft vs 본문 승인 | 설계 승인 10/10과 문서/제품 검증 별개, 속성 불변 |
| 과거 V1 대분류 도감 포함 | V1 기준선 최신 정정: 대분류 도감 제외, 영웅 도감 유지; 필수 참조 유지 |
| A05→A07 최대 허용표 vs 실제 검색 | D01/D04 및 PLAN04 승인 A05→A04-only; 최대 허용표 유지 |
| Figma 필수 인계 | PLAN05 12-07 보류 결정 우선, 실제 UI/Qt/UAT 별도 |
| PPT 미제공/만화 별도 제출 필수 | PLAN07~10 최신 정정: PPT 제공 완료, HD-U01 정책 승인, 실제 형식/권리/복구 검증 유지 |
| V1~V3 일괄 동결 | [V2 기준선](https://app.notion.com/p/42dc68f5db4c81b7b706c6093105d2db), [V3 기준선](https://app.notion.com/p/42ec68f5db4c81608d32f62b200981b0) MP-CR-03 v0.2: V1/착수 범위 동결, 미착수 승인 개정 허용 |
| V3 기준선 속성 설명 259/359/136 | 최신 본문 EXT R002 265/365/141; 이전 숫자 역사, 원본 속성 변경 없음 |
| OSS-R01~08 vs 통합 R1~R6 | 별개 작업; 연구 결과를 승인 게임 공식/기능으로 승격 금지 |

### 실제 구현 증거 최신 delta
main 92377af33b4f2e64ed998dd6e39f93f56f42882d, PR74 merge 15:04:53 KST, exact PR74 head c144a87ef9e2ebfb438eb77d9d1b66ca4cb113e9 및 tree f2c739bbe40aefb3b736870fc60c21e59cb1b58d 일치. [CI120](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/actions/runs/48240465016) job148085965339 원시 로그 checkout 3f5f91a merge head into b6a85648fe3d6e42afc0b32c8cf50ea14eaab370, 429 passed in 40.93s. PLAN07 기록 dependency/import/compile/Qt/wheel/install 성공. PR71 parser 모호 경계, PR72 Skill→Effect→Buff 제한 근거, PR74 raw declaration 설명 병합. 고급 Tooltip/실제 효과·계산·전체 corpus 수락 아님. PR66 최신 상태 직접 재확인하지 않음; B06 증거는 역사. T05-05 부분, T06~08 전체 수락 미입증; A01~06/7위험/RIGHTS 유지, 최신 전수 검증 R5/B08. 신규 CI/제품 시험0.

### 범위 판정
R1 Alpha 첫 묶음 완료, 전체 R1 및 W14/W43 부분 완료. R1 나머지 Registry 행·중복/미색인 링크·개별 Revision 및 Beta 적용 변경은 R2 활성 Inventory/trace 작업과 기능 단위로 이어서 검수. R3 공통 물리 계약, B07 관련 계약 정리 후 병행 가능. R4~6 출시 우선 순서 유지. 이전 통합본의 제작자/AI 관리 구조 및 연구·언어 연결(6f0f383) 보존. 기존 승인 원문, 기존 DB 행/속성, 코드/main, Tasks 불변. 새 문서·파일·ID 없음. AI 선정 범위의 권위 검수이며 전수 독립 감사 또는 사용자 새 승인 아님.


## 요구사항 — V1 Alpha 승인 범위
V1 및 실제 착수 범위 동결. V1 대분류 도감·몬스터·골동품·던전·마을 전문 기능은 제외(필수 참조 및 메뉴는 유지), 영웅 도감 포함. 2026-12-03 승인 및 2026-12-06 동결. 아래는 V1 승인 기준선의 주요 범위/영웅 세부 기준에서 추출(원문 URL 유지, 표시 태그만 변환).
## 요구사항 기준 및 원문

| 영역 | 현행 요구사항 | 원문 |
| --- | --- | --- |
| 공통 | 원본 4개 출처 및 Save 읽기 전용; Workspace만 편집; 명시 승인 Export | [SDD-CORE-001 — 프로젝트 공통 원칙 — v1.0](https://app.notion.com/p/41cc68f5db4c811dbe02f4052abffb36) |
| 프레임/UI | T-01~11, S-01~12, H-01~09, B-01~09; 메뉴/상태/검색/언어/설정/종료, 이전 화면 복원 | [UI-MASTER-001 — 프로그램 전체 UI 프레임 — v1.1](https://app.notion.com/p/419c68f5db4c8102ad33cfa98ef1edc1) |
| 데이터 경로 | P-01~32, SRC-001~004; 자동 탐색, 중복 경로 차단, 독립 오류 처리; 기본 게임/로컬/Steam/User Custom/Workspace/모드 내보내기 | [REQ-COM-001 — Source 및 공통 Viewer 요구사항 — v1.0](https://app.notion.com/p/418c68f5db4c81b09b91cbb019176dee) / [SDD-DS-001 — 데이터 소스 등록 및 탐색 — v1.0](https://app.notion.com/p/41cc68f5db4c81e0b700d7274fe7ac87) |
| 검색·즐겨찾기 | Q-01~52; 문장 강조, 범주 및 정확한 RecordRef 이동; 번역 별도 UI, 모드 관리 독립 필터; 현재 페이지 등록/재클릭 해제, 전체/메뉴/데이터 탭, Pin 독립 | [REQ-COM-002 — 화면 공통 상태·검색·즐겨찾기 — v1.0](https://app.notion.com/p/418c68f5db4c81368988e0e6378cd8a8) |
| 설정 | CFG-01~09, UI/게임 언어 독립, 경로/검색/Workspace/로그/단축키/외부 링크/MCP | [UI-MASTER-001 — 프로그램 전체 UI 프레임 — v1.1](https://app.notion.com/p/419c68f5db4c8102ad33cfa98ef1edc1) |
| 서비스 | Source/Scanner/Parser/Index/Search/Viewer/Localization/Relation/Navigation/Resource/Workspace/Validation/Export 등 공통 책임; 동일 ID 복수 출처 보존, 근거 및 revision | [API-COM-001 — 공통 Viewer Service 계약 — v1.0](https://app.notion.com/p/418c68f5db4c818c96ecf0c0581f5def) / [DATA-001 — 공통 데이터 모델 — v1.0](https://app.notion.com/p/418c68f5db4c8120805ec33a3a862dad) |
| MCP | MCP-001~015/C01~12/T01~10; 기본 OFF, 외부 AI, 동일 서비스, 명시 승인, 자체 채팅 제외 | [SDD-MCP-001 — 외부 AI 연동 요구사항 — v1.0](https://app.notion.com/p/42ac68f5db4c819f9672dd39f814921d) |
| 영웅 | 목록/뷰어/구성/도감/스킨/설정 6개; 가상 계산과 실제 편집 분리 | [REQ-HERO-001 — 영웅 공통 요구사항 — v1.1](https://app.notion.com/p/42ac68f5db4c8125a96bdad453fb2049) / [COMMON-HERO-001 — 영웅 공통 데이터·서비스 설계 — v2.0](https://app.notion.com/p/42ac68f5db4c81569ac7f88ebeb76f79) |
| 도구 (Tools) | 번역 도구·모드 관리·모드 생성·내보내기 4개 소분류. 아래 4개 행의 상세 요구사항 적용 | REQ-LOC-001 / REQ-MOD-001 / SDD-MOD-BUILDER-001 / SDD-DOC-004 |
| 번역 | LOC-001~027; 최소 조회/생성/수정/검증/저장 P0, 고급 기존 우선순위, 외부 AI 후보 검수, 내부 API 제외 | [REQ-LOC-001 — Localization 기능 요구사항 — v1.1](https://app.notion.com/p/425c68f5db4c81f4918ff2787d216af8) |
| 모드 관리 | MODMETA-001~002/MOD-001~005/ADV; 목록/태그/Diff/충돌 후보/순서 계획, 실제 적용과 분리 | [REQ-MOD-001 — Mod Manager 및 설정 모드 요구사항 — v1.0](https://app.notion.com/p/418c68f5db4c81e2bd5df2d5e7bd7cc9) |
| 모드 생성 | MB-01~20; 명시 저장 자동 등록, 병합/분리 새 Workspace, 의존성/검증/직접 Export | [SDD-MOD-BUILDER-001 — 모드 생성 요구사항 — v1.0](https://app.notion.com/p/42bc68f5db4c81df84b2c21e9d959351) |
| 내보내기 | PPTX/XLSX/DOCX/TXT; 범위/템플릿/검증/실패 표시, PDF/MD 제외; Custom Mod 별도 | [SDD-DOC-004 — 다중 형식 Export — v1.0](https://app.notion.com/p/41cc68f5db4c8106bb3eef466c99a043) |
| Workspace | W-01~26, IMP-001~007; User Custom 보관 후 Workspace 편집, Skip+알림, 복구 초안과 명시 저장 분리, 정상본 보호 | [REQ-EDIT-001 — Workspace·Import·Export 요구사항 — v1.0](https://app.notion.com/p/418c68f5db4c811cae07d792f293d8c2) / [SDD-WORK-001 — Workspace Copy 및 Export — v1.0](https://app.notion.com/p/41cc68f5db4c815dad90f2931cf3eb83) |

## 영웅 세부 기준

- [SDD-HERO-LIST-001 — 영웅 목록·영웅 카드 요구사항 — v1.1](https://app.notion.com/p/42ac68f5db4c810bbbc1e2c39a0789c1)
- [SDD-HERO-001 — Hero Viewer 요구사항 — v1.1](https://app.notion.com/p/42ac68f5db4c8136ae2ac5e04f173926)
- [SDD-HERO-BUILD-001 — 영웅 구성 요구사항 정의서 — v1.0](https://app.notion.com/p/42ac68f5db4c810cb520f5f6ea9b738c)
- [SDD-HERO-CODEX-001 — 영웅 도감 요구사항 정의서 — v1.0](https://app.notion.com/p/42ac68f5db4c818eb386e7b42c009ae7)
- [REQ-HERO-SKIN-001 — 영웅 스킨 요구사항 — v1.0](https://app.notion.com/p/42ac68f5db4c816b8767deef19534586)
- [영웅 설정 — SDD 요구사항 정의서](https://app.notion.com/p/42ac68f5db4c81979413d14d06016adc) 스킬 launch/target 1~4 및 조건, 전투 결과와 가상 구성, 실제 파일 편집 분리. Spine runtime 및 계산식 검증 전 확정 결과 표시 금지.

Steam 빌드 `27064903`에서 확인한 영웅·DLC·Workshop의 화면별 입력 파일, 연결 키, 실제 값은 [DATA-002 — 게임 파일 구조 및 Parser 입력 — v1.0](https://app.notion.com/p/418c68f5db4c813d9fb7ddcec37d12e0)의 「실파일 입력 및 화면 매핑」을 적용 근거로 사용한다. 승인된 수락 기준의 통과 여부는 구현·게임 검증에서 판정한다.

## R4 — Version Plan: 재사용·확장·신규 및 적용 경계

2026-12-09 KST. 기존 승인 원문 보존, R1~R3와 함께 기능별 선택 조회. R4는 기존 W14/W43 범위 내 실내용 통합.

### 통합 적용 규칙

R4 Version Plan은 공통 계약을 재정의하지 않고 실제 버전별 사용 책임을 정리한다. 승인 범위/논리 설계/물리 후보/실제 구현·시험은 독립. 공통 원문은 [설계 02 데이터·API·저장](https://app.notion.com/p/431c68f5db4c81778404edba9c9250d3), [설계 03 UI/Route/언어](https://app.notion.com/p/431c68f5db4c8157b5aaee0a1f52b5fd), [설계 05 권한·검증](https://app.notion.com/p/431c68f5db4c815fb97fe20b57f0793b) 및 본 파일 R3 계약. 기존 PLAN/REQ/AC/TV/Revision·권리/안전 원문 우선. 아래 재사용/확장/신규는 R4 관리 분류이지 정식 요구사항·새 module/edge/실행 승인 아님.

| 분류 | 판정 | 관리 방식 |
| --- | --- | --- |
| 재사용 | 기존 의미·권한·데이터/서비스 경계 동일 | 현행 ID/Revision 참조, 적용 범위·선행 검증만 기록 |
| 확장 | 기존 기능/계약에 버전별 능력·필드·문맥 추가/변경 | 기존 ID 및 승인 overlay 참조, 호환·이관·회귀 조건 명시 |
| 신규 | 기존 기능에 없는 사용자 가치/도메인 책임 | 해당 버전 고유 요구·설계만 관리; 신규 module/edge/DB 여부는 별도 설계/승인 |

V1 및 착수 범위 동결(MP-CR-03 v0.2); 미착수 V2~6은 승인 개정 허용, 실제 구현 착수 시 고정. Alpha V1 전체 승인 범위, V2 중간 이정표, Beta 누적 V1/V2/V3. V4~6 별도 후속; 이후 버전은 아래 확장 규칙. V2/V3 FULL TASKS NO-GO, 기존 제한 후보는 별도 사용자 승인 전 미착수. 기존 V1 Tasks 및 기술 검증 계속.

### V1 — Alpha 승인 기준 및 최초 소비

권위: [V1 기준선 v1.0](https://app.notion.com/p/42bc68f5db4c81f6a45ce87311708a68) · [PLAN-001 01~10 10/10 승인](https://app.notion.com/p/42bc68f5db4c812490dfef16ad798921) · [TASKS-001](https://app.notion.com/p/42ec68f5db4c81b39cffe0071550cd8b). FIX15/29 및 D01~08/D08-A/B 유지. R2 등록724와 후보808/활성805는 서로 다른 분모. V1 메뉴 9/51은 전체 실제 활성 범위 아님. 아래 고유 초기 제품 범위 외 나머지 전문 콘텐츠는 참조만, 대분류 도감 제외 및 영웅 도감 유지.

| 기능 범위 | V1 적용·고유 설계 | 공통 계약/게이트 |
| --- | --- | --- |
| 데이터 파일·공통 Viewer | 4종 원본 등록/정확 출처 및 Workspace·출력, 검색·즐겨찾기·Pin·설정 | R3 A01~A12, Index/Route; source/identity/LOC 실제 검증 |
| 영웅 6개 | 목록·뷰어·구성·도감·스킨·설정; virtual build와 편집 분리; HD-U01/X01 현행, HS18/19 내부 계획·파일 근거 | PLAN07; A06/A07/A08/A12, A13/A14/I08, A11/I11 앱 라이브러리; 실제 계산·Spine·파일 보호 |
| 번역 도구 | LOC-001~027 중 LOC014 제외, 지원 형식 및 실제 검증 범위만; 독립 메뉴 유지 | A07→지원된 Workspace 변경, LOC2 A04; 새 V2 Resource Manager UI 금지 |
| 모드 관리/생성 | MODMETA/MOD/ADV(ADV004 제외), MB01~20, diff/order plan≠실제 적용, 저장된 Workspace만 등록 | PLAN08; A15/A16/A13/A14, 실제 package/load order 미확인 |
| 내보내기·MCP | Custom Mod와 PPTX/XLSX/DOCX/TXT 분리; MCP001~015 기본 OFF, 로컬 명시 승인 | PLAN09 A17/I09 A18/I10 I13; 지원/권리/안전 gate |
| 미지원 전문 영역 | 몬스터/골동품/던전/마을/대분류 도감 상세 V2, V1 필수 참조만 | 정확 ref/미지원 사유, V2 Route 강제 이동 금지 |

실제 상태: R3 확인 main 81e21c07e6b7ed2a9e4f441281ff7e138d186443, PR76 병합; LOC_FILES/LOC_DIAGNOSE 읽기 진단, CI122 기존 PR 450 PASS 기록. B06 당시 17 묶음 1 제한 검증/12 기반/3 제품 미구현/1 검증 필요는 역사 분류이며 현재 완성률 아님. 메모리 I05/I08/I11/I12, A01/WRITE·실제 Save/LOC2/Spine/package/권리/제품 수락 잔여. PLAN07~09 기존 상세 본문은 본 파일 후반에 유지. V1 Tasks의 우선순위·동결·실제 수락 조건 변경 없음.

### V2 — 콘텐츠·편집·도구 확장

권위: [V2 기준선 v1.5](https://app.notion.com/p/42dc68f5db4c81b7b706c6093105d2db) · [V2 Detail Plan](https://app.notion.com/p/42fc68f5db4c814aa60ad247386e85f1) · [B06-V2-V3-ACTUAL-PREDECESSOR-CAPABILITY-AUDIT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/2e25336c9115df28d22b58830be3180cd8d6546e/docs/architecture/B06-V2-V3-ACTUAL-PREDECESSOR-CAPABILITY-AUDIT_v0.1.json). 10/10 논리 종료; DP2-03~09 7개 계약별로 공통 재사용과 신규/확장 분리. 93 등록 부분집합/57 조건(32 기능별+RPT25 그룹)/E04 50 제한+4 유지, V2 전체 formal leaf 분모 아님. G13 49×16=784 M397/O342/N17/E28. 실제 소비 PASS0은 B06 당시 판정; 이번 신규 실제 소비 검증0.

| 계약 | 적용 유형 | 버전별 고유·증분 설계 | 재사용 계약(B06) | 실제 차단 조건(B06) |
| --- | --- | --- | --- | --- |
| DP2-03 공통 UI/UX·NAV·ERR | 확장 | NAV19/ERR8, 9/49, 화면 적용 및 호환 | V1 route, task diagnostics, query | P09 actual route/dirty/migration; B03/B05 storage/identity; P08 error categories |
| DP2-04 몬스터·골동품 | 신규+재사용 | 몬스터6·골동품5; AI/출현/보상 및 상호작용/조건 | V1 source/parser/index and common Viewer | domain grammar, stats/interaction/conditions exact typed corpus, actual pages |
| DP2-05 던전·마을 | 신규+재사용 | 던전6·마을6; Quest/시설/이벤트/배치 | V1 source/relations and limited building evidence | domain models, quest/event/building relations and actual pages |
| DP2-06 도감·전문/공용 편집 | 신규+확장 | 도감9 통합, 내부 raw lookup 11 영역, 전문/공용 편집과 Loot 예외, 수동 Batch/4종 템플릿 | V1 exact read + Workspace/validation memory foundation | 12 domain pages, semantic rules and safe edits, A01 |
| DP2-07 자원·모드 관리/생성·Workspace/Export | 확장 | 자원 관리자·모드 관리/생성, Scene Composer·제작자 가이드, Workspace/Export | V1 skin/resource/Workspace/export review, XML lookup | A03/A04/A05/A01, T06/T07 actual tools, A11/P05 adapter and I09 actual package |
| DP2-08 Report·문서 출력·Save | 신규+확장 | Report/Save 수동 RO, 복수 Save·챌린지 조건부, 6 전용 템플릿, 4형식 출력 | V1 exact read/hero projection only | P04 Save decoder/identity A06 technical, A18/I10 actual output, trusted I12 and rights |
| DP2-09 공통 서비스·DTO·권한 | 확장 | B02 typed 포트/DTO, B03 저장·이관, B04/B05 owner 제한 | V1 15 observed service paths/15 read-operation members in prior P03; current bootstrap still fixed session | B01/B02 exact trace/typed ports/DI/dispatch, B03 persistence, B04/B05 owner and permission proofs |

**현행 개정 우선순위**: MEDIA R002 CSET-012(P1, 리소스 참조/복사/검사, 권리·폰트·충돌); M01 그룹/미지원 기법 구분. RES R003→R004→R005: 자원 관리자에 번역 전체 편입, 독립 번역 메뉴는 V2부터 제외; Scene Composer/통합 수정·검증은 모드 생성, 명시 최종 package는 내보내기, 제작자 가이드는 모드 생성 내부 대표 위치 및 자원/출력 문맥 링크. 외부 매니저는 P05/B04의 별도 version/schema/lock/backup/readback/권리/승인, actual config 적용≠게임 runtime. Report 분석과 A18 문서 제작 분리. NAV A~D 정확 ref/복귀 및 ERR Home 8종; R3 P09/B07 physical binding, A01~06/RIGHTS, B01~05 유지. 기존 V1과 별개로 적용하며 신규 도구/메뉴 중복 금지.
근거: [RES R005](https://app.notion.com/p/42ec68f5db4c81fd8f4ad90fe4165673) · [MEDIA R002](https://app.notion.com/p/42ec68f5db4c818d8b89e2869f5a64ff) · [NAV 매트릭스](https://app.notion.com/p/42ec68f5db4c815d99cdcc2f99529ccb).

### V3 — Beta 분석·연구·자동화 증분

권위: [V3 기준선](https://app.notion.com/p/42ec68f5db4c81608d32f62b200981b0) · [V3 Detail Plan](https://app.notion.com/p/42ec68f5db4c815f98c8d7e0d23a7691) · [B06-V2-V3-ACTUAL-PREDECESSOR-CAPABILITY-AUDIT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/2e25336c9115df28d22b58830be3180cd8d6546e/docs/architecture/B06-V2-V3-ACTUAL-PREDECESSOR-CAPABILITY-AUDIT_v0.1.json) · [P09-V2-V3-ROUTE-UIUX-AND-SERVICE-INTEGRATION-CONTRACT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/2e25336c9115df28d22b58830be3180cd8d6546e/docs/architecture/P09-V2-V3-ROUTE-UIUX-AND-SERVICE-INTEGRATION-CONTRACT_v0.1.json). FIX30+승인 overlay+EXT R002+NAV A~D+ERR, 265 REQ/365 AC/141 TV(140 활성, PH-TV15 보류), 13영역 논리 종료. 259/359/136 및 10/57은 역사. P06/P09/B06의 실제 의존성을 사용. 아래 domain별 분류는 기능 배치 관리용, 공통 engine/API 구현 승인 아님. 모든 신규 port UNBOUND, 실제 선행 능력 OPEN.

| 영역 | REQ | R4 분류 | 배치 후보(P09) | 호출 후보(P09) | 실제 선행 증거(B06) |
| --- | --- | --- | --- | --- | --- |
| COM 공통 분석 | 13 | 확장 | all supported analysis surfaces, no new menu | A06.analyze_scope | V1 identity/index baseline reusable in session; V2 typed scope/query and durable identity not proven |
| NAV 메뉴·확장 | 22 | 확장 | global P01/P02 route context | A09.resolve_analysis_route | V1 route policy reusable; V2 route/migration/dirty state and EXT runtime held |
| MA 모드 분석 | 13 | 확장 | tools.mod_manager / tools.mod_builder per C01; exact MA leaf placement review | A15.analyze_mod_difference | No active V2 Mod List/Diff/Order; A05 actual winner, P05 optional external adapter |
| DRE 데이터 관계 탐색 | 15 | 신규 | analysis.relations | A08.trace_relation_paths | Hero relationship evidence only; V2 exact domain relation/reverse graph/corpus |
| GSE 게임 시스템 탐색 | 16 | 신규 | analysis.systems | A06.evaluate_rule_scope | No effective game formula/condition evaluator accepted; V2 domain rule corpus + D03 |
| MTL 모딩 기법 도감 | 16 | 신규 | tools.mod_builder / modding_techniques | A06.review_technique | V2 creator/guide/document renderer and rights/storage not proven |
| CS 전투 시뮬레이션 | 22 | 신규 | analysis.combat; hero.viewer conditional link | A06.simulate_combat_step | Hero build projection not verified combat; V2 monster/skill and actual formulas/RNG |
| BA 밸런스 분석 | 22 | 신규 | analysis.balance | A06.compare_battle_metrics | V2 Report/metrics and comparable evidence; selected MA/GSE/CS results only when actual consumer needs them |
| PH 플레이 이력 | 26 | 확장 | report.main / play_history | A06.analyze_play_history | P04 Save manually selected observation + A06 technical actual decoder/identity, I12 trust; PH-TV15 held |
| PERF 성능 분석 | 24 | 신규 | analysis.performance plus tools.mod_manager / mod_performance; P01 A19 bridge | A19.summarize_measurements | CI is not product performance; actual repeatable measurements and A02/A03/rights per feature, PERF018 separate |
| AMM 고급 모드 관리 | 24 | 확장 | tools.mod_manager | A15.propose_advanced_order | V2 P05 compare/profile/adapter design, actual A05 order and B04 grants; no auto sync |
| BAA 일괄 조정 및 자동화 | 26 | 확장 | tools.batch_automation | A13.preview_batch_rule | V1 memory draft/validation only; V2 actual edit/validate/apply, A01, P08 recheck and owner approval |
| AL 고급 번역 | 26 | 확장 | tools.resource_manager / localization_fonts | A07.propose_translation_candidates | V1 read-only A07; V2 translation edit/format/occurrence, A04 matched pair, A01 and separate MCP/addon gates |

- NAV EXT R002의 6 REQ/6 AC/5 TV는 NAV22/32/15에 포함(별도 합산 금지). 외부 링크 ON, 외부/내부 Add-on/사용자 가이드 OFF; 등록≠활성≠실행, actual OS 격리/권한/owner 승인 전 차단. V1 MCP와 별개.
- MA 구조/변경점/의존성·충돌은 모드 관리, 구현 방식·기법은 모드 생성 내부. MTL과 제작자 가이드는 용도 독립·상호 참조. AL 자원 관리자 내부, BAA 별도 도구. CS 별도 분석 화면, 영웅 정보/애니메이션 유지 및 조건부 연결, auto simulate/writeback 금지. PH report.main 내부 수동 Save 분석; raw Save/자동 감시 금지. PERF P01→A19/I12 projection(직접 P02→A19 금지). AMM/BAA 효과는 기존 A13/A14/I08 및 P05 gated owner, 별도 명시 승인/재검사.
- 제한 후보 V3 COM-01, COM-02, COM-04, COM-07, COM-12, COM-13, NAV-009, NAV-011, NAV-014 및 V2 16그룹: 별도 승인 후 정확 read-only/격리 합성(특히 COM-12 모의)만; actual effect/제품 Tasks 미승인. 13 domain/265 REQ 전체 actual predecessor OPEN; B07~09 및 V1/V2 선행 수락 유지.

### V2→V3 화면·이관 차이

P09 고정 104 versioned rows(49+55), 55 unique target ID, V2/V3 각각 V1 ID45 재사용 후보, 10 신규 후보, 130 방향(97 정적 후보/25 동적·미해결/8 보류). 9/49 및 10/55에는 즐겨찾기 독립 화면 0 포함. 정확한 route_id/required_context/owner_ports 및 784 분류는 P09 versioned_routes/내부 subview의 원문을 선택 조회. 신규 binding 실행 NOT_RUN.

| 대분류 | V2 | V3 |
| --- | --- | --- |
| 데이터 파일 | 6 | 6 |
| 영웅 | 6 | 6 |
| 몬스터 | 6 | 6 |
| 골동품 | 5 | 5 |
| 던전 | 6 | 6 |
| 마을 | 6 | 6 |
| 도감 | 9 | 9 |
| 도구 | 5 | 5 |
| 분석 및 연구 | 0 | 6 |

V3에는 아래 6개 신규 대상 후보, Report는 같은 report.main 후보를 도구→분석 및 연구로 이동(새 route 아님).
| 신규 대상 후보 | route_id | owner ports(후속) |
| --- | --- | --- |
| 데이터 관계 탐색기 | analysis.relations | A08 |
| 게임 시스템 탐색기 | analysis.systems | A06 |
| 전투 시뮬레이션 | analysis.combat | A06 |
| 밸런스 분석 | analysis.balance | A06 |
| 성능 분석 및 최적화 | analysis.performance | A19 |
| 일괄 조정 및 자동화 | tools.batch_automation | A13, A14 |

공통 UI·Route 이관은 R3/MP08/P09 규칙만 사용. quirk/disease·skill/narration/media→통합 도감/raw lookup, translation→resource_manager/localization_fonts; media 모호 시 원래 ref 및 사유 유지·선택, 표시명으로 이관 금지. Back/dirty/cancel·exact identity·scope/revision 보존, preview→명시 승인→backup/copy→검증→원자 activation 후보. Favorite/record Pin/sidebar Pin 독립. 실제 저장 schema/Route 지원·이관/회귀 B07, UX10 HOLD. V4~6 메뉴/Route 미확정.

### V4 — 창작·콘텐츠 확장 (Pre-Plan 경계)

권위: [V4 기준선](https://app.notion.com/p/42ec68f5db4c8130a0ead38b5901524c) 및 [THM R002](https://app.notion.com/p/42ec68f5db4c819c86cdd03a9328f04c) + CM R002, 96/96/40, 8개 REQ/AC R002, AIC 오류 통합 및 NAV 승인. 추가 요구사항 작업 진행 중이므로 이 수량은 확인한 승인 기준본이며 후속 작업 전체 종료 아님. 신규 DB/독립 창작 메뉴/실제 Route 미승인. 아래는 승인 CL 범위의 설계 인계 분류, V4 상세 Plan 대체 아님.

| 영역 | REQ/AC/TV | 적용 분류 | 버전별 설계 경계 |
| --- | --- | --- | --- |
| COM | 8/8/0 | 재사용·확장 | 기존 원본 보호/권리/공통 창작 계획·Workspace 선택·출력 |
| THM | 12/12/5 | 신규 | 테마 기반 복수 콘텐츠 후보, THM 기본9종, 질병/퀘스트 테마 확대 후보. R002 C01~05 채택, C06 연구/지원 분류만 |
| AIC | 12/12/5 | 확장 | 기존 외부 MCP를 통한 선택적 텍스트/대사/설정·구조화 초안; 검수·토큰·revision, 실제 게임 실시간 AI/자체 Provider 제외 |
| STY | 12/12/5 | 신규 | 분기·연쇄 이벤트/퀘스트, 관계·질병, CM R002 STY002/005 변경; 실제 지원 별도 |
| SYS | 12/12/6 | 신규 | 상태/조건 표현의 검증된 기존 형식 조합, 새 Save 필드·임의 런타임 변수 보장 금지 |
| ECO | 12/12/6 | 신규 | 시설/이벤트/아이템/자원 기반 경제·생활 표현 후보, 신규 통화/엔진 보장 금지 |
| DUN | 12/12/6 | 신규 | 캠페인/동적 던전 기획, 기존 지원 규격과 검증 기법, 게임 중 임의 재구성 미승인 |
| UCT | 12/12/5 | 확장 | 구성형 도구·입력양식·BAA Workflow/템플릿, 등록/Import≠실행/권한; SDK·임의 스크립트 미승인 |
| NAV | 4/4/2 | 확장 | 모드 생성 내부 진입 우선, 독립 창작 메뉴 대안, 실제 메뉴/Route 미확정 |

V3 연구 근거/MTL·BAA·모드 생성/Validation/Workspace/Export 재사용. GR/BM/CM은 연구·원문 등급 유지, 실제 지원 보장 금지. V4 기존 형식으로 표현 가능한 기능과 V5 엔진 연구/V6 외부 I/O를 capability 단위로 분리. 권리 및 실제 실행·생성 검증 별도.

### V5·V6 — 엔진 및 외부 I/O (Pre-Plan 경계)

V5 [기준선](https://app.notion.com/p/42ec68f5db4c810987cee2117dcdb27b) 35/35/17, 6 CL A안, G14 OPEN. V6 [기준선](https://app.notion.com/p/42ec68f5db4c818f8b91c0aefd37b154) 24/24/14, 7 CL A안, D06/D18 OPEN. 두 기준선은 연구·지원 분류와 보호 계약 승인이지 실제 엔진·Provider·API/ABI·실행·송신·비용·배포 승인 아님. 기존 추가 요구사항 작업 진행, 독립 상세 Plan 미확인.

| 버전 영역 | R4 분류 | 승인 범위 및 고유 설계 인계 |
| --- | --- | --- |
| V5 COM/ENG | 재사용+신규 | 보호/회귀 및 권한 있는 기존 접근 우선, DLL/엔진/API/ABI 연구; 실제 접근 방식 미선정 |
| V5 AI | 신규 | 게임 중 대사 연구, 기본 OFF·수동 호출, 제공자/실시간 실행·자동 비용 별도 |
| V5 SYS/ECO/DUN | 신규 | 신규 상태 모델·지속성/경제·통화/동적 던전 엔진 의존 연구, Save RO |
| V5 GFX | 확장 | GFX001/002 최소 표시 연구 우선, G11 속성별 대체, 프리셋·출력 구분; G13 독립 CM ID 보류, G14 입력·실증 OPEN |
| V6 COM/OPS | 재사용+확장 | 기존 보호·설정·상태/진단, 최소 데이터·권리·비용·보존/감사 독립 승인 |
| V6 BRG/EVT | 신규 | 수동 Save/별도 승인 세션 관측·허가 API 우선, V5 실제 엔진 필요 시 G14; 인증→이벤트 후보→매핑→preview→독립 승인, 자동/무인 실행 금지 |
| V6 G2G | 신규 | 개체/단위/revision/방향/권위 명시, 단방향 모의 우선, 양방향 별도 연구, 실제 통화 제외 |
| V6 STR/DEV | 신규 | 방송·후원과 안전한 조명/소리/진동 연구, 실제 전송/기기 출력 OFF·안전 한도/긴급 중지·실증 별도 |

V5 CL06/V6 CL06 기존 도구·연구 진입점 및 공통 설정·권한/상태·미리보기·감사 표시 우선 재사용, 메뉴·Route·데이터 스키마·실제 서비스 책임 미확정. 실제 장기 기억/새 Save 필드/자동 Save 수집·상주/무인 적용/자동 복구/자동 비용 집행 금지. V5 G14 및 V6 D06/D18, 역사 예외 BL-R04/05, 기술·권리 게이트 유지. Alpha/Beta 직접 의존성이 아닌 연구는 독립 관리.

### 버전 호환·V7 이후 및 개발 인계

[MP-08-INTEGRATED-VERSION-COMPATIBILITY_v0.1.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/d60ddf22f4d9e61c948df9a79d736c0baf506369/docs/architecture/MP-08-INTEGRATED-VERSION-COMPATIBILITY_v0.1.md) · [MP-11-INTEGRATED-EXTENSIBILITY-DESIGN_v0.1.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/27df6345504f5fbc9e168887b60f06ba15297512/docs/architecture/MP-11-INTEGRATED-EXTENSIBILITY-DESIGN_v0.1.md). 기존 13 이관 데이터군(경로/설정/Route·Favorite·Pin/검색·필터·프로필/build·collection/모드 순서·계획/Workspace/번역 자료/템플릿·Report·출력/Index·cache/외부 AI 권한/EXT/ERR)과 11 semantic mapping 그룹·14 MX 후보 유지. 실제 schema/owner별 activation·권리·실증은 R3 및 B07~09. 프로그램 버전≠스키마≠source/record/index/workspace revision. 모르는 형식 보존, 새 키에만 기본값, 권한 자동 이전 금지; 다운그레이드는 이전 검증본 사용, 자동 reverse 변환 금지. 앱 Add-on≠게임 Mod≠엔진 모듈≠외부 I/O.

V7+ 관리 원칙(사용자가 요청한 구조 개선의 적용 방식, 아직 신규 버전 범위/아키텍처 승인 없음): 재사용은 existing ID/Revision, 확장은 승인된 changed revision/기존 계약 호환 조건, 신규는 고유 책임과 승인된 신규 ID만. 기능별 적용 버전/의존성/데이터 이관/API/UI/권한/회귀/권리·비용 영향 기록. V1~6 소급 적용 금지, 검증 없이 공통 엔진/SDK/새 edge·DB 확정 금지. 기능 단위 책임에 따라 기존 형식(V1/V2/V4)·미검증 기법(V3 연구→V4)·엔진(V5)·외부 I/O(V6)·불명(연구)으로 분류. 미래 버전 추가 시 본 문서/기존 Registry와 계약 색인만 갱신; 독립 DB/관리 ID 생성 금지.

R4 판정: V1~6 승인 경계, V2 7 논리 계약 및 V3 13 영역/265 REQ의 관리 분류·공통 재사용/증분·선행 조건, V4~6 Pre-Plan 경계, Route/이관 연결 1차 통합 완료. 모든 개별 요구사항/AC/TV/Revision 의미 감사, V2/V3 actual predecessor/물리 binding, V4~6 추가 요구사항 최신 전수 대조/독립 상세 Plan, R3 잔여, B07~09 및 실제 UAT/릴리스 잔여. R4 전체 부분 완료. R5/R6 후속 통합 및 정합성 검수 결과는 상단 R6과 R5 절 참조. V1 구현/기술 검증 병행; 새 제품 시험/CI/승인/ID/DB/edge/code/main/Tasks 변경 없음. R4 분류 및 새 구조는 통합 조회용이지 새 기능 승인 아님.
| 근거 | blob |
| --- | --- |
| [B06-V2-V3-ACTUAL-PREDECESSOR-CAPABILITY-AUDIT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/2e25336c9115df28d22b58830be3180cd8d6546e/docs/architecture/B06-V2-V3-ACTUAL-PREDECESSOR-CAPABILITY-AUDIT_v0.1.json) | f32c2aeef05f8bcd9294a5f8b2cd26faffdc0929 |
| [P09-V2-V3-ROUTE-UIUX-AND-SERVICE-INTEGRATION-CONTRACT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/2e25336c9115df28d22b58830be3180cd8d6546e/docs/architecture/P09-V2-V3-ROUTE-UIUX-AND-SERVICE-INTEGRATION-CONTRACT_v0.1.json) | 94bce4b0332b25365c6642762cf472fdf98f770f |
| [V2-V3-MASTER-FINAL-INTEGRATED-REVIEW_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/2e25336c9115df28d22b58830be3180cd8d6546e/docs/architecture/V2-V3-MASTER-FINAL-INTEGRATED-REVIEW_v0.1.json) | ebb896b3667f093fae61edc4b162cba45e76c007 |

## 요구사항 추적 — 기존 등록부 유지
Inventory MP12는 V1 등록724, V2 등록93(전체 기능 분모 아님), 별도 V1 trace808 후보/805 활성/2 제외/1 번호 공백, V3~6 정식 ID1152, G13 784셀, 메뉴51+49+55=155, H01~34. 69 overlay, 역사503/Viewer33, E04 50 제한/4 유지, BL-R04/05·역사 82/16 및 FAV004/WORKS UNKNOWN 그대로. 후보/정식 REQ/AC/TV/실제 PASS 혼합 금지. [Inventory](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-INTEGRATED-REQUIREMENT-INVENTORY.md), [808 Trace](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-808-AC-TV-RECONCILIATION.md). 초기 literal union 및 이후 append 수치는 의미적 기능 총량 아님. 개별 ID 전수 의미·원문/AC/TV 충족성 감사 미완. 별도 Inventory 복제 없음.

## R2 — Master Inventory·REQ/AC/TV 추적 통합 (2026-12-09 KST)
기존 등록부와 원문을 직접 다시 조회한 범위 검수. 새로운 Inventory/정식 ID/AC/TV/Tasks를 생성하지 않는다. 원본 승인/기존 개별 Revision·scope·execution 보존. W43 및 W14에서만 상태 관리.

### 분모와 구조 검사
- FIX29/MP12 기존 V1 등록724, V2 등록93, 후속4/역사33의 관리 분모와 별도 V1 후보 추적808(805 활성, ADV-004/LOC-014 제외, FAV004 번호 공백)을 구분. 808개 ID 고유, FIX15 candidate_pins 양방향 차집합0.
- 808 추적행 판정: DIRECT_ID_ROW_REVIEW 735, SOURCE_BACKED_AC_CANDIDATE 39, GROUP_OR_MENTION_REVIEW 16, GROUP_CHILDREN_LINKED 8, GROUP_SOURCE_AC_LINKED 7, V1_EXCLUDED 2, NUMBER_GAP_CLOSED 1. 역사 첫 문단의 직접736은 유효 행 집계와 구분.
- 참조 대상 13개 문서 재조회, #L 숫자 anchor 757/757 실제 줄 존재 및 해당 ID 문자열 포함, 잘못된 참조0. 이 검사는 정확한 역할/조건 충족 검사가 아님(그룹 link는 별도).
- TV 의미 적용표의 요구 ID: Skin270 + NonSkin538 =808, 누락0, 중복0. NonSkin 표의 별도 P1-TV 분야 정의16개는 요구 ID 집계 제외. 빈 TV 자동 N/A 금지. 기존 NOT_RUN/부분 기술 증거 보존.
- FIX15 기존 759 live-source pin/48 reference-only/1 gap, refinement146(50 source/95 individual source OPEN/1 gap), legacy33 유지. 최초 핀을 새 승인으로 해석 금지. 69 overlay, 역사503/Viewer33, E04 50 제한/4 유지, BL-R04/05 및 기타 OPEN 보존.

### 실제 Notion 원문 대조 (정규화는 공백 및 Markdown escape만)
| 원문 | 기존 문서 Revision | 기존 고정 조항 수 | 전행 일치 | 적용 |
| --- | --- | ---: | ---: | --- |
| [UI Master](https://app.notion.com/p/419c68f5db4c8102ad33cfa98ef1edc1) | v1.1 | 272 | 272 | Draft 문서, V1 승인 범위/후속 overlay 적용; 개별 승인 자동 승격 금지 |
| [Hero Skin](https://app.notion.com/p/42ac68f5db4c816b8767deef19534586) | v1.0 | 270 | 270 | 기존 P2/보류/기술 제한 유지 |
| [Mod Builder](https://app.notion.com/p/42bc68f5db4c81df84b2c21e9d959351) | v1.0 | 20 | 20 | V1 R001 20개 기존 승인 핀, RES-02 우선 |
| [MCP](https://app.notion.com/p/42ac68f5db4c819f9672dd39f814921d) | v1.0 | 15 | 15 | V1 R001 15개 기존 승인 핀; 기본 OFF |
| [Codex Setting](https://app.notion.com/p/42bc68f5db4c8186a208da78ac6c7d1d) | v1.0 | 24 | 24 | V2 기존 R001 원문, CSET-012 현행 R002 overlay |
| 합계 | — | 601 | 601 | 기존 핀 59(35 V1/24 V2) 포함, 신규 formal revision0 |
V1 577개 원문 기록(272+270+20+15)의 모든 저장된 source_rows 일치, V2 CSET24 별도. 한 조항에 복수 source_rows가 있으면 모두 대조. 원문 일치는 AC 의미/후속 변경 전수 검증이나 개별 승인 아님.

### 수락 연결 의미 검토 — 기존 승인 MB/MCP 35개
MB20 원문 AC-MB01~20 및 기존 추적 AC 행 비교: 19/20 동일, MB-19만 명시 RES-02 반영으로 정당한 차이. 현행 AC가 V1 미지원 시 이유·Workspace/이슈 문맥 유지·성공 표시 금지로 정정되어 있고 과거 도감 설정 fallback 행은 역사. MCP15 원문 ID/입력·처리·결과 및 우선순위와 기존 AC표 비교 15/15(추가 검증 조건 유지), TV 의미표 35/35. MCP별 P1-TV-AUTH와 기존 MCP-Txx는 역할이 다르며 실제 쓰기/출력 검증 의무 대체 금지.
| ID / 적용 | 원문·수락 조건 요약 | 기존 TV | 담당 논리 경계 및 실제 게이트 |
| --- | --- | --- | --- |
| MB-01 R001 V1 | 명시 저장 후 한 건 등록, 재저장/재시작 중복 없음; 자동저장·실패 제외 (AC-MB-01) | P1-TV-WRITE | D03 A16→A13 RO registry, I08 실제 commit/restart; 실제 쓰기 A01 |
| MB-19 R001 V1+RES-02 | 지원 설정으로 이슈/Workspace 문맥, 미지원 이유·문맥 유지 (AC-MB-19 현행) | P1-TV-LINK/WRITE | A09 resolve, P02 handoff, A16/Workspace; V2 도감 설정 강제 금지 |
| MCP-001 R001 | 기본 OFF 호출 거부·일반 UI 정상 | P1-TV-AUTH; MCP-T03/T08 | I13 capability OFF, A11/I11 설정; 실제 연결/권한 검증 |
| MCP-009 R001 | 승인·revision 재확인 후 Workspace만, stale/replay/범위 밖 거부 | P1-TV-AUTH; MCP-T04/T05/T06 | I13 제한 A13/I08, A01/권한/commit 실증 |
| MCP-011 R001 | 검증 Workspace 별도 출력 승인, 기존 출력 보호 | P1-TV-AUTH; MCP-T07 | I13 제한 A17/I09; A01/A05/A14, 실제 Export gate |
| CSET-012 R002 V2 | 리소스 참조/복사 및 누락·경로 검사, 권리/폰트·충돌 및 미확인 필수 규칙 차단 | TV-D07/D08/W02/W14 선행 후보 | B01 A12.inspect/preview_metadata, A13.preview_edit 후보; AC-G01/G09/G11/COM-AC05 참고 후보, 개별 동등성 아님 |
V1 책임은 기존 D01~08/MP05/PLAN06/08/09의 요약 연결, 실제 DI/허용 capability 및 AC/TV 실행 검증 별도. 새 edge/port/권한 승인 없음.

### V2 기존 등록 부분집합 93개 최신 재확인
[B01 고정본](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/60aa43d179eef0119618847da53752205d693437/docs/architecture/B01-V2-REGISTERED-LEAF-TRACE-AND-AC-ROLE-REVIEW_v0.1.json) blob 8cd718cbbc46c0eee097159842e2ba5f2653d23e; Notion 5개 원문 실제 표 행 93/93 일치: CSET24, [RPT26](https://app.notion.com/p/42bc68f5db4c81dd873aeaa0eb25cdfe), [Curio/Quirk27](https://app.notion.com/p/418c68f5db4c81bfbdc3d9ca36b50a1c), [Monster5](https://app.notion.com/p/418c68f5db4c815cb06af0d142ff1a19), [Codex View11](https://app.notion.com/p/42bc68f5db4c81da9a85c1df8353d8f1). B01 현재 R001 92/R002 1(CSET-012); CSET24는 위 601에 포함되므로 중복 합산하지 않는다. B01 기존 조건36/그룹25/정책32 처분 유지(이번 모든 AC 의미·overlay 전수 재검증 아님). 기존 V2 16 그룹의 상세 추적, B02 binding, B06 실제 소비, V3 후속 선행 조건 OPEN. V2/V3 전체 Tasks NO-GO.

### 현재 Notion 요구사항 DB 등록 행 확인
[기존 SDD DB](https://app.notion.com/p/41cc68f5db4c81b1aef2ec7cd7ba6808), collection 41cc68f5-db4c-815d-96ed-000b85029f5a: SQL 조회 171 문서 행(Confirmed99, Review68, Draft3, Deprecated1), 기능 ID 분모와 다름. ID null 4(로드맵·V4 추천·V6 범위·BM01 연구 문서), 중복 문서 ID SDD-HERO-001 v1.0 역사 Phase1/v1.1 현행 두 행. 단순 중복 삭제/ID 부여 금지. 기존 버전/근거 관리, 원문 유지. 이번 집계 범위 내 비어있지 않은 고유 문서 ID 166. 전체 Document Registry 및 모든 문서 본문 전수 audit 아님.

### 근거 핀 (기존 파일 보존)
| 파일 | blob (commit 77cd3048e7cd77cf22e1633544d97a18d6489515) |
| --- | --- |
| [PLAN-01-INTEGRATED-REQUIREMENT-INVENTORY.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-INTEGRATED-REQUIREMENT-INVENTORY.md) | f8f3c5468b873933217b4d3962dbce31c497e809 |
| [PLAN-01-808-AC-TV-RECONCILIATION.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-808-AC-TV-RECONCILIATION.md) | 734e23cb5cc717d394b01a6d25e6bac58233a98a |
| [INV-FIX-15_V1_V2_E03_Clause_Revision_Pins.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/INV-FIX-15_V1_V2_E03_Clause_Revision_Pins.json) | 717d7a42436f2c1538f9a72a86dadb0a41f54efe |
| [INV-FIX-15_V1_V2_E03_Approved_Clause_Revision_Subset.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/INV-FIX-15_V1_V2_E03_Approved_Clause_Revision_Subset.json) | 5863c7580b5ff9053b58909a0170be364d9f018d |
| [INV-FIX-15_V1_V2_E03_Remaining_Direct_Source_B.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/INV-FIX-15_V1_V2_E03_Remaining_Direct_Source_B.json) | a79207c3af79db7bf7664681147df97067d3b752 |
| [INV-FIX-15_V1_V2_E03_Direct_Source_Revision_Evidence.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/INV-FIX-15_V1_V2_E03_Direct_Source_Revision_Evidence.json) | 27f9478d5d8c99fa698eba0a531aa67a1fbc2a28 |
| [INV-FIX-29_V1_V2_V3_E03_E05_Cross_Audit.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/INV-FIX-29_V1_V2_V3_E03_E05_Cross_Audit.json) | 7e96cefba205fbc6d6053cda7f51fcbf2292ec7d |
| [MP-12-BASELINE-TRACE-AUDIT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/MP-12-BASELINE-TRACE-AUDIT_v0.1.json) | c3bf61809f9988cf3c516ef902424992becfb0d1 |
| [PLAN-01-RESIDUAL-TOOLS-AC.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-RESIDUAL-TOOLS-AC.md) | 4418e9b26ba9511a1fe746cdcf0309b4bdff750e |
| [PLAN-01-NONSKIN-TV-SEMANTIC-REVIEW.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-NONSKIN-TV-SEMANTIC-REVIEW.md) | da06f5b6432323eedcd4f73c16f7def12c62e83d |
| [PLAN-01-AC-COMMON-UI.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-AC-COMMON-UI.md) | 9230e90a06dfeaf0a17fa9bbb5d8872b68ab24e3 |
| [PLAN-01-RESIDUAL-AC-SOURCE-REFINEMENT.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-RESIDUAL-AC-SOURCE-REFINEMENT.md) | 62edea2757f90136fbcfda7934c2dcd21adf3172 |
| [PLAN-01-RESIDUAL-WORKSPACE-MCP-AC.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-RESIDUAL-WORKSPACE-MCP-AC.md) | 547e74aead939ea4419a6d4dc1c4e3c154970140 |
| [PLAN-01-AC-COMMON-DATA.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-AC-COMMON-DATA.md) | becfdac803aa4b1426a9b24406f771e74aba6a21 |
| [PLAN-01-GROUPED-SEVEN-AC.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-GROUPED-SEVEN-AC.md) | 8574cc6d1a3514fa844f89d73704700da52730df |
| [PLAN-01-AC-HERO-NONSKIN-REFINEMENT.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-AC-HERO-NONSKIN-REFINEMENT.md) | a0ff5bbea479971193fb73a660efdb82a491172f |
| [PLAN-01-RESIDUAL-HERO-AC-CROSSWALK.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-RESIDUAL-HERO-AC-CROSSWALK.md) | 7bf590652695196f9b43af4abb031f4e9de88cca |
| [PLAN-01-RESIDUAL-HERO-COMMON-NFR.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-RESIDUAL-HERO-COMMON-NFR.md) | ad779c1a5a9294fe5e596c98c41ed976988157e9 |
| [PLAN-01-AC-HERO-SKIN-UNIFIED.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-AC-HERO-SKIN-UNIFIED.md) | 6c56b3ac8cddbfb19c6ff47f2eea1040fb786b03 |
| [PLAN-01-SKIN-TV-SEMANTIC-REVIEW.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-SKIN-TV-SEMANTIC-REVIEW.md) | 5f47e6998bde0eb4af9b508505e51f9af82e6da9 |
| [PLAN-01-RESIDUAL-HERO-AC-SUPPLEMENT.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-RESIDUAL-HERO-AC-SUPPLEMENT.md) | c7047d546a22e51bfa8971b74e4fb8c0f89ef97a |

### 종료 범위 및 다음
R2 구조 검수와 V1 5개 원문군 중 4개 및 V2 CSET, V2 B01 93 원문 행의 대조 완료(중첩 포함); 전체 R2 부분 완료. 아직 나머지 V1 개별 원문/Revision, 48 reference-only 및 95 refinement 개인 원문 OPEN, 전체 805 의미·AC/TV 역할·서비스 연결 및 제품 시험, Beta 확장/상속 전수 검토가 남는다. R1/R2 잔여를 기능별 병행하고 R3 실제 소비에 필요한 공통 계약/DB/API/권한/Route 우선 검수. V1 기존 개발 및 A01~06 자동화 독립, B07 기능 단위 병행 조건 유지. 신규 제품 시험0/CI0/공식 ID0/새 파일0. 원문/DB 속성/코드/main/Tasks 변경 없음. AI 선정 검수 범위이며 새 사용자 승인/제품 수락 아님.


## 공통 설계 — 승인 D01~08
아래는 PLAN02-10 최종 결정 원문의 해당 절 그대로(출처 pin 포함). D08 이후 D08-A/B 및 실제 사용자 승인 개정은 해당 영향 범위에만 우선한다.
## 1. 설계 확정 및 해소 항목

### D01 — 조회/편집 계약 격리 (P02-R04)

A07 내부 조회와 번역 편집 조율의 공개 Protocol/권한을 분리한다. A06 및 일반 조회용 I13 capability에는 조회용 계약만 주입한다. A05는 승인된 03-05에 따라 A04 검색/index 계약만 사용한다. A05→A07은 DEP-02 최대 허용 목록에 남지만 현행 검색 실행 경로로 사용하지 않는다. A07 편집 진입은 P02 또는 명시적으로 승인된 I13 편집 capability에서만; A07→A13은 승인된 변경안/expected revision/scope 전달. A13 및 I08 최종 쓰기 경계에서 별도로 재검증. 조회로 변경안 승인/저장/출력 권한 획득 불가. 구현 시 권한별 DI 테스트 및 negative test. 03-06 기존 fallback 및 LOC2 검증 유지; PLAN04/06/08/09.

### D02 — Source 등록 후 refresh 작업 흐름 (P02-R05)

A01의 출처 등록/검증/적용/제거는 A11/I11 저장을 성공한 후 검증된 SourceRef, 변경 scope, source_revision 및 작업 요청에 필요한 exclusion/evidence를 결과로 반환. 등록 실패/취소는 refresh를 요청하지 않는다. 기존 공통 작업 계약을 이용해 등록 요청의 호출자가 명시적으로 RefreshSource 작업을 제출하고 I12의 고정 등록 handler를 통해 A04가 작업을 수행한다. bootstrap은 typed handler를 조립만 하며 실제 스캔/DB/업무 판단을 수행하지 않는다. 이 등록→작업 제출→A04 실행은 명시적인 작업 흐름이며 범용 이벤트 구독, 동적 서비스 탐색, I12의 업무 서비스 import, A01→A04 또는 A04→A01 직접 호출을 허용하지 않는다. UI/MCP/초기 시작에서 동일한 제한 계약 및 권한 사용. 스케줄러는 최신 검증 snapshot과 generation/revision을 작업에 제공하고 게시 시 비교할 수 있도록 한다. 오래된 결과/취소 전 미커밋 결과 폐기; 부분 실패/제거 범위와 stale 분리. 저장 성공 후 작업 제출/실행이 실패해도 등록값과 이전 정상 snapshot을 유지하고 stale 표시. 재시작/수동 갱신 시 영속 등록 revision과 마지막 게시 revision을 대조하여 누락된 작업 재요청, 동일 scope/revision 중복 합침. A04→A02→I02 및 A04→A03→I03/I04/I05/I06/I07 기존 흐름 그대로. 03-01/02/05 및 PLAN04/05. 작업 handler 등록, dispatch, generation 검사 및 실패 후 재요청은 DEP-AC07/TASK-AC로 실증; 기존 직접 업무 간선 97개와 구분하여 명시 작업 경로를 검사한다.

### D03 — 저장 작업 자동 등록 (P02-R06)

MB-01은 A16의 목록 조회가 A16→A13의 읽기 전용 committed Workspace registry 계약을 사용해 안정적 workspace_id 기준으로 projection하는 것으로 구현한다. 별도의 독립 등록 DB/이벤트 역호출 없이 A13 명시 commit 성공본이 권위 목록. 자동저장 초안·실패·미커밋 staging은 제외. 목록 진입/명시 저장 성공 결과 수신/재시작 시 재조회, 기존 workspace_id는 한 건만 반영, 삭제된 프로젝트 제외 및 오류 표시. A13→A16 호출/업무 이벤트 금지, A16 직접 파일 저장 금지. A16이 쓰기를 요청할 때 기존 A13 승인 계약 사용. PLAN06/08; MB-01 재저장/복구/동시성 검증.

관련 완료 집계 H05/06/W23: A17/I09는 최초 성공 Export 이력을 workspace_id 기준 내구성 있는 기록으로 보존. P02가 A13의 현재 프로젝트 registry와 A17의 성공 이력 조회 결과를 조합한다. 결과물 삭제·후속 편집/출력 실패는 완료 이력 삭제가 아니며 프로젝트 삭제 시 집계에서 제외. A17→A13 추가 금지. 저장 형식과 journal 상세 PLAN06/09.

### D04 — 데이터 읽기·검색·파서 경계 (P02-R07)

03-05의 A05→A04 단일 검색 계약 적용. A04가 committed snapshot의 I05 및 I06/I07 결과를 조율한다. 검색에 필요한 Localization은 해당 revision의 정규화/인덱스 결과로 제공; A07의 독립적인 표시 fallback 계약도 동일 source/revision을 사용하며 자동 winner 정책 없음. A03은 I03 파싱 계약, 원문/후보/근거/오류 책임. 전용 LOC/resource adapter는 A04가 호출하며 A03의 A04/I06/I07 역호출 금지. COM-X02 A03, COM-X03 A04. PLAN03/04 세부 시그니처.

### D05 — 원본 열기 및 편집 (P02-R08/R14/R17)

원본 게임·모드·Save·기존 User Custom의 파일은 내부 읽기 전용 viewer 또는 OS 폴더 위치 reveal만. 앱에서 원본을 외부 편집기로 직접 실행하지 않는다. 편집기 실행은 검증된 Workspace 복사본만. 외부 OS에서 사용자가 직접 수행한 조작은 앱 보호 보증 범위가 아님. 실패 시 원본 수정 없이 안내. 공용 Effect/Buff 편집은 현행 V1 지원 공통 편집 기능으로만, 미지원은 문맥 유지 및 안내. API-COM의 과거 독립 도감 설정 라우팅은 이미 RES-01 및 V1 baseline에 의해 대체되어 별도 신규 메뉴 금지. 명시적 Base/mods 읽기 전용 구조적 중첩만 03-01의 ownership/exclusion 적용; 다른 임의 중복/중첩 및 모든 쓰기 영역과 RO 영역 겹침 차단. 기존 Import(IMP-001~005) 첫 보관은 승인된 신규 User Custom 보관본 생성에 한정하는 acquisition 예외: 검증된 분리 목적지에 새 이름으로 생성, 기존 보관/등록 데이터 덮어쓰기 금지, commit 후 RO 등록, 실제 편집은 별도 Workspace Copy. 새 source 생성과 기존 source 수정 권한을 구분한다. PLAN03/05/06/08.

### D06 — 쓰기 보호 계약 및 차단 (P02-R09)

I08/I09/I10/I11/I12/I05 각자의 승인된 분리 쓰기 경계 유지. canonical root와 파일 identity를 검증하고 링크·reparse point·junction·hardlink alias/경로 교체·예약명·case collision·traversal·UNC/device 위험을 판정한다. 등록/preview/commit 직전 동일성을 검사하되 문자열 prefix/exists만으로 안전하다고 판단하지 않는다. 파일과 부모 디렉터리의 검증된 handle/identity를 유지하거나 동등한 안전 기법을 입증해야 한다. 보호 루트로 연결된 hardlink 및 안전 불명 경로는 거부. staging/backup/journal은 분리된 허용 루트와 같은 볼륨의 안전 교체 범위에서 관리; 안전한 원자 교체를 입증할 수 없는 파일시스템에서는 교체 작업 차단. 신규/교체 대상 범위·정규 경로·revision·입력 및 목적지 fingerprint·명시 승인 검증, 최종 실제 효과 경계에서 fail closed. Windows 구체 API, handle/TOCTOU 방어, race 테스트는 PLAN06/09 기술 게이트(실패하면 쓰기 기능 승인 금지). I12 로그 Export(LG16)는 명시 목적지 및 동일 공통 보호 검사, 민감정보 기본 가리기, 원본/Workspace 내부 출력 금지. 기존 SAFE-AC01~10 유지.

### D07 — 동시성·내구성·취소 계약 (P02-R10/R11)

한 resource(workspace_id/canonical destination/index store)에는 한 writer. 앱 내부 직렬화 외 OS 수준 프로세스 간 배타 lock을 적용하고 소유권이 확인되지 않으면 변경 금지; 락 획득 후 revision과 승인 fingerprint 재검증. 읽기는 committed immutable snapshot; reader가 사용 중인 snapshot은 삭제/교체하지 않는다. SQLite와 파일의 하나의 원자 transaction을 가정하지 않는다. durable journal(준비→staging 검증→commit/publish→cleanup, 실패 시 recovery), 확정된 정상 revision 포인터와 재시작 재조정, 멱등 recovery. 이전 정상본 유지; index refresh 실패는 stale로 표시하고 작업본을 취소한 것으로 간주하지 않음. 자동저장은 복구 초안이며 명시 commit과 구분. 실제 세부 저장 형식/OS 락 수단·장애 주입은 PLAN06/09; 03-05 Index reader/writer 정책 유지. I12 worker scheduling, GUI thread 소유, queued result 계약 유지; 스레드 강제 종료 금지.

공통 Result 의미는 OK/PARTIAL/ERROR/CANCELLED로 정합화(구체 타입/표기/직렬화 PLAN04). 작업 수명 QUEUED/RUNNING/CANCEL_REQUESTED→SUCCEEDED/PARTIAL/FAILED/CANCELLED와 결과 의미를 구분, 취소는 안전 지점 전 미커밋 결과에만 CANCELLED; 이미 commit된 변경은 성공 또는 실제 부분 성공과 취소 요청/미수행 항목을 별도 표시, rollback 성공으로 오인 금지. 누락/빈값/미지원/검증 상태는 별도, 재시도는 멱등 읽기 또는 명시 승인 복구만. 모든 ERR/TASK/SAFE-AC는 NOT_RUN.

### D08 — 이관과 외부 소스 (P02-R12/R13/R15/R16/R18)

기존 02-05 이관 순서/패키지 경계 유지. backend/discovery/path_resolver.py는 3개 stub 메서드로 명시 REPLACE; OS 설치·출처 탐색은 I01, 리소스 resolve는 I07/A12, 안전 경계 helper는 02-08 공통 정책. 범용 중복 탐색 서비스 생성 금지. 새 파일/메서드명은 구현 PR에서 확정. I12/X01 논리 복합 역할은 실제 코드 검사 시 worker/logging 및 shared/bootstrap 별도, 신규 클래스 수 강제 없음. 기존 UUID/인코딩 replace/약한 근거/임시 A-D는 PLAN03/07에서 승인된 계약과 fixture로 교체. legacy import 예외 신규 확대 금지. AST/import/SCC/동적 dispatch 실제 검사는 각 이관 PR 및 PLAN10에서 수행.

기존 32행 외부 조사 원본 확보: [PLAN-02-01-REFERENCE-SOURCE-AUDIT.md](PLAN-02-01-REFERENCE-SOURCE-AUDIT.md), 원본 분류 REUSE 0/ADAPT 7/REFERENCE 18/REPLACE 4/HOLD 3 확인. ADAPT도 동작·아이디어 참조 및 독립 구현만; 앱 코드 직접 복사/가져오기/외부 runtime 의존 금지. SP-05/IO-03 설치 폴더 쓰기 방식은 채택하지 않는다. 권리·배포 고지는 별도 검증 전 재사용/배포 승인 불가. 보고서 43개 compile 및 93개 격리 테스트는 당시 Codex 보고 기록, 본 작업의 신규 실행 아님. 두 로컬 절대 경로만 GitHub 사본에서 가림.

## 공통 모듈 및 소유권
MP02 고정 JSON의 V1 module_rows 40개에서 ID/name/responsibility/ownership을 추출. 최대 직접 업무 호출 97 간선은 원본 allowlist만 권위, 전수 코드 AST/DI/dispatch 증명 아님.
| ID | 모듈 | 책임 | 소유권 |
| --- | --- | --- | --- |
| P01 | AppShell / Components | UI 상태·공통 화면 | 일시적 UI 상태 |
| P02 | Viewer / Tool Views | 기능별 화면 | 화면 상태 |
| P03 | Runtime Adapter | 재생·해제 | 재생 세션 |
| A01 | SourceService | 출처 등록·검증 조율 | 등록 정책 |
| A02 | ScannerService | 스캔 요청 조율 | 작업 요청 |
| A03 | ParserService | 파싱 요청 계약 | 파싱 결과 계약 |
| A04 | IndexService | 갱신·정확 조회 | 조회 계약 |
| A05 | SearchService | 범위별 검색 | 검색 정책 |
| A06 | ViewerService / Hero | 목록·상세 projection 및 영웅 기능 조율 | projection |
| A07 | LocalizationService | 문자열 해석·번역 작업 조율 | fallback 정책 |
| A08 | RelationService | 직접·역참조 조회 | 조회 계약 |
| A09 | NavigationService | UI route·복귀 결정 | navigation context |
| A10 | FavoriteService / Pin | 등록·해제·고정 조율 | 즐겨찾기/Pin 정책 |
| A11 | SettingsService | 설정 검증·적용 | 설정 정책 |
| A12 | ResourceService | 리소스 해석 계약 | 리소스 조회 계약 |
| A13 | WorkspaceService | 복사·편집·저장·복구 조율 | 편집 승인 및 revision 계약 |
| A14 | ValidationService | 검증 실행·보고 | 검증 보고 계약 |
| A15 | ModManagementService | 목록·diff·충돌·내부 순서 계획 | 관리 계획 |
| A16 | ModCreationService | 구성·병합 계획·승인 staging | 구성/병합 계획 |
| A17 | ModExportService | 출력 preview·승인 조율 | 출력 승인 계약 |
| A18 | DocumentExportService | 문서 출력 조율 | 문서 요청 |
| A19 | DiagnosticsService | 오류 조회·기록 계약 | 진단 정책 |
| D01 | Entity / Identity | ID·출처·revision 의미 | 모델 불변조건 |
| D02 | Relation / Evidence | 관계 의미·근거 구분 | 관계 규칙 |
| D03 | Game Rules / Validation Policy | 검증된 게임 규칙·검증 판정 | 규칙 |
| I01 | Discovery | 경로 탐색·정규화 | 탐색 결과 |
| I02 | Scanner | 파일 열거·manifest 비교 | 스캔 snapshot |
| I03 | Parser | 형식별 원문 파싱 | 파싱 결과 |
| I04 | Normalization | 후보를 공통 모델로 변환 | 변환 결과 |
| I05 | Index / Relation Store | SQLite 저장·조회·관계 인덱스 | 파생 인덱스 |
| I06 | Localization Adapter | XML/LOC/LOC2 읽기·지원 상태 | 파생 문자열 |
| I07 | Resource Resolver / Runtime Metadata | 리소스 세트 탐색·메타데이터 | 리소스 메타데이터 |
| I08 | Workspace Adapter | 편집 파일·revision 저장·복구 | Workspace 실제 저장 |
| I09 | Mod Export Adapter | 검증된 출력 생성 | 출력 디렉터리 |
| I10 | Document Writer | 지원 형식 직렬화 | 문서 출력 |
| I11 | Settings / Favorite Store | 앱 설정·즐겨찾기 저장 | 앱 전용 설정 |
| I12 | Worker / Logging | 작업 실행·취소·진단 저장 | 작업 수명/로그 |
| I13 | MCP Adapter | 외부 호출 권한·변환 | 연결/권한 상태 |
| S01 | Data Sources | 원본 및 Save 참조 | 외부 원본 |
| X01 | Shared / Bootstrap | 공통 계약 및 구성 연결 | 계약/구성 |

## R3 — Common Detail Design: 데이터·백엔드·서비스·저장 (현행 적용 계약)

2026-12-09 KST. V1 승인 논리 계약/실제 코드/후속 물리 후보를 구분한다. 현행 승인 원문은 [PLAN03](https://app.notion.com/p/42cc68f5db4c81bbbdfec29e96f46a4f), [PLAN04](https://app.notion.com/p/42cc68f5db4c81fab52dffba322e70a9), [PLAN06](https://app.notion.com/p/42dc68f5db4c8130ac1ce37734e80dc6), [API-COM-001](https://app.notion.com/p/418c68f5db4c818c96ecf0c0581f5def), D01~08/D08-A/B. MP02 40/97, MP05 20서비스, MP03 22 데이터군 유지. 기존 동결/게이트 유지; 아래 통합은 새 승인이나 실제 코드 변경이 아니다. 정확한 스키마·타입·호출자·권한·실패 필드는 해당 owner 원문의 지정 절을 조회한다.

### 데이터 처리 — 승인 원칙 및 실제 소비

| 처리 | 책임 | 입력→출력 및 실패 경계 |
| --- | --- | --- |
| 출처 | A01/I11 | 명시 경로/등록→SourceRef·revision·scope; 원본4종 독립, Save 별도 세션. 출처 탐색 우선순위와 실제 게임 적용/로드 순서는 독립이며 동일 ID의 임의 winner를 선택하지 않는다. 등록 성공 후 호출자가 명시 RefreshSource, 실패 경로 독립 |
| 스캔·파싱 | A02/A03 | exact FileRef·fingerprint→manifest/원문·반복·span·진단; 알 수 없는 형식/필드 보존, 파싱 실패≠빈 데이터 |
| 인덱스 | A04/I05 | 정규화·identity→committed snapshot; source/index/record revision 및 generation 분리; complete authorized generation만 publish, 부분/취소/실패 이전 정상본 유지·stale |
| 검색·조회 | A05→A04-only; A06 | scope 권한 교집합, exact RecordRef/안정 정렬/cursor, 동일 DataID 복수 출처 유지; stale cursor 거부, 없는 값 가짜 0 금지 |
| 관계 | A08 | exact ref/claim/evidence→직접·역참조·파생·추론 구분; 모호/미확인·권한 밖 대상 임의 선택 금지 |
| 자원·번역 | A07/A12 | 형식·키·언어·리소스 세트 및 출처 검증; UI와 게임 언어 독립; LOC2/Spine/native 규칙 실증 전 지원 단정 금지 |
| 연구 | GR/생성 규격 | 설계 02 기존 사전·규격 근거를 사용; 정적 관측/문헌/추론/실제 실행 분리, 미검증 게임 공식·필수 필드 확정 금지 |


main 81e21c07e6b7ed2a9e4f441281ff7e138d186443의 [bootstrap.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/bootstrap.py)는 worker IndexStore, MemoryTransactionStore, SessionRegistrationStorage, SessionPreferencesStorage, SessionDiagnosticStorage를 생성. 현재 영속화 아님. [identity.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/shared/models/identity.py) SourceType.SAVE는 일반 index 우선순위 아님. [read_session.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/shared/contracts/read_session.py) LOC_FILES/LOC_DIAGNOSE, [localization.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/backend/services/common/localization.py) list_diagnostic_files/diagnose_indexed 구현 확인. PR76 병합, CI122 450 PASS는 기존 PR 기록(새 CI 아님); exact FileRef/hash/index revision, 읽기 전용, 파일500·언어128·25k entry/500 issue 임시 제한, LOC2 unsupported 및 편집/변환 미승인 유지.

### DTO·API — V1 호환과 V2/V3 후보
[B02 원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B02-V2-V3-PORT-AND-NESTED-DTO-CONSOLIDATION_v0.1.json) base_dtos 15종 논리 필드/제약. 실제 Python signature는 현행 shared 모델/포트 확인; nullable·세부 타입·권한은 원문 우선.

| DTO | 논리 필드 | 불변조건 |
| --- | --- | --- |
| RecordRef | entity_type, record_id, data_id, source, source_id, source_mod_id?, record_revision? | exact identity; no DataID-only selection |
| SourceRef | source_id, source_type, root_ref, mod_id?, source_revision, status | Save separate; no arbitrary path |
| FileRef | source_id, path, absolute_path?, file_type, source, exists?, read_status, fingerprint? | external redaction; unknown distinct |
| Evidence | source_id, file_ref, span, raw_value, evidence_type, verification, parser_version?, confidence? | direct vs inferred; not approval |
| Query | scope, source_filter?, text?, filters, sort, page_request, language | unspecified != empty; scope check |
| Page | items, total?, next_cursor?, index_revision | stable sort and stale cursor |
| Result<T> | status, data?, warnings, errors, evidence, verification, revision?, operation_id? | OK/PARTIAL/ERROR/CANCELLED; verification independent |
| RevisionContext | source_revision?, index_revision?, record_revision?, workspace_revision? | do not substitute revisions |
| ChangePreview | preview_id, workspace_id, base_revision, changes, conflicts, validation, approval_scope | preview is not approval |
| NavigationContext | origin_route, selected_ref?, query/filter/sort/scroll, workspace/build_ref? | UI context only |
| TaskRef | operation_id, state, generation, revision_context | task state != result status |
| RequestContext | caller, capability, scope, operation_id | trusted adapter/bootstrap; no caller authority |
| TaskEvent | sequence, state, progress?, message_key, result_ref? | result delivery, not reverse business call |
| ErrorInfo | code, category, severity, message_key, safe_context, source_ref?, file_ref?, record_ref?, revision?, operation_id?, retryable, cause_ref? | redacted diagnostics |
| ApprovalRef | purpose, caller/session, target, expected revision, plan hash, destination where applicable, operation | candidate binding; final recheck/replay prevention |


B02 125 raw/120 unique 후보(중복5), nested16, 실제 binding OPEN. 대표 소비 포트 아래는 **V2/V3 대상 시그니처 후보**이며 V1 API 자동 변경 아님. 정확한 호출자·targets·guard·failure와 나머지 포트는 base_operations/overlay_operations에서 조회.

| 포트 | 대상 후보 시그니처 |
| --- | --- |
| A04.refresh | refresh(scope: SourceScope, *, expected_revision: int, generation: int, cancelled: CancelCheck) -> Result[IndexRefreshReceipt] |
| A04.query | query(query: Query, *, allowed_sources: tuple[UUID,...], expected_index_revision: int) -> Result[Page[RecordSnapshot]] |
| A05.search | search(query: Query, *, allowed_sources: tuple[UUID,...]) -> Result[Page[RecordSnapshot]] |
| A06.project_domain | project_domain(request: DomainProjectionRequest, context: RequestContext) -> Result[DomainProjection] |
| A07.resolve_indexed | resolve_indexed(source_id: UUID, *, key: str, selected: str, reference: str \| None, data_id: str \| None) -> Result[LocalizedValue] |
| A07.preview_translation | preview_translation(request: TranslationChangeRequest, context: RequestContext) -> Result[ChangePreview] |
| A08.get_relations | get_relations(ref: RecordRef, *, allowed_sources: tuple[UUID,...], direction: RelationDirection, expected_index_revision: int, page: PageRequest) -> Result[Page[RelatedItem]] |
| A09.resolve_record | resolve_record(ref: RecordRef, capability: str) -> RouteResolution |
| A13.preview_edit | preview_edit(intent: EditIntent, context: RequestContext) -> Result[ChangePreview] |
| A13.approve | approve(preview_id: UUID, context: RequestContext) -> Result[ApprovalStatus] |
| A13.apply | apply(preview_id: UUID, context: RequestContext) -> Result[WorkspaceStatus] |
| A14.validate | validate(snapshot: WorkspaceSnapshot, context: ValidationContext) -> Result[ValidationReport] |
| A17.preview_export | preview_export(request: PackageRequest, context: RequestContext) -> Result[PackagePreview] |
| A17.export_package | export_package(preview_id: UUID, context: RequestContext) -> Result[ExportReceipt] |
| A18.preview_document | preview_document(request: DocumentRequest, context: RequestContext) -> Result[DocumentPreview] |
| A18.export_document | export_document(preview_id: UUID, context: RequestContext) -> Result[DocumentReceipt] |

- 우선 규칙: A18.preview_report_dataset(DocumentRequest, InternalResolvedInputs, RequestContext) P04 후보가 이전 ToolResultRef-only 예약보다 우선; A18.export_document 단일 writer 유지. A15 external_manager_operation generic 예약 보류, A15 순수 분석/A11 제한 adapter 별도.
- A19 V1 signature 유지; P08 typed query/receipt는 additive adapter 후보, 암묵 coercion 금지. A09 동일 pure resolve, A13 preview/approve/apply와 A14 recheck 재사용, 신규 batch/issue 전용 writer 금지. A11 typed collection만; I12 broker 신규 handler/edge 미승인.

| nested 후보 | 주요 불변조건 |
| --- | --- |
| ProjectionSection | key must be registered supported domain section; empty complete vs partial distinct; evidence immutable |
| VerifiedTypedEdit | only owner-verified schema fields and explicit Workspace target; typed candidate, no arbitrary path or dynamic expression; TokenEdit remains existing supported variant |
| TypedFieldValue | tag and value exact; bool != int; NULL only schema permits; absence not null; Decimal finite; reference exact source |
| UserCollectionChangePayload | no generic dict; preserve V1 preferences schema; P04 preset, P05 internal profile, P07 registry independently typed, other kinds unsupported until exact schema approved; CAS |
| LoadConstraint | different exact source UUID; both within scope; observed order not game precedence; unknown dependency advisory; cycle is conflict not automatic repair |
| CompositionSelection | replacement iff REPLACE; member exact committed workspace manifest; preview only, no raw arbitrary file |
| DependencyIssue | at least related or error; missing/ambiguous/unsupported distinct; not inferred relation |
| PackageConflict | canonical relative only; decision not approval; exact current destination fingerprint and separate A4 grant; no overwrite protected root |
| ToolArgsEnvelope | I13 OFF; no generic arbitrary JSON-to-command, local host creates RequestContext; reject unknown/extra keys; no Save/Addon/manager effects |
| DocumentRequestTarget | P04 exact trusted handle+scope, required evidence cannot be suppressed; output approval separate; A18 direct viewer adapter may construct trusted input; no PDF/MD, no raw Save |
| SupportDecision | support, evidence and actual execution independent; no new official enum; unknown not supported |
| ResourceLayoutElement | positions and units unknown if not observed; dimensions nonnegative; view transform separate from native coordinates; no game runtime claim |
| NavigationIntentTarget | exact route and required ref capability; target absent only allowed for menu or approved same context; P09 dirty guard; stale requery, no fallback data ID |
| DiagnosticQueryTarget | scope discriminator and exact target consistent; count independent of page; partial aggregate unknown; no raw paths |
| IssueRecheckReceiptTarget | trusted fixed owner only, same exact predicate+scope and current revision vector, complete coverage and accepted watermark; unknown effect keeps OPEN |
| SaveReadScopeBoundary | existing SourceType.SAVE exists at pinned V1 identity code, but not registered SourceScope or index precedence; source_ref session-only, manually selected; no raw external serialization; no actual decoder assumptions |

정확한 nested field/type/nullability는 B02 nested_candidates. preview≠grant≠commit, trusted host 권한, immutable typed DTO, arbitrary dict/command 금지. 결과 OK/PARTIAL/ERROR/CANCELLED와 실제 효과, unknown/empty 분리. 모든 canonical signature/AST/DI/dispatch, per-leaf AC 검수 별도.

### 저장 owner 및 스키마 — 실제 상태와 목표

| Owner | 현재 | 후속 설계/권위 |
| --- | --- | --- |
| I05/A04 | 메모리 SQLite 11테이블 | app index DB, identity·retired 보존/파생 재빌드 가능 |
| I08/A13 | MemoryTransactionStore | Workspace immutable revision, journal/current pointer; commit만 권위 |
| I11/A01/A10/A11 | session 설정/등록 | 앱 typed collection 별도 CAS, 원본·외부 효과 금지 |
| I12/A19 | session 진단 | 별도 진단 DB 후보, 실제 효과 권위 없음 |
| I09/A17 | 출력 제한 | 검증된 committed Workspace의 별도 Mod package·receipt |
| I10/A18 | 출력 제한 | 문서 별도 목적지/receipt, game package 아님 |


[B03 원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B03-V2-V3-PERSISTENCE-TRANSACTION-AND-MIGRATION-CONTRACT_v0.1.json) I05 현재 [store.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/backend/index/store.py) :memory: SQLite와 B03 키/권위:

| 테이블 | 키/역할 | 권위 |
| --- | --- | --- |
| source_state | source revision/generation/stale/pending/retired | derived state; never authority for registration |
| retired_sources | source_id | durable identity retirement; do not drop on rebuild |
| identity_map | PK(source_id,data_type,data_id,definition_context); unique record_id | durable identity; record_revision monotonically increasing, tombstone |
| records | record_id→identity_map; source,type,data_id,revision,payload | derived normalization; exact record id |
| files | PK(source_id,path), fingerprint, parse/raw | bounded derived data; no original mutation |
| resource_files | FK files | derived metadata only |
| localization_files | FK files | raw and diagnostics, not edited translation authority |
| localization_entries | PK(source_id,path,language,entry_key,occurrence) | verified known key; never insert fabricated ID for unresolved hash |
| search_values | FK records, ordinal | derived values and spans |
| claim_targets | FK records; typed target claim | candidate relation only, not confirmed effective target |
| index_meta | revision | single published revision; one row, application invariant |

후속 4개: storage_meta, source_publication, localization_occurrence_meta, unresolved_localization_observation. B03 i05.base_ddl 및 corrected_delta_sql만 사용; 이전 permissive SQL 우선 금지. exact source/generation/revision/scope 재검증 후 complete publication 단일 SQL transaction, 부분/실패 rollback, 이전 publication stale, trusted retirement만 tombstone. clear derived/재빌드 시 identity_map·retired_sources 유지. checkpoint v1/v2 독립 trusted digest/안정 ID 유지; FK ON, SQL 함수/버전 registry, single writer/backup, journal mode·실제 Windows 검증 전 확정 금지.

### Workspace·설정·복구
승인 D08-A 앱 자료/내부 계획 A11/I11, D08-B I08 지원 serializer·이미지/GIF PNG 추출만. A13 sole writer, A14 exact validation. [transaction.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/backend/workspace/transaction.py) 현재 memory 기반.
B03 물리 후보:

| 경로 후보 | 권위/제약 |
| --- | --- |
| current.json | only current authority when matching confirmed journal and manifest |
| `revisions/<revision>/manifest.json` | immutable; digest computed excluding own digest field, canonical serialized bytes; origin raw paths internal only |
| `revisions/<revision>/files/<relative_path>` | immutable snapshot; preserve unknown and encoding; no links/reparse |
| `journal/<transaction_id>.json` | write-ahead state; verified before current pointer considered committed |
| `staging/<transaction_id>/` | isolated temp, no registry entry |
| `recovery/<recovery_id>/` | not committed; never output directly |
| `backups/<backup_id>.json` | reference immutable historical revision; user saved backups excluded from automatic cleanup |
| `validation/<report_id>.json` | only bound to exact fingerprint/index/ruleset; not approval |
| `receipts/<operation_id>.json` | replay detection; no secret approval token persisted |

| 상태 | 의미 |
| --- | --- |
| PREPARING | journal with exact previous/proposed pointer, draft and operation fingerprints |
| PREPARED | staged bytes and manifest verified; bound validation and local one-use grant recheck before promotion |
| PROMOTED | immutable revision present, pointer may not yet be confirmed; this is not COMMITTED |
| COMMITTED | pointer readback, matching manifest and confirmed journal; registry may expose |
| INDEX_PENDING | commit stays saved, derived index refresh failed/pending; no rollback |
| COMPLETED | exact refresh receipt, no repeated commit |
| ABORTED | known no effect or old pointer independently verified |
| RECOVERY_REQUIRED | ambiguous pointer/effect/manifest/journal, block affected project |

검증된 stage/manifest/old pointer·draft fingerprint→별도 grant와 lock/recheck→same-volume pointer switch 후보→readback+journal 확인 후 registry-visible→A13→A04 명시 refresh. before switch ABORTED/old normal 유지; 불확실 pointer RECOVERY_REQUIRED; confirmed commit 이후 index 실패 INDEX_PENDING(저장 유지). 동일 operation/digest receipt 재사용, 변경 conflict, unknown blind retry 금지. lease·사용자 backup 보호, restore는 새 draft, autosave는 recovery/dirty. HS18 내부 typed config 및 lineage 유지, 별도 DB/실제 내구 저장 아님. B03 i08 entries/transaction/failure/retention/gates에서 정확 필드·기본값 조회.
I11 [preferences.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/backend/settings/preferences.py) SessionPreferencesStorage. B03:

| Collection | 소유권/제약 |
| --- | --- |
| registration | exact root_ref/source_id/type/mod_id/revision/status/internal canonical path, source identity and retired refs; A01→A11 |
| settings | typed SettingsSnapshot section patches; separate UI/game/reference/document/target language; no token secrets |
| favorites_and_pins | exact FavoriteTarget and Pin; unresolved target retained; no silently rebind by data_id |
| search_history | existing max20 and enabled; duplicate recent first; clear explicit; independent saved query conditions |
| user_libraries | existing build/comic/relation refs; translation glossaries/style/rules/TM/prompts and guide refs; typed scope, version, active pointer; no source duplication |
| mod_profile_internal | ordered exact source refs, profile revision, internal plan only, observed actual state separate; P02 invokes A11 after A15 plan |
| translation_reference_versions | immutable official corpus versions, active pointer, user data independent; update/restore validates and retains prior active on fail |

후속 후보 challenge_preset/extension_registry/modding_technique/localization_reference, exact typed codec 및 per-kind revision; CAS lock→canonical stage→backup·fingerprint 재검사→replace 후보→readback. 실패 old normal, 불확실 recovery required. 등록 원래 codec 유지, unreadable을 empty로 초기화 금지. grant/비밀/Save/result/session handle 영속 금지. I11의 실제 외부 exchange/manager는 별도 권한 후보.

### 이관
B03 migration: owner별 정확 schema/path/identity→명시 승인/lease 및 backup→copy transform→counts/ID/revision/hash/FK/integrity/readback→검증 후 owner별 activation. 미지원 schema 보존/중지; 실패 old normal, 불확실 reconcile; 다른 owner commit 암묵 rollback 금지. I05 durable identities 보존, I08 file_id/origin/manifest/parent revision 보존(초안은 recovery), I11 typed collection/Route tombstone 및 unresolved ref 유지, I12 legacy issue 보존/미분류·unknown count. ledger는 기존 owner namespace, 권한 토큰 영속 금지. 실제 제품 이관 NOT_RUN. 세부 per_owner와 shared_sequence 원문 선택 조회. 

## R3 — Common Detail Design: UI/UX·Route·비동기·언어

V1 [PLAN05](https://app.notion.com/p/42dc68f5db4c8132be91cec79caa1b5c) 승인 10/10, [UI/UX 통합 설계](https://app.notion.com/p/430c68f5db4c815c8aded80522af44e0) R01~12 검토 완료, UX10 HOLD. 72개 컴포넌트(필수50/선택15/보류6/제외1), AppShell/Toolbar/Sidebar/content/StatusBar, 공통 Search/Filter/Sort/Related/Raw/LOC/Pin/Favorite 및 필요 화면만 적용. HTML/CSS/JS는 설계용, 제품 Qt 실제 시각/접근성/반응형 검증 별도. 기존 Figma 보류 유지.

현재 main [navigation.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/backend/services/common/navigation.py) RouteRegistry는 resolve_menu(unknown/deferred_v2/not_implemented/ready)와 resolve_record를 구분. hero.viewer/build/codex/skin은 정확 hero_class RecordRef + record_revision 및 READY에서 record 지원, hero.settings는 메뉴와 별개 record_route_not_implemented. 다른 지원되지 않는 exact ref를 첫 번째 record로 대체 금지. [bootstrap.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/bootstrap.py) worker composition, [read_session.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/shared/contracts/read_session.py) ReadCommand typed intent. actual route readiness/physical DI는 B07 기능별 재검증.

[P09](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/P09-V2-V3-ROUTE-UIUX-AND-SERVICE-INTEGRATION-CONTRACT_v0.1.json) 후속 V2/V3 대상: V1 51, V2 49, V3 55 소분류(9/51, 9/49, 10/55), 104 versioned rows/55 unique target IDs, 45 기존 ID 재사용 후보씩, 10 신규 후보; 130 방향 중 97 static endpoint 후보/25 dynamic 또는 unresolved/8 held. 784 V2 화면×컴포넌트 분류(M397/O342/N17/E28), V3 6 신규 화면 프로파일/13 domain binding. 모든 신규 binding UNBOUND. 46/46 synthetic은 기존 설계 모델 기록, 실제 제품 시험0. P09 상세 route_id/required_context/owner_ports/host_pairs·component contract는 해당 JSON 행으로 조회.
- RouteDescriptor{route_id,group_id,version_range,subview_ids,label_key,required_context,capability,support,reason} (후속 후보)
- NavigationIntent{origin_route,target_route,subview,exact RecordRef/SourceRef/FileRef,workspace/build_ref,revision_vector,request_generation,action_kind} (후속 후보)
- NavigationContext{origin_route,subview,query,filters,sort,view_mode,scroll,selection,source_scope_ref,index_revision,workspace/build_ref,dirty_owner_ref} (후속 후보)
- RouteResolution{supported,reason,target_route,subview,exact_ref,required_requery,restore_plan} (후속 후보)
- A09 resolves only static metadata and trusted capability state, no data validation by DB; UI obtains exact current ref via A05/A06 and validates owner context.
- Ready means implemented and currently supported for exact operation, not permission to edit. Missing/ambiguous/deleted/stale/unsupported distinct; no default first record or same DataID alternative.
- Ordinary navigation preserves dirty Workspace/build; replacement/close/exit requires save/discard/cancel. Failed save/cancel keeps current view and history. Settings unapplied dirty remains explicit. No auto-save/discard from navigation.
- Back history actual visited views up to 100; restore exact query/filter/sort/view/scroll/selection; requery current scope and exact ref if stale; deleted→supported list with reason; scope exclusion preserve ref and hide detail; no forced scope reset. Modal/tab/preview/Back independent unless actual documented route transition.
- Scope staged Apply/Cancel, empty valid; generation changes not index revision or rescanning; async response current route/ref/revision/generation check, stale view result ignored, actual receipt preserved.
- External browser/addon launch separate intent not internal history; MCP no navigation/settings; source and Save RO, actual game export separate.
P01/P02 only allowed paths, no P02→A19; PERF/diagnostics consumed via trusted P01 projection. A09 pure no DB/FS/UI side effect; selection/route != capability/approval. A11/I11 app settings only; P07 broker/launch unbound. Existing P03 ports and P06 read/dry-run only. A13 actual writer, A17 separate Export, A18 document, P05 A5 unbound. Existing graph 40/97 unchanged.

### 버전별 Route 이관 후보 (실제 이관 NOT_RUN)

| 과거 route_id | 대상 | subview | 조건 |
| --- | --- | --- | --- |
| codex.quirk | codex.quirk_disease | quirk | PREVIEW_ONLY_EXACT_SEMANTIC_SCOPE_AND_PERSISTED_ID_REQUIRED |
| codex.disease | codex.quirk_disease | disease | PREVIEW_ONLY_EXACT_SEMANTIC_SCOPE_AND_PERSISTED_ID_REQUIRED |
| codex.skill | codex.raw_data | skills | PREVIEW_ONLY_EXACT_SEMANTIC_SCOPE_AND_PERSISTED_ID_REQUIRED |
| codex.narration | codex.raw_data | narration | PREVIEW_ONLY_EXACT_SEMANTIC_SCOPE_AND_PERSISTED_ID_REQUIRED |
| codex.media | codex.raw_data | 미결정 | AMBIGUOUS_SOUND_OR_VIDEO_PRESERVE_AND_ASK |
| tools.translation | tools.resource_manager | localization_fonts | PREVIEW_ONLY_EXACT_SEMANTIC_SCOPE_AND_PERSISTED_ID_REQUIRED |

CL-06: actual persisted key/source/RecordRef/schema inventory; typed semantic mapping (including exact internal tab); unresolved tombstone, no arbitrary DataID match; user confirmation, backup, separate copy, validate counts/hash/revision and exact refs, activate atomically; failure preserve old. No automatic reverse, no game/Save/Export change. codex.media requires explicit sound/video context; not forced to one. favorite/record pin/sidebar pin independent; old external permissions not inherited.
V3 전투 시뮬레이션 별도 화면은 V1/V2 승인 전투 범위 소급 변경 아님. 모드 분석기는 관리 구조/변경/의존성과 제작 기법/구현 방식 분석의 소유 분리, 모드 생성 내부 가이드/MTL, 자원 관리자 번역/폰트. P09 내부 진입·정확 문맥 및 V2→V3 report.main 후보 유지. 외부 실행·권한 자동 승계 금지.

### 프로그램 언어 및 게임 Localization
[PLAN05-08 Settings](https://app.notion.com/p/42dc68f5db4c81fcb477fa95c7da9738), [언어 고정 인계](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/9dd596795d403e9b7a391510f439e83645cdac40/docs/architecture/ui-terminology/UI-LANGUAGE-BASELINE-HANDOFF_v1.0.md). 기본13+ko2 1, 각1189키 정적 기준본 완료; UI JSON UTF-8 Languages/, 선택→영어→내부키, 게임 선택→참조→영어→data_id, 소스 근거 및 해시. 사용자판 ko2 독립 전체 카탈로그; 희소 override 구현 아님. 실제 loader/전환/fallback/font/layout/UAT·동일 빌드 LOC2·권리 검증 별도. V1 PR76 읽기 진단만 실제 병합, LOC2 unsupported/편집 미활성. 새 UI 문자열만 기존 en 기준키/변수/문맥과 대조, 기존 사용자의 번역 보존.

## R3 — Common Detail Design: 신뢰·권한·진단·출력·검증

### I11 외부 연동 — B04 후보
[B04 원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B04-V2-V3-I11-EXTERNAL-ADAPTER-AND-EXCHANGE-OWNERSHIP-CONTRACT_v0.1.json). 기존 MP02 I11 app-only가 승인 범위; 외부 manager adapter/typed exchange는 Master owner overlay 승인 및 실제 version/schema/capability 전 UNBOUND. MINT 조건부 요구 승인≠효과 승인. A15 순수 compare/map/order; A11/I11 좁은 adapter 후보만 외부 대상. I12 transport/진단, I08/I09/I10/I13 별도.

| 흐름 | 입력/처리/실패 |
| --- | --- |
| 내부 프로필 | exact immutable profile revision/CAS; 외국 UUID/path는 불신; mapping 미해결 draft, 임의 SourceRef·삭제 금지 |
| 제한 exchange | MOD_PROFILE/CHALLENGE_PRESET만 후보; 선택 regular file, bounded strict decode, unknown schema/duplicate/실행·link 거부; 별도 preview/approval, hash recheck/CAS; export 별도 safe target·backup·readback |
| 외부 manager | OBSERVED→COMPARED→PREVIEW_READY→BACKUP_VERIFIED→APPROVED→PREPARED→APPLYING→READBACK→CONFIG_APPLIED; exact target/fingerprint/backup/grant·lock; 불명확 효과 recovery required; 승인 없는/third-party overwrite 금지 |
| 결과 | source priority/계획/manager config/recognition/actual runtime order/historical Save 관측은 독립, CONFIG_APPLIED≠game success |


B04 15 ports/7 adapter ports/24 DTO/13 states 상세 원문; A01/A05/RIGHTS, schema/owner/실제 storage/transport/UAT OPEN. 31/31 합성은 과거 증거.

### I12 신뢰·Add-on·진단 — B05 후보
[B05 원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B05-V2-V3-I12-TRUST-ADDON-DIAGNOSTICS-AND-LOG-WRITER-CONTRACT_v0.1.json). 기존 I12 worker/logging·A19 policy 유지. 후보 5 책임 Worker Runtime/Trusted Result Registry/Add-on Broker/Diagnostics Store/Diagnostic Log Writer, 실제 owner overlay 미승인. [diagnostics.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/backend/services/common/diagnostics.py) 및 bootstrap은 현재 session 기반.
ToolResultRef 후보: result_id: UUID; session_id: UUID; operation_id: UUID; generation: int; producer: fixed owner enum; result_kind: fixed discriminator; payload_fingerprint: Fingerprint; scope_fingerprint: Fingerprint; schema_version: str. host fixed producer/typed immutable payload/schema/digest/op/generation/scope 검사 후 OK 또는 사용 가능 PARTIAL만 mint; exact registry/session/consumer allowlist/current permission/revision/expiry 재검사 후 owner private projection. 사용자 제공 ref/hash/TaskEvent alone 불신. session-only·lease·revoke, grant/handle 영속 금지; raw Save/manager/비밀/직접 I12/I13/addon 접근 금지. B05 trust.p04_producer_allowlist/p05_extension_candidates를 사용, P05 확장 kind 미승인.

| 권한 후보 | 조건 | 효과 owner | 금지 |
| --- | --- | --- | --- |
| A0 | approved exact Source/RecordRef and redacted bounded projection | A05/A06/A08 | no raw FS/DB/Save/secret |
| A1 | verified calculation, virtual state only | A06/D03 | no implicit A0 or mutation |
| A2 | typed proposal and nonmutating preview; explicit scopes for any reads | A13/A14 | no staging/commit/export |
| A3 | separate local one-use grant bound to exact approved preview/target/revisions | A13/I08 | only owner performs effect; actual A01 and support required |
| A4 | separate local one-use grant, committed validated snapshot and exact destination | A17/I09 | no automatic install or overwrite |
| A5 | separate local one-use grant, verified protected-root-external interface, backup/readback/restore | P05 A11/I11 | unbound owner overlay and actual external adapter; no direct addon effect |

A0~2 read/virtual/proposal 한정, A3~5는 local UI proposal→별도 one-use owner grant; 실제 IPC/broker/OS sandbox unbound, default deny, LINK ON 나머지 OFF, 등록≠설치/실행, 재시작 자동 launch/grant 복구 금지. revoke 선차단, 실제 commit receipt 유지, unknown recovery. 
B03 I12 진단 SQLite 6테이블 후보:

| 테이블 | 역할 |
| --- | --- |
| diagnostic_meta | schema/snapshot revision, monotonic accepted event watermark, completeness |
| issue_episode | canonical typed cause/target/field tuple, episode/state/severity/classification |
| accepted_event | event ID and producer/op/generation/sequence, payload digest, monotonic accepted watermark |
| log_entry | independent redacted log rows; deletion never cascades to issues |
| task_receipt_projection | redacted owner receipt outcome, not source-of-truth effect |
| issue_resolution_receipt | exact trusted owner predicate/scope/revision/watermark/evidence |

P01→A19→I12 fixed trusted event; event identity/digest/op/generation/sequence 및 monotonic watermark, exact replay no-op/변경 conflict; 동일 transaction accepted_event/episode/log/receipt/revision. resolve는 trusted owner exact predicate+scope+current revision/full coverage/latest watermark/known effect/ABSENT_VERIFIED만 CAS. 삭제/disable/부분 absence는 해결 아님. 재발 새 episode; 8 분류+residual, ERROR global count와 WARNING, incomplete unknown(가짜 0 금지). UI 동일 immutable snapshot, log 삭제/rotation과 issue/ledger 분리. storage failure bounded fallback/이전 정상본/owner receipt 불변. 실제 진단 DB/Windows/replay/restart 미검증.
로그 출력 후보 A19 preview/explicit local approval→I12 constrained TXT/CSV/JSON UTF-8 serializer/writer, I10/A18과 구분. fixed snapshot/filter/digest/field redaction/target fingerprint, CSV formula-safe 후보, raw secret/Save/path default redaction, no-clobber 또는 동일 log 대상 명시 overwrite+backup, stage/reopen/readback, unknown recovery, log 출력≠issue resolve. retention 30d 기본(7/30/90), 10MB/file·100MB total rotation은 후보, DB와 동일시 금지. 세부 B05 log_writer 및 B03 i12 DDL. 합성94/94·B03 18/18·B02 24/24는 이전 설계 모델, 제품 효과0.

### 출력·권한·검증 경계
V1 PLAN09 상세 아래 기존 본문 유지: A17/I09 Custom Mod, A18/I10 PPTX/XLSX/DOCX/TXT, I13 MCP OFF·실제 지원/권한 교집합·local approval. P04 Save manual session-only RO, A06 분석/A18 안전 Report projection; raw Save/manager·임의 명령/비밀 유출 금지. A13/I08와 별도 Export 승인·권리·지원 포맷·Windows 안전 fail closed.

| 기존 AC | 공통 설계 연결 | 검증 경계 |
| --- | --- | --- |
| COM-AC01/02/03/12 | Source/Index/identity/search/LOC 및 오류 | D01/02/04, TV-D, 실제 데이터/LOC2 |
| COM-AC04 | Route/Back/context | 실제 exact binding·회귀 |
| COM-AC05/06/07/08 | A13/I08/A14/A17/I09 | A01/WRITE·A05/PACKAGE·SAFE/TV-W |
| COM-AC09/10 | I13 동일 조회/권한/OFF | MCP·권리·실행 |
| COM-AC11 | A18/I10 4형식 | renderer/권리/readback |


기존 AC 역할 색인이지 새 ID/수락 승인 아님. R3 1차 공통 실제 소비용 본문 통합, 전체 부분 완료. 120 후보 전수 물리 시그니처, 개별 AC/TV·AST/DI/dispatch, 실제 DB·Windows/Save/LOC2/rights, B07~09 및 실제 선행 능력, V4~6 물리 상세 잔여. R1/R2 기존 승인/수치 유지, FULL TASKS NO-GO 유지; 관련 B07 기능별 병행 가능. 신규 제품 시험/CI/코드/main/승인/ID/DB/Tasks/파일 없음.

| 원문 고정 근거 | blob |
| --- | --- |
| [B02-V2-V3-PORT-AND-NESTED-DTO-CONSOLIDATION_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B02-V2-V3-PORT-AND-NESTED-DTO-CONSOLIDATION_v0.1.json) | 384e580dc89c63b58a8bf903f9242a579f80fb7a |
| [B03-V2-V3-PERSISTENCE-TRANSACTION-AND-MIGRATION-CONTRACT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B03-V2-V3-PERSISTENCE-TRANSACTION-AND-MIGRATION-CONTRACT_v0.1.json) | c37e5f5d692742e1e6be597c0f68064da4e86415 |
| [B04-V2-V3-I11-EXTERNAL-ADAPTER-AND-EXCHANGE-OWNERSHIP-CONTRACT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B04-V2-V3-I11-EXTERNAL-ADAPTER-AND-EXCHANGE-OWNERSHIP-CONTRACT_v0.1.json) | 400e1d78cfffc497034edec0916025aa6801b403 |
| [B05-V2-V3-I12-TRUST-ADDON-DIAGNOSTICS-AND-LOG-WRITER-CONTRACT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B05-V2-V3-I12-TRUST-ADDON-DIAGNOSTICS-AND-LOG-WRITER-CONTRACT_v0.1.json) | 1b931c0959262fabad6dda417e38aed79ae1ec22 |
| [P09-V2-V3-ROUTE-UIUX-AND-SERVICE-INTEGRATION-CONTRACT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/P09-V2-V3-ROUTE-UIUX-AND-SERVICE-INTEGRATION-CONTRACT_v0.1.json) | 94bce4b0332b25365c6642762cf472fdf98f770f |


조회 방식: 현행 Notion 설계 02(데이터/API/저장), 03(UI/Route/언어), 05(신뢰/권한/검증) 중 대상만 확인. 이 절은 최초 R3 상세 추출본 ed3112e91f23a394281d44e3281e2c18ef1bb8c0의 내용을 압축하여 기존 B02~05/P09 원문 선택 조회로 대체한 현행 작업용 본문이다. 정확한 필드·DDL·전수 후보는 위 pin에 남아 있으며 삭제/승격되지 않았다.

## V1 기능별 설계 — 영웅
### 1. 하위 작업 및 추적성 확인

| 단계 | 결과 및 근거 | 상태 |
| --- | --- | --- |
| 07-01/02 | 현행 Specify 6개/공통·구버전·추적 조사, J01~10 문서 누락 보완, RecordRef/DTO/모듈 경계, HB-U03 DEC01~03 승인 | 설계 검토 수행 |
| 07-03 목록 | HL001~008/HC001~007 고유15, D01~13, V01~10/T01~09 및 X01 승인. [SDD-HERO-LIST-001 — 영웅 목록·영웅 카드 요구사항 — v1.1](https://app.notion.com/p/42ac68f5db4c810bbbc1e2c39a0789c1) → FE/API/PLAN/TEST-HERO-LIST, 역방향 기존 V/T ID로 원문 조회 | 상세안/검수 |
| 07-04 뷰어 | [SDD-HERO-001 — Hero Viewer 요구사항 — v1.1](https://app.notion.com/p/42ac68f5db4c8136ae2ac5e04f173926) FIN04, HV-MODE001~005/ RANGE001~003/DESC001~008/BUILD001~008/FORMATION001~010/TARGET001~008/PARTY001/RESULT001~011(012~013 후속), 기존 Phase1 33개 조항, HV-NFR001~015/HV-C01~12. FE/API/BE-HERO 및 TEST-001 HV-AC001~036/HV-TECH001~014 연결 | 상세안/검수 |
| 07-05 구성 | [SDD-HERO-BUILD-001 — 영웅 구성 요구사항 정의서 — v1.0](https://app.notion.com/p/42ac68f5db4c810cb520f5f6ea9b738c) HB001~010/U01~05/SM001~012 고유27, CORE/TEST-001, A11/I11 앱 Build DEC01~03, A06/D03 계산, Viewer snapshot | 상세안/검수 |
| 07-06 도감 | [SDD-HERO-CODEX-001 — 영웅 도감 요구사항 정의서 — v1.0](https://app.notion.com/p/42ac68f5db4c818eb386e7b42c009ae7) HD001~007/U01~04 고유11, SM010은 구성 공유 참조만, COMMON/TEST 및 HD-U01/U02 A안 승인 | 상세안/검수 |
| 07-07 스킨 | [REQ-HERO-SKIN-001 — 영웅 스킨 요구사항 — v1.0](https://app.notion.com/p/42ac68f5db4c816b8767deef19534586) 원문 상세행 270개/AC77/TV61, 4개 P2 후속, 미승인 preview 제외. FE/API/PLAN-HERO-SKIN 및 07-10 상세 색인 | 상세안/검수 |
| 07-08 설정 | [영웅 설정 — SDD 요구사항 정의서](https://app.notion.com/p/42ac68f5db4c81979413d14d06016adc) HSET001~014/CORE001~009/SET02-01~10 고유33 표 ID, SET01~10 정책, NEW001~014 체크리스트 별도. COMMON/PLAN04-07/TEST-001 및 07-08 UI | 상세안/검수 |
| 07-09 교차 | X01~08 처분, X01 승인, X02/03 문서 정합화, X04~08 기술·계약·시각 조건 명시 인계 | 검수 수행 |
| 07-10 통합 | 원문 ID 재집계/역색인/잔여 및 승인·다음 단계 인계 | 조건부 종료 검토 |

카운트는 출처별 고유 ID이며 서로 다른 요구/정책/수락 기준/공유 참조를 합산한 신규 분모가 아님. 기존 503/808 등 역사 추적 분모 및 69 overlay/판정 생성기 유지.

현행 명시 우선: X01 A안(게임 선택→참조→영어→data_id, 중복 단계 생략, UI 선택→영어→내부키 별도). 12-07 HD-U01 공식 제작사 배포 만화와 해당 영웅 모드 내부 포함 만화만, 별도 만화 모드/일반 유저 창작 제외. 출처 검증 전 공식 표시·실제 렌더 금지. HB-U03/HD-U01/U02 A11/I11 제한 앱 저장 승인과 실제 물리 저장·계산·Spine·Save 검증 구분. V3 전투 시뮬레이션 개정은 V1 기존 승인 범위 소급 변경 아님.

## V1 기능별 설계 — 도구
### 1. 통합 검수 및 추적 결과

| 단계 | 결과 및 근거 | 처분 |
| --- | --- | --- |
| 08-01/02 | 원문·V1 범위 조사, 기존 모듈 경계 및 D08-A/B 제한 책임 확대 승인, 08-02 결정 기록 | 설계 수행 |
| 08-03/04 번역 | LOC001~027: 26개 V1 적용, LOC014 제외. P0 최소 조회/편집/검증/저장, 기존 고급 우선순위 유지. PLAN03-06/04-03/04-07 및 TEST-001 | 상세안/검수 |
| 08-05 모드 관리 | MODMETA001~002/MOD001~005/ADV001~004: 10개 적용(메타 2개 공동 정의), ADV004 V1 제외. A15 분석, A11/I11 내부 계획, A13 실제 편집 | 상세안/검수 |
| 08-06/07 모드 생성 | MB01~20 및 AC-MB01~20 개별 20/20, 기존 MB-AC01~10 참조. A16 새 Workspace 제작, A13 명시 commit registry, A14 검증, 별도 A17 | 상세안/검수 |
| 08-08 문서 내보내기 | DOC001~007 원문 7개 및 COM-AC11, EXPORT001 공통 참조. A18/A06/I10, 네 출력 형식, 실제 PPT/레이아웃 미확정 | 상세안/검수 |
| 08-09 | 서비스·저장·검증·출력·권한 및 V1/V2/V3 교차 검수, 구현 후보 및 영향 기능별 제한 | 검수 수행 |
| 08-10 | 원문 및 기존 AC/TV 추적표 대조, 범위 보완 2건, 종료 조건과 후속 인계 | 조건부 종료 검토 |

[TEST-001 — 실파일·기술 검증 계획 — v1.0](https://app.notion.com/p/418c68f5db4c818c9ab2de5773027a13) 08-10 추적 색인에 65개 문서 ID(LOC27/MODMETA2+MOD5+ADV4/MB20/DOC7) 연결. [GitHub 기존 808 추적표](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/docs/plan-01-traceability/docs/architecture/PLAN-01-808-AC-TV-RECONCILIATION.md) blob 734e23cb5cc717d394b01a6d25e6bac58233a98a 에서 LOC/MODMETA/MOD/ADV/MB 정확 ID 행 58/58 확인, DOC7개는 개별 Notion 원문/수락 조건 및 공통 COM-AC11 연결. DOC-\* 정확 ID 행은 808 자료에서 확인되지 않아 새 808 분모로 추가하거나 기존 연결이라고 주장하지 않음. 65/65 문서상 색인, 누락/중복0, V1 적용63/제외2. MODMETA 두 ID의 개별 의미 UNKNOWN, 공동 AC-GROUP-MOD-META. 기존 503/808 분모 및 69 overlay 유지. EXPORT001 별도 공통 참조, EXP-CUR001~010 전용 출력 및 011~014 V2 승인 참조 보존. 기존 AC/TV로 역조회 가능한 설계 색인이지 개별 시험 충족 또는 전체 프로젝트 전수 감사 아님.

### 2. 최종 범위 보완

- ADV004: 기존 원문 목표 보존, GitHub 추적표 V1_EXCLUDED 및 RES02/V1 CSET 제외 우선. 독립 게임 설정 생성기·CSET013 구현 미지원, 기존 지원 편집기 연결/사유 표시만. 08-05/09의 모호한 지원 표현을 확정 구현 범위로 해석하지 않는다. LOC014와 함께 V1 제외 2개.
- LOC002: CFG03 L01~27 및 PLAN05-08의 A11/I11 프로그램 UI 언어 JSON UTF-8 Languages/ 설정 계약 재사용, 기존 .txt는 역사 이력. A07 게임 번역·I08 Workspace serializer와 별개. UI 선택→영어→내부 키, 게임 선택→참조→영어→data_id. 08-03 공통 서비스 범위 정정.
- MB19/AC-MB19는 RES02 최신 지원 담당 설정 및 미지원 사유/문맥 유지. MB-AC10 UI/MCP 동일 권한/revision 및 미구현 미노출, I13 신규 A11 호출 금지. D08-A/B 소유권 승인 및 기존 40/97 유지. 실제 AST/DI/dispatch 시험 미수행.

기존 [PLAN-03-06 — Localization 설계 v1.0](https://app.notion.com/p/42cc68f5db4c8124baa0ce4edddd0ab3), [PLAN-04-08 — 작업 서비스 공통 계약 v1.0](https://app.notion.com/p/42cc68f5db4c811286f6c37d74365ece) 보완 반영, 원문/ID/승인 이력 유지.
상단 최신 정정 우선: PPT 예시 이미 확보, 추가 제공 불필요. V1 공통 PPTX/XLSX/DOCX/TXT, V2 전용 템플릿/Report 소급 금지. actual renderer·권리·수락 검증 OPEN.

## V1 출력·MCP (PLAN09 상세)
## 09-02 Custom Mod 출력

A17→A14/I08/I09, I09→D01. 데이터 파일 > 모드 내보내기, 직접 Export 또는 A16 통합 후 P02 독립 A17 호출, 둘 다 동일 최종 검증. 읽기 전용 committed revision/scope 확정→필수 관계 closure 및 실제 파일·metadata·경로·hash/지원 규칙 검증→PackagePlan 및 목적지 확인→명시 별도 승인→재검사→I09 격리 staging→실제 manifest/bytes 및 필수 규칙 대조→안전 게시→receipt. dirty 상태 저장/취소 또는 명시 이전 저장본 선택; 자동저장/recovery draft 사용 금지. 생성/게임 인식/활성화/실제 적용 분리; 자동 설치·원본 변경 금지. project.xml/modfiles.txt/파일 구성 실제 필수 규칙은 A5 확인 전 단정하지 않음. 기존 H05/06/W23 최초 성공 이력 workspace_id 단위 별도 보존, P02가 A13 registry와 A17 history 조합. A17→A13/A16 금지.

## 09-03 문서 출력

A18→A06/I10. PLAN08-08 frozen DocumentDataset, single/selected/filtered-all/all 및 실제 선택 순서·scope·출처·revision·언어·누락·근거 보존. Type/Format 독립, PPTX/XLSX/DOCX/TXT만 현행, raw/해석/조건부/계산값 구분, 미검증 확률 금지. I10 출력별 직렬화, 재열기·구조/의미/인코딩/실제 파일 검증. PPTX 카드/연속 분할, XLSX typed cells(문자열 수식 실행 금지), DOCX 제목/표/이미지, TXT UTF8 이미지 제외. 권리와 지원 형식 확인, 외부 자동 링크/실행 요소 제외. DOC006 예시는 기존 제공 완료(상단 최신 정정 우선); 실제 template/layout/renderer 검증은 후속. A06 외 Tool dataset은 검증된 backend-issued projection 전달 방식 후보; 안전 검증 불가 시 해당 기능 제한, 전체 출력 요구 유지. V2 전용 템플릿/Report/템플릿 CRUD 소급 금지. A18은 Custom Mod registry/이력/게임 데이터 불변.

## 09-04 보호·승인·복구

PLAN02-08/10, PLAN06-07 공통 경계. ExportPreview, ApprovalRef와 exact workspace/scope/plan hash/ruleset/index/revision/destination fingerprint/operation binding. preview≠commit; 승인 후 경합/alias/reparse/hardlink/경로 교체/권한/공간/파일 손실 위험 재검사, 검증된 동일 볼륨 staging 및 원자 게시/저널 후보. 안전 입증 불가 실패 차단, 이전 정상본 유지. 복원도 명시 승인 및 재검사. 동일 operation/request 중복 실행 금지, 불확실한 crash 결과 reconcile, 사용자에게 실제 상태 표시. A1 Windows 안전 시험 및 A5 package 검증 전 실제 game-ready 출력 금지. 외부 코드 권리/원본/Save RO.

## 09-05 MCP 연결·도구

I13 adapter, 최대 allowlist A01,A02,A04,A05,A06,A07,A08,A12,A13,A14,A15,A16,A17,A18,A19; 공개 목록은 구현+권한+scope 실제 지원의 교집합만. I13→A09/A10/A11/P02 및 직접 DB/파일/셸 금지. 기본 OFF, 활성화 후 사용자 선택 Source/Workspace의 조회만 기본, 변경/삭제/overwrite/Export 개별 승인. 로컬 stdio 우선 후보, 실제 SDK/protocol/client 협상 시험 전 확정 금지. UI와 동일 서비스, UI 독립. exact IDs, 페이지/결과/verification/evidence, schema_version 및 strict argument validation, trusted adapter context, 외부 caller의 권한 위조 차단. 미구현 도구/가짜 결과 없음. 자체 채팅/AI API LOC014 없음.

## 09-06 MCP 승인·보안·실패

Preview, trusted local approval, apply 및 validate 분리, Export 별도 승인. 승인 목적/세션·범위·revision·fingerprint·operation 및 대상 결합, 외부 AI 자체 승인 불가. 정확 local approval 중재 방식 후보, 안전 검증 전 쓰기/Export tool 비활성. 최소 outbound, Save/민감 절대경로/비밀 기본 제외, 사용자 확인, redacted log/operation correlation/A19. OFF/revoke/disconnect 및 stale/중복·다른 payload 거부, 불확실 commit reconcile. Timeout/동시성/페이지/전송량 등 정확 한도 후속 실측. 외부 AI 추론과 실제 계산/관계 구분. MCP 실패 일반 UI 유지.

## R5 — 검증 및 개발 인계: 기능별 증거·출시 조건

2026-12-09 KST. 현행 승인·R1~R4 유지. 제품 시험을 새로 실행하지 않는 실내용 통합. 제작자 현황은 WORK-AREA-001, 구현 기록은 TASKS-001/PR/CI, 기술 검증은 PLAN06-09/독립 증거, 사용자 인수/출시 승인은 별도 권위. 공통 설계는 R3, 버전별 적용은 R4 재사용. 이번 매핑은 신규 AC/TV, 승인, 검증 결과 또는 Tasks 진입 권한이 아니다.

### 증거 판정과 개발 인계

권위: [PLAN10](https://app.notion.com/p/42ec68f5db4c817b8452db66b5c4a160), [TEST-001](https://app.notion.com/p/418c68f5db4c818c9ab2de5773027a13), [TASKS-001](https://app.notion.com/p/42ec68f5db4c81b39cffe0071550cd8b), [PROJ-001 출시 판단](https://app.notion.com/p/418c68f5db4c810dbca5c3b173f626c7). 기존 PLAN01~10 승인 10/10 및 MP01~12 상위 논리 종료 유지. R2 808 후보/805 활성/2 제외/1 번호 공백, AC anchor757/757, TV 역참조808/808은 구조/선정 원문 검수; 역사 NOT_RUN을 현재 모든 기능 상태로 재기록하지 않는다. 69 overlay 및 BL-R04/05·E04/FAV004/WORKS 예외 보존. 증거 없으면 UNKNOWN/NOT_RUN/BLOCKED_INPUT 등 실제 근거에 맞게 표시.

| 증거 수준 | 판정에 사용할 수 있는 범위 | 승격 금지 |
| --- | --- | --- |
| 승인 설계·정적 원문 | 정확 ID/Revision·소유권·허용 흐름·입력 조건 | 실제 기능 PASS |
| 합성·가상·격리 probe | 해당 fixture와 환경의 관측 결과 | 실게임/실제 파일 쓰기·권리·전체 AC/TV |
| PR/CI | exact checkout·head/base/tree, 실제 로그·job/step·빌드/설치 smoke | 별도 main CI, 독립 QA, 제품 UAT, 출시 |
| 실제 제품 시험 | 특정 빌드·실제 승인된 표본·환경에서 해당 AC/TV의 expected/observed, 오류/복구/원본 불변 | 미시험 기능·다른 버전 자동 승인 |
| 사용자 인수·출시 | 사용자 수락 기록, 지원 범위/잔여 조건 및 별도 배포 승인 | 가상 사용자/개발자 자체 시험으로 대체 |

기능별 인계 시 기존 REQ ID·Revision→해당 AC/TV 역할(직접/조건/회귀/참고)→적용 버전/공통 계약→선행 능력/실제 gate→정확 commit·환경/fixture·기대/관측·pass/fail/blocked·원본 해시·결과/잔여 조건을 기존 Tasks/Verify에 연결한다. 통합 문서에 실행 로그나 전수 등록부를 복제하지 않는다. 신기능·권한·지원 형식은 별도 승인. 계약 변경이 있을 때 영향받는 시험만 무효화/재검증. 승인된 독립 읽기/합성 구현은 해당 쓰기·게임 게이트와 분리; 모든 문서 정리 완료까지 중단하지 않는다.

### Alpha V1 — 구현 증거와 기능별 검증

2026-12-09 조회 main 81e21c07e6b7ed2a9e4f441281ff7e138d186443, [PR76](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/pull/76) merged=true, head 0cec40937cf344193767f75265ee5654a93309e1, main과 PR head tree 571c668260c017c30d74114c89e949abc06a79f3 일치. [CI122](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/actions/runs/48243869556) 실제 Windows job148097380207 로그: a5d0572 merge head into base, 450 passed in 39.77s, dependency/import/compile/Qt smoke/wheel build/install 모두 성공. 별도 main push run 조회 0, merge checkout의 전체 SHA tree는 짧은 ref 조회 실패로 미확인(따라서 exact tested merge tree 동일성까지 주장하지 않음). 기존 TASKS-001/WORK-AREA-001의 PR76 Draft 문구는 당시 이력. R06/R07 읽기 전용 번역 진단 병합 확인, LOC2/쓰기/자동 수정/Export 비활성, 실제 설치 자료/UAT 미검증.
[PR66](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/pull/66) Draft 미병합 head8b315dadd840888312f57fbf6c4bf8bdb5c9eb8c, [CI117](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/actions/runs/48127271694) job147693573088 로그 416 passed in 28.57s, 동일 pipeline 성공; Windows 경로 보호 8개 후보 시험은 별도 PR이며 제품 저장 승인 아님. PR65 10개 NTFS probe 병합 및 B06 당시 17그룹 1/12/3/1 분류는 역사 근거. I05/I08/I11/I12 volatile 확인은 R3 정적 검수, 실제 내구 저장 증거 없음.

| 기존 구현 범위 | 기존 수락·검증 근거(선택 색인) | 인계/완료 조건 |
| --- | --- | --- |
| T01 환경·CI | ENV06~12, H01/H11 | exact commit/build/import/설치 smoke, 환경 및 의존성/라이선스 증거; 설치·업데이트·rollback 별도 |
| T02 데이터/Parser/Index·번역 조회 | PLAN03, TV-D01~10, COM-AC01/02/03/12, LDB-AC01/06 | 실제 source 등록·반복/오류·정확 identity/revision/stale·검색/LOC 한국어·원본 증거; A04 matched LOC2 별도 |
| T03 공통 UI·Route·설정 | PLAN05, COM-AC04, H10/H13 | 실제 Qt/AppShell·검색/필터·Back/dirty/stale·Favorite/Pin·언어/접근성·DPI/IME·취소, UX10 별도 |
| T04 Workspace/Validation | PLAN06, TV-W01~16/SAFE/COM-AC05~08, H09/H14 | A01 보호 inventory/handle identity/권한/경합/lock·journal/pointer/복구·원본 해시; 승인 scope 및 recheck, commit 후 INDEX_PENDING 별도; 실제 쓰기 차단 유지 |
| T05 영웅 6개 | PLAN07, 기존 HS/HB/HV/HD/HSET AC/TV, H12 | 조회 정확 ref·스킬/관계/근거·virtual/actual 구별, 실제 계산/Spine/FX/권리/Save별 검증, 구성/스킨 정상본/복구; T05-05 부분 상태 유지 |
| T06 번역·모드 관리/생성·도구 | PLAN08, LOC/MOD/ADV/MB AC/TV | 실제 format/관측 vs edit·diff/load plan≠실제 적용, 명시 저장·검증/원본 불변, 지원·권리/LOC2/A01/A05; PR76은 읽기 진단만 |
| T07 Export/MCP | PLAN09/TEST-001, W23/24, MB16, HS-AC71~77/TV57~60, DOC001~007/COM-AC08/11, MCP001~015/T01~10 | exact committed revision, 별도 승인, metadata/manifest/bytes/closure, 실제 인식·활성·적용 분리; 네 문서 reopen/값/형식/권리; MCP OFF·same service/권한·취소/재생/비밀 제외 |
| T08 통합 수락 | PLAN10/TEST-001/H34 | 승인된 V1 전체 범위의 실제 제품 AC/TV·Windows/game·회귀/부정/복구·사용자 인수·배포 조건. 미지원/실패 이유와 근거 분리 |

정확 세부 AC/TV는 TEST-001 및 R2 Inventory, 해당 PLAN07~09 원문/기존 TASKS 조회. 위 행은 중복 수락 ID가 아닌 개발 인계 색인. 작업별 상태 변경은 TASKS에서 실제 근거로만 처리, V1 전체 제품 승인·출시 아님.

### 기술 및 권리 — 기존 게이트와 해제 증거

[PLAN06-09](https://app.notion.com/p/42dc68f5db4c81e4b008f6ab8e5740d7) 및 [REV01~05 고정 판정](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81ee7516e9079dc459547370201fa3b86871a6e4/docs/verification/plan-06/2026-12-06-final/results.json)에 근거. 자동화 실행 결과 자체는 이번 호출에서 조회 실패(404), 최신 별도 실행이 있었는지 확정하지 못함. 아래는 확인 가능한 고정 증거와 Notion 최신 기록의 한계; 새 통과/해제 선언 없음.

| 게이트 | 확인된 증거 범위 | 실제 해제에 필요한 기존 조건 |
| --- | --- | --- |
| A01 / WRITE·IDENTITY | DEFERRED, PR65 병합10 probe, PR66 미병합8 후보; 실제 TV-W01~16/SAFE NOT_RUN 기록 | 보호 root 완전성/신뢰, held native identity, 새 대상 생성 및 안전 mutation/ACL/reparse/hardlink/TOCTOU, OS lock/lease, journal/pointer/flush/ENOSPC/중단·재시작·readback·원본 해시. fail closed |
| A02 / RUNTIME | 제한 lifecycle23 PASS, 장기 부하 범위 미정·resource PARTIAL | Windows 실제 Qt/WebEngine 장기/CPU·RAM·VRAM·프로세스·취소/해제·예외, 정량 조건 확정 후 비교 |
| A03 / RUNTIME·RIGHTS | 12/06 정적 Atlas411/region3805 범위, PNG 후보1127 중5 크기 불일치, 실제 render NOT_RUN | Spine/Body/FX 버전·UV/mesh/실제 재생 및 시각 정확성/해제; Leper hew 본체 미확보 유지, 권리 별도 |
| A04 / LOC2 | matched sample intake BLOCKED, Hash53/영어-한국어 mapping/roundtrip 미검증; PR76 XML read-only 진단은 별개 | 동일 빌드 XML/LOC2 provenance·키/occurrence/flags/variant·compiler roundtrip 및 실제 게임 표시, 원본 불변 |
| A05 / LOADORDER·PACKAGE | 정상 package 관측만, NEITHER/A_ONLY/B_ONLY/AB/BA winner UNKNOWN, 실제 package/recognition/activation/application NOT_RUN | 5대조 실험, 정확 manifest·필수 참조 및 4단계 생성/인식/수동 활성/게임 적용, 충돌·실패·보호 검증 |
| A06 / SAVE·IDENTITY | 11+4 합성 역사, 설치본 DSON10 occurrences/9 unique 및 type shape2908 연구 관측은 활성 Save 아님 | 승인된 격리 복사·identity/hash 전후·실제 build/decode/roster/time range·게임 화면 대조, Windows 경합, 수동 RO/최소 데이터 |
| RIGHTS | OPEN, DEC-DIST-001·OSS 등록부 | 정확 버전/전이 의존성/호환·권리 및 SBOM/고지/대응 소스·원본/DLC·타인 모드 제외, 실제 배포 승인 |

7 위험 IDENTITY/WRITE/RUNTIME/SAVE/LOC2/LOADORDER/PACKAGE는 확인된 기존 기록 OPEN. A02 제한 완료≠RUNTIME 전체 해제. 라이선스/권리 및 실증 없이 런타임 도입·실제 출력 금지. OSS R01~08 연구 근거를 실제 제품 승인으로 승격하지 않는다. 독립 기술 검증/기존 자동화 일정 변경 없음.

### Beta V3 — 선행 능력·물리 계약·회귀

[B06](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/58b01c0048d75b89b7a59b1cf114651ca1c48ebd/docs/architecture/B06-V2-V3-ACTUAL-PREDECESSOR-CAPABILITY-AUDIT_v0.1.json) · [최종 통합 검수](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/58b01c0048d75b89b7a59b1cf114651ca1c48ebd/docs/architecture/V2-V3-MASTER-FINAL-INTEGRATED-REVIEW_v0.1.json) · R4 Version Plan. V2 7개 계약·V3 13영역의 실제 필요한 선행 능력별로 수락. B06의 V2 actual consumer PASS0, V3 all OPEN은 당시 정적 검수; PR76 부분 증분이 전수 소비 능력 해제를 뜻하지 않는다. FULL TASKS NO-GO, V2 16그룹 및 V3 COM01/02/04/07/12/13·NAV009/011/014는 별도 승인 후 read-only/격리 합성만.
| 기존 조건 | 기능별 종료 증거 |
| --- | --- |
| B01/B02 | 정확 leaf REQ/AC/TV/Revision·예외, 실제 Python/DTO/DI/dispatch/허용 호출·부정 fixture; 120 포트 후보≠실행 API |
| B03/B04/B05 | R3 owner별 실제 persistence/migration/Windows recovery, 제한 외부 adapter 및 broker/IPC/OS 격리·권한, trusted result·진단/로그; 합성 18/31/94 등 역사 증거 별도 |
| B06 | 필요한 V1/V2 실제 predecessor 및 대상 기능 소비 검증, exact scope 및 회귀 |
| B07 | P09 130방향 중25 dynamic/unresolved·8 held, 실제 route/Back/dirty/context, Favorite/Pin/설정 이관·Qt 접근성, UX10 |
| B08 | 위 A01~06/7 risks/RIGHTS의 해당 기능별 실제 실증, PH-TV15 보류 유지 |
| B09 | 실제 승인 범위 AC/TV·V1/V2 상속 및 migration/rollback·UAT·별도 출시 승인 |

V2 중간 이정표(공개 출시 미정). Beta는 V1/V2 계승 및 V3 승인 전체 범위, 265/365/141(1 보류) 원문에 따라 잔여 PH-TV15 처분을 별도로 확인; 미검증 기능을 통과로 간주하거나 요구사항을 몰래 삭제하지 않는다. V4~6은 H22~25 및 G14/D06/D18 독립 연구·Plan/Verify, Alpha/Beta 실제 의존성만 우선. H01~34 원문 유지, R5에서 owner를 변경하지 않는다.

### UAT·QA·출시·운영 인계

[UI/UX 보고서](https://app.notion.com/p/430c68f5db4c814cbd66e34f70d2ee97) R01~12 사용자 설계 검수 완료, UX10 HOLD; HTML 시각화/가상 시나리오 [UX-REFERENCE-001 v0.4](https://app.notion.com/p/42fc68f5db4c81238b3ec9848a6fbfff) A~H는 Reference/Draft/NOT_RUN, 실제 만족도 조사·실사용자 통계 아님. W17 미착수 유지. UAT 준비와 실제 사용자 인수 구별: 기존 목표 VIEW/MANAGE/CREATE/LOCALIZE를 사용하여 지원된 해당 버전 흐름을 실제 설치 후보 빌드에서 시험; 기능별 기대/실측, 오류·중단/복구, 원본 불변·접근성·다국어·지원 제약·수락/보류 이유, 정확 시험 환경과 사용자 결정 기록. Beta에는 분석/자동화, 상속/이관 회귀 추가. 구체적인 시나리오·판정은 기존 AC/TV 원문, 사용자 승인에 따름. 신규 정식 UAT ID 없음. 독립 QA는 구현자 자체 검토·CI·AI 통합 검사와 분리, 실제 독립 검수 및 완결 UAT 보고서 확인되지 않음. 
[DEC-DIST-001](https://app.notion.com/p/42ec68f5db4c81e5be4dfdae46b8289f) 12/09 승인: 전체 무료·자발적 후원·자체 실행 파일 보호·원본 게임/DLC 미포함, 기존 무료 소스/의무 대응 소스·빌드 자료 및 독립 자료 판매 조건 임의 폐기 금지. 현재 최종 라이선스/보호 기술/권리 미확정. 출시 전 package 설치/재설치/업데이트/rollback·설정/Workspace 안전 이관·원본 비포함·SBOM/고지/대응 소스·재현성·권리·제품 수락·사용자 출시 승인. W32 확인 필요 유지. W42 운영/유지보수는 설치/복구·오류 보고·지원 문서·업데이트 정책·실제 지원 책임/기간/방식의 후속 설계 입력으로만 연결(독립 운영 정책 승인 아님). 출시 날짜/정량 KPI/지원 SLA 미정.
R5 전체 부분 완료: 기능별 인계·검증 증거/위험·권리·UAT/출시 기준 1차 본문 통합. 실제 시험/권리 해제·QA/UAT·배포·운영 정책 및 개별 AC/TV 전수 판정은 남음. B07~09 관련 독립 작업은 전체 R1~6 완료를 기다리지 않음. 신규 제품 시험/CI/코드/main/Tasks/승인/ID/DB 없음.

기존 H01~34 선택 조회: [MP12 인계 원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/MP-12-OPEN-ITEM-OWNER-AND-HANDOFF-REGISTER_v0.1.json) (34행, 원래 owner/exit 그대로), H01~12 구현·추적·안전/identity, H13~21 UI·이관·버전, H22~25 후속 연구, H26~32 기술/권리, H33 연구·DSL, H34 수락/출시. R6의 범위 검수 및 잔여 판단은 상단 참조.

## 원문 및 관리 연결
- [요구사항 통합 정의서](https://app.notion.com/p/430c68f5db4c81e09590d863c53212b2) / [설계 통합 정의서](https://app.notion.com/p/430c68f5db4c8192a9b6fa280deb5948) / [Master Plan](https://app.notion.com/p/42ec68f5db4c81539054f0075a3a7709)
- [Tasks](https://app.notion.com/p/42ec68f5db4c81b39cffe0071550cd8b) / [작업 현황](https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac)
- [PLAN01 PLAN-001 총괄](https://app.notion.com/p/42bc68f5db4c812490dfef16ad798921)
- [PLAN02 원문](https://app.notion.com/p/42cc68f5db4c81a09e92e89e1ba9928e)
- [PLAN03 원문](https://app.notion.com/p/42cc68f5db4c81bbbdfec29e96f46a4f)
- [PLAN04 원문](https://app.notion.com/p/42cc68f5db4c81fab52dffba322e70a9)
- [PLAN05 원문](https://app.notion.com/p/42dc68f5db4c8132be91cec79caa1b5c)
- [PLAN06 원문](https://app.notion.com/p/42dc68f5db4c8130ac1ce37734e80dc6)
- [PLAN07 원문](https://app.notion.com/p/42ec68f5db4c8182b30bc3cbf1b9e25d)
- [PLAN08 원문](https://app.notion.com/p/42ec68f5db4c81f194bbf180bc5ee91f)
- [PLAN09 원문](https://app.notion.com/p/42ec68f5db4c814f91d7e7786b864249)
- [PLAN10 원문](https://app.notion.com/p/42ec68f5db4c817b8452db66b5c4a160)
- [V2 상세 Plan](https://app.notion.com/p/42fc68f5db4c814aa60ad247386e85f1) / [V3 상세 Plan](https://app.notion.com/p/42ec68f5db4c815f98c8d7e0d23a7691)
- V1 decisions: [docs/architecture/PLAN-02-10-FINAL-DESIGN-DECISIONS.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/7ea5a39b345302152e3f16b26334417fc986d012/docs/architecture/PLAN-02-10-FINAL-DESIGN-DECISIONS.md) / blob 67d39685435e45bd623882b2d1af8c32e6731610
- Inventory: [docs/architecture/PLAN-01-INTEGRATED-REQUIREMENT-INVENTORY.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-INTEGRATED-REQUIREMENT-INVENTORY.md) / blob f8f3c5468b873933217b4d3962dbce31c497e809
- Trace: [docs/architecture/PLAN-01-808-AC-TV-RECONCILIATION.md](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/PLAN-01-808-AC-TV-RECONCILIATION.md) / blob 734e23cb5cc717d394b01a6d25e6bac58233a98a
- MP02: [docs/architecture/MP-02-ARCHITECTURE-RESPONSIBILITY-MAP_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/6b0c228cbe9bb8a9173f66dcd294f20974d39e93/docs/architecture/MP-02-ARCHITECTURE-RESPONSIBILITY-MAP_v0.1.json) / blob f00f113db3bedf0dfd752c028c677d8bce698ec0
- MP12: [docs/architecture/MP-12-OPEN-ITEM-OWNER-AND-HANDOFF-REGISTER_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/77cd3048e7cd77cf22e1633544d97a18d6489515/docs/architecture/MP-12-OPEN-ITEM-OWNER-AND-HANDOFF-REGISTER_v0.1.json) / blob 65d737964491395c1462714ccb8147cfd1b7f489
- [산출물 사전 조사](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/7e6d15a8122a2c15eb47c2f77eda62a89acc03bb/docs/architecture/MASTER-PLAN-ARTIFACT-OWNERSHIP-AUDIT_v0.1.json) / [출시 우선 운영](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/552b5f7f18d383fc882a11b2b0076e7093ce1d57/docs/architecture/MASTER-PLAN-RELEASE-FIRST-CONSOLIDATION_v0.1.md)

## 완료 범위와 제한

현행 종료 판단은 상단 R6 참조. R1~R5에서 확인된 원문 및 공통·버전·검증 계약의 1차 통합은 유지. 기존 545 후보 경로 전체의 본문 감사, 개별 REQ/AC/TV·Revision 의미/물리 계약, 실제 기술·권리·제품 시험, Notion DB 행 정본 매핑은 미완이며 기존 W14/W43/각 기능 owner의 잔여로 관리한다. 신규 승인 또는 전체 Master Design 완료가 아니다. 기존 원문 보존, 동일 통합본 개정 방식 유지.

## 현행 관리 구조 및 연구·UI 언어 연결 — 2026-12-09 KST

사용자 채택: 제작자는 [WORK-AREA-001 작업 영역 통합 관리표](https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac) 한 곳에서 출시 목표, 작업 상태, 결과, 제한, 승인/다음 판단을 관리한다. 기존 [Project Dashboard](https://app.notion.com/p/419c68f5db4c8162a584c90cd63ef75c)는 진입점만 유지. AI는 [요구사항 통합 정의서](https://app.notion.com/p/430c68f5db4c81e09590d863c53212b2) 및 [설계 통합 정의서](https://app.notion.com/p/430c68f5db4c8192a9b6fa280deb5948)에서 관련 절/원문/Revision만 선택 조회한다. [프로젝트 가이드](https://app.notion.com/p/419c68f5db4c811c8e72da2d4eec454d) 운영 규칙 반영. 기존 Registry/Library DB 항목은 속성/이력 보존을 위해 물리 이동/복제하지 않고 직접 참조한다. 새 페이지/DB/세부 작업 ID 없음.

| 설계 영역 | 직접 조회 위치 및 주요 근거 |
| --- | --- |
| 공통 시스템·백엔드·데이터·서비스 | [설계 02](https://app.notion.com/p/431c68f5db4c81778404edba9c9250d3): ENV-05, Python 3.14.10/PySide6 6.11.3/pytest 9.2.0/SQLite, Windows x64 및 GitHub 설정; [GR v1.0](https://app.notion.com/p/42fc68f5db4c81ec9a5fc73288685fb1), [생성 규격 v0.3](https://app.notion.com/p/430c68f5db4c814daceec23df4348b12), [공식 문헌](https://app.notion.com/p/430c68f5db4c81c39322ea88209e460a), [OSS 권리](https://app.notion.com/p/431c68f5db4c81b98211cf8ddc44907f). 실제 엔진·권리·지원 형식 검증 별도. |
| 프론트엔드·UI/UX·Route | [설계 03](https://app.notion.com/p/431c68f5db4c8157b5aaee0a1f52b5fd): UI/UX 통합 설계, 제작자 보고서, P09, [Settings 언어 기준본](https://app.notion.com/p/42dc68f5db4c81fcb477fa95c7da9738), [언어 인계 고정본](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/9dd596795d403e9b7a391510f439e83645cdac40/docs/architecture/ui-terminology/UI-LANGUAGE-BASELINE-HANDOFF_v1.0.md). 기본 13+ko2 1개, 1,189키/파일, 정적 기준본 완료; 실제 UI 연계·글꼴·폴백·게임 LOC2/UAT 잔여. UX10 HOLD. |
| Version Plan·기능별 상세 설계 | [설계 04](https://app.notion.com/p/431c68f5db4c810b85a1c172cafa5ac0): [BM 표본](https://app.notion.com/p/42ec68f5db4c818a8a6fc1bd58ad316c), [THM R002](https://app.notion.com/p/42ec68f5db4c819c86cdd03a9328f04c); 기존 메뉴/도구 소분류에 연구 근거 연결. V2 제작자 가이드 및 Scene Composer, V3 MTL 모딩 기법 도감/구현 방식 분석은 모드 생성 내부, MA 구성·변경점 분석은 모드 관리 내부 진입(정확 leaf 검토), 자원 관리자 번역/폰트, 일괄 조정 및 분석·연구에 검증된 근거만 사용. V4 테마 창작은 기존 기능 확장, Route 미확정. |
| 검증·위험·호환·개발 인계 | [설계 05](https://app.notion.com/p/431c68f5db4c815fb97fe20b57f0793b): A01~06 계획/고정 증거, GR/생성 규격 실제 게임 시험, OSS/배포 권리, Tasks/CI/제품 UAT 경계. 최신 시험 원문 별도 조회. |

W35~40은 부분 완료(언어 제작·정적 기준판 및 원문 연결 확인, 실제 제품 검증 잔여). W19/W26/W28~30은 검증/Tasks 근거 연결 보완, 실제 상태 유지. W15 사용자 UI/UX 보고서와 AI 상세 설계 분리. W33 단일 관리 구조. 기존 승인 ID·V1 Tasks·기술 게이트·코드/main·제품 시험 변경 없음. 이 개정은 문서 관리와 연구 참조 연결이며 개별 REQ/AC/TV 전수 통합, 실제 서비스 binding, 완결 QA/UAT 보고서 작성 완료가 아니다.


## Historical exact Notion hub snapshots before AI optimization — 2026-12-10

### 요구사항 통합 정의서 — AI 관리 허브 v0.2

~~~~text
Here is the result of "fetch" for the Page with URL https://app.notion.com/p/430c68f5db4c81e09590d863c53212b2 as of 2026-12-09T10:25:03.975Z:
<page url="https://app.notion.com/p/430c68f5db4c81e09590d863c53212b2">
<ancestor-path>
<parent-data-source url="collection://419c68f5-db4c-806b-94fa-000b1e526cd7" name="문서 관리 데이터베이스 (Document Registry),b"/>
<ancestor-2-database url="https://app.notion.com/p/419c68f5db4c80f889d1f3fc2d6c639d" title=""/>
<ancestor-3-page url="https://app.notion.com/p/418c68f5db4c80329383d48c465b51e1" title="Darkest Dungeon Mod Tool — Project Home"/>
<ancestor-4-page url="https://app.notion.com/p/418c68f5db4c8013ac81c32ea0174a41" title="‣ "/>
<ancestor-5-page url="https://app.notion.com/p/40fc68f5db4c809d97a9efd3c3a6b20a" title="프로그램 제작 라운지"/>
<ancestor-6-page url="https://app.notion.com/p/40fc68f5db4c80eba211d06c558e51c3" title="‣ "/>
<ancestor-7-page url="https://app.notion.com/p/3d9c68f5db4c807dacdcfec42cefcfba" title="D"/>
<ancestor-8-page url="https://app.notion.com/p/3d9c68f5db4c8072a804f2983506dd4b" title="
‣  "/>
<ancestor-9-page url="https://app.notion.com/p/3b3c68f5db4c8081ba28f33572521830" title="일기"/>
<ancestor-10-page url="https://app.notion.com/p/3b3c68f5db4c806f86b9c1e0c0f4b834" title="‣ "/>
<ancestor-11-page url="https://app.notion.com/p/2aec68f5db4c8079bf18f8789055349a" title="직장"/>
</ancestor-path>
<properties>
{"url":"https://app.notion.com/p/430c68f5db4c81e09590d863c53212b2","검증 상태":"부분 검증","목차":"00 프로젝트 운영","문서 ID":"REPORT-REQ-001","문서 상태":"Draft","문서 유형":"Requirement","버전":"v0.2","범주":"00.1 프로젝트 기준","설명":"AI 탐색 및 통합 관리 허브; 하위 페이지·접기·기존 연결 DB 뷰. 기존 승인 원문 보존, 정본 통합 R1\\~R6 미완.","이름":"요구사항 통합 정의서 — AI 관리 허브 v0.2","최종 수정":"2026-12-09T10:23:59.312Z"}
</properties>
<iconMetadata>null</iconMetadata>
<content>
## 최종 관리 구조 — AI 요구사항 진입점

[현행 GitHub SDD 통합본](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/0bea99917376a5e64aac5ac9b8bed4886331f6c2/docs/architecture/SDD-MASTER-REQUIREMENTS-AND-DESIGN-CONSOLIDATED.md) — R6 1차 통합 정합성 검수 및 종료 기록. commit 0bea99917376a5e64aac5ac9b8bed4886331f6c2 / blob 84cc10274353bc388a76737f4d4167cb86168ec3, 저장 후 원문 재조회 일치.

기존 승인 요구사항/AC/TV·Revision과 예외 보존. R2/R6 구조 및 선정 원문 확인, 전체 개별 의미 추적 PARTIAL. <mention url="https://app.notion.com/p/430c68f5db4c8192a9b6fa280deb5948">설계 통합 정의서 — AI 관리 허브 v0.2</mention>와 <mention url="https://app.notion.com/p/431c68f5db4c818c8129e40ad5d21528">03. Master Inventory·수락 및 추적</mention>에서 필요한 절만 조회. 제품 수락 및 신규 승인 아님.

기존 REQ/AC/TV·Revision 및 예외는 변경하지 않음. 실제 제품 수락·검증 근거의 인계는 <mention url="https://app.notion.com/p/431c68f5db4c815fb97fe20b57f0793b">05. 검증·위험·호환·개발 인계</mention> 참조. R2 구조 대조는 제품 PASS 아님.

버전별 설계 적용·변경 책임은 <mention url="https://app.notion.com/p/431c68f5db4c810b85a1c172cafa5ac0">04. Version Plan·기능별 상세 설계</mention> 참조. 기존 요구사항/AC/TV/Revision 및 변경 승인 권위 유지. R4 분류는 신규 요구사항 등록이나 승인 변경 아님.

R3 공통 설계의 조회 위치는 <mention url="https://app.notion.com/p/430c68f5db4c8192a9b6fa280deb5948">설계 통합 정의서 — AI 관리 허브 v0.2</mention>. R2 기존 요구사항/AC/TV·원문 및 예외 이력 유지. 설계 후보를 요구사항으로 추가하거나 승인 상태 변경하지 않음.

사용자 채택 — <date start="2026-12-09" />: 제작자와 AI의 관리 진입점 분리. 제작자는 <mention url="https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac">작업 영역 통합 관리표 — 제작자용</mention>에서 출시 목표·작업 영역 상태·결과 보고·잔여 조건·승인/다음 판단을 확인한다. AI는 <mention url="https://app.notion.com/p/430c68f5db4c81e09590d863c53212b2">요구사항 통합 정의서 — AI 관리 허브 v0.2</mention>와 <mention url="https://app.notion.com/p/430c68f5db4c8192a9b6fa280deb5948">설계 통합 정의서 — AI 관리 허브 v0.2</mention>를 먼저 조회한 후 필요한 하위 문서/원문/Revision만 선택적으로 확인한다. 상태 중복 관리, 새 세부 작업 ID/문서 남발 금지. 원문은 기존 Registry/Library/버전별 기준선·고정 GitHub 증거에 보존한다. 문서의 논리 연결과 실제 제품 검증을 구분. 기존 V1 동결·Tasks와 기술 검증 병행, V2/V3 전체 Tasks NO-GO 및 별도 제한 승인 유지.

기능 요구사항, 적용 버전, 변경 이력, Master Inventory·수락 기준은 본 정의서에서 조회. UI 언어 정책/실제 기준 파일·기술 스택·GR/BM 연구는 <mention url="https://app.notion.com/p/431c68f5db4c8157b5aaee0a1f52b5fd">03. 프론트엔드·UI/UX·Route</mention> 및 <mention url="https://app.notion.com/p/431c68f5db4c81778404edba9c9250d3">02. 공통 시스템·백엔드·데이터·서비스</mention> 참조. V4 THM 변경은 <mention url="https://app.notion.com/p/42ec68f5db4c819c86cdd03a9328f04c">CR-V4-THM-001 — 대형 오버홀·콘텐츠 확장 요구사항 변경 — v1.0</mention>와 해당 승인 기준선이 권위; 자료 분석만으로 신규 정식 요구사항/승인 생성 금지. 제작자용 현황은 WORK-AREA-001에 단일 관리.

## AI 관리 진입점 — 요구사항 통합 정의서 v0.2

역사 기록: 최초 Alpha 통합 v0.1 (4deb960) 당시 상태. 현행 판정 및 전체 고정본은 상단 R6 참조. 기존 승인 원문과 ID/AC/TV는 그대로 보존.

<toggle heading="h2">
현행 요구사항 — Alpha V1 승인 범위

기준: <mention url="https://app.notion.com/p/42bc68f5db4c81f6a45ce87311708a68">SDD-BASELINE-001 — SDD v1 요구사항 기준선 및 개발 인계 — v1.0</mention>, <mention url="https://app.notion.com/p/42ec68f5db4c8182b30bc3cbf1b9e25d">PLAN-07 — 영웅 상세 설계 작업 계획</mention>, <mention url="https://app.notion.com/p/42ec68f5db4c81f194bbf180bc5ee91f">PLAN-08 — 도구 상세 설계 작업 계획</mention>. 범위/정책 승인과 실제 기능 검증 별개.

| 기능 영역 | 적용 내용 |
| --- | --- |
| 공통 안전 | Base Game·Local Mods·Steam Workshop·User Custom Mods 및 Save 원본 읽기 전용. Workspace Copy 편집, 별도 승인 Export |
| 프레임·UI·설정 | T-01\~11/S-01\~12/H-01\~09/B-01\~09, CFG-01\~09; 메뉴·검색·언어·설정·종료·복귀. UI 언어와 게임 언어 독립 |
| 데이터 소스 | P-01\~32/SRC-001\~004 자동 탐색, 중복·위험 경로 차단, 출처 독립 오류·동일 ID 복수 출처 유지 |
| 검색·즐겨찾기 | Q-01\~52 검색·강조·정확 RecordRef 이동, 등록/해제, 전체·메뉴·데이터 탭 및 Pin 독립 |
| 영웅 | 목록/뷰어/구성/도감/스킨/설정 6개. 가상값과 실제 편집 분리, 스킬 launch/target 1\~4·조건·근거, 실제 계산/Spine 검증 전 확정 결과 표시 금지 |
| 번역 | LOC-001\~027 중 LOC014 제외. 조회·생성·수정·검증·저장 P0, 기존 고급 우선순위, 내부 AI API 제외 |
| 모드 관리 | MODMETA/MOD/ADV 목록·태그·Diff·충돌 후보·순서 계획, 실제 적용 분리. ADV004 제외 |
| 모드 생성 | MB-01\~20, 명시 commit 등록, 병합·분리 별도 Workspace, 의존·검증·Export |
| Workspace | W-01\~26/IMP-001\~007, 새 보관본과 편집 복사본 분리, 충돌 Skip 및 명시 승인, 복구 초안과 정상 저장 분리 |
| 내보내기 | PPTX/XLSX/DOCX/TXT와 Custom Mod 출력 분리, 범위·템플릿·검증·실패 표시. PDF/MD 제외 |
| MCP | MCP-001\~015/C01\~12/T01\~10, 기본 OFF, 외부 AI 동일 서비스·권한·명시 승인, 자체 채팅 제외 |

V1 대분류 도감 및 몬스터/골동품/던전/마을 전문 상세는 제외(필수 참조와 메뉴 유지), 영웅 도감은 포함. 영웅 세부 원문 6개와 도구의 정확 ID/AC/TV는 고정본 및 기존 하위 페이지에서 확인. HD-U01은 제작사 배포 공식 만화 및 해당 영웅 모드 내 포함 만화만, 일반 사용자 창작 및 별도 만화 모드 제외. X01 승인: 게임 데이터 선택 언어→참조 언어→영어→data\_id; UI 선택→영어→내부 키. LOC002의 JSON UTF-8 Languages/ 계약이 과거 .txt보다 우선.
</toggle>

<toggle heading="h2">
버전별 승인 범위와 변경만 관리

| 버전 | 현행 적용·변경 |
| --- | --- |
| V1 Alpha | 기존 승인·FIX15/29 동결, 위 범위 유지 |
| V2 중간 | MEDIA R002/RES R005/NAV A\~D/ERR, 전체 콘텐츠·도구·자원·Report/Save·매니저 조건부. 93 등록 부분집합, 상세 추적 잔여 |
| V3 Beta | FIX30+승인 overlay+EXT R002+NAV A\~D+ERR; 265 REQ/365 AC/141 TV, 이전 259/359/136은 역사. PH-TV15 보류 |
| V4 | THM/CM R002 및 AIC 오류 검증, 기존 96/96/40 스냅샷; 추가 요구사항 작업 진행 |
| V5 | 기존 35/35/17, G14 OPEN, 실제 엔진 지원/실행 별도 |
| V6 | 기존 24/24/14, D06/D18 OPEN, 외부 연동/전송/실행/비용 별도 |

미착수 V2\~6 승인 개정 가능, 착수 범위 동결. 공통 계약에 영향이 있는 변경만 설계 통합 정의서에 연결. V4\~6은 알파/베타 직접 의존성 외 독립 관리. 정확한 메뉴·Route 미확정.
</toggle>

<toggle heading="h2">
추적·수락 및 잔여 조건

Master Inventory 기존 MP12 고정본 사용: V1 등록724/V2 등록93, 별도 V1 trace808 후보(805 활성/2 제외/1 번호 공백), 69 overlay. 역사503/Viewer33, E04 50 제한/4 유지, BL-R04/05·역사 82/16 및 FAV004/WORKS UNKNOWN 보존. 동일 ID와 후보·검증을 임의 병합하지 않는다. 기존 Inventory 원문과 추적표를 재생성하지 않으며 전체 ID 의미·AC/TV 수락 검증은 잔여. 사용 시 해당 ID 원문과 Revision, 실제 시험을 대조.

<mention url="https://app.notion.com/p/431c68f5db4c818c8129e40ad5d21528">03. Master Inventory·수락 및 추적</mention> · <mention url="https://app.notion.com/p/430c68f5db4c8192a9b6fa280deb5948">설계 통합 정의서 — AI 관리 허브 v0.2</mention>. 기존 보고서 본문과 하위 페이지는 상세 탐색 및 근거로 유지. 위 내용은 새 승인 원문이 아닌 현행 승인 범위의 통합 조회본.
</toggle>

<toggle heading="h2">
목차 및 직접 탐색

- <mention url="https://app.notion.com/p/431c68f5db4c812b82cfdc849f4c2ad9">01. 공통·기능별 요구사항</mention> — SDD 원문 DB 연결 뷰, 기능/영역/버전/우선순위 필터.
- <mention url="https://app.notion.com/p/431c68f5db4c81d6a3e6ef826f630943">02. 버전별 기준선·추가 및 변경</mention> — V1\~6 적용 범위 및 개정.
- <mention url="https://app.notion.com/p/431c68f5db4c818c8129e40ad5d21528">03. Master Inventory·수락 및 추적</mention> — 기존 통합 인벤토리, AC/TV, GAP, 검토·검증 잔여 DB 뷰.
- <mention url="https://app.notion.com/p/431c68f5db4c8101a572cec9e1571aac">04. 사용자 시나리오·Clarify·검증 경계</mention> — 목표·흐름, 사용자 결정, 비기능·기술 검증 연결.
</toggle>

<toggle heading="h2">
AI 작업 규칙 — 필요한 부분만 읽기

1. 요청의 대상 버전·REQ ID·기능·작업 단계 확인.
2. 이 허브의 하위 페이지 또는 연결 DB 뷰에서 필요한 원문만 찾고, 적용 Revision/승인 및 대체 관계를 확인한다.
3. 정확한 원문·Master 공통 계약·버전별 변경과 검증 근거를 대조한다. 미확인·충돌은 OPEN으로 기록하고 임의 확정 금지.
4. 변경은 대상 버전 원문과 영향받는 공통 계약에만 반영한다. 기존 ID·승인 스냅샷·GitHub pin·시험 증거 보존. 문서 상태와 제품 실행 상태 구분.
5. 작업 종료 시 현행 정본 색인, 관련 Revision, 근거, 잔여 조건 및 <mention url="https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac">작업 영역 통합 관리표 — 제작자용</mention> 갱신. 전체 과거 대화나 전체 자료를 매 작업마다 재조회하지 않는다.
</toggle>

<toggle heading="h2">
연결 DB 및 연관 문서

<mention url="https://app.notion.com/p/41cc68f5db4c81b1aef2ec7cd7ba6808" type="database">SDD 요구사항 정의서 — Darkest Dungeon Mod Tool</mention> — 등록된 행만 표시. V1\~6 전수 원문 또는 실제 적용 버전이 완전히 정리되었다는 의미 아님. 기존 '버전'은 텍스트 속성이므로 문서 Revision과 제품 적용 버전을 동일시하지 않는다.

<mention url="https://app.notion.com/p/419c68f5db4c80f889d1f3fc2d6c639d" type="database">문서 관리 데이터베이스 (Document Registry)</mention> · <mention url="https://app.notion.com/p/430c68f5db4c8192a9b6fa280deb5948">설계 통합 정의서 — AI 관리 허브 v0.2</mention> · <mention url="https://app.notion.com/p/418c68f5db4c810dbca5c3b173f626c7">PROJ-001 — 프로젝트 기획 및 통합 로드맵 — v1.1</mention>

기존 보고서 본문은 아래 보존. 현행 기준은 해당 버전 승인 원문과 확정된 개정이며 본 허브는 탐색 및 향후 정본 통합의 진입점이다.
</toggle>

## 하위 관리 페이지

<page url="https://app.notion.com/p/431c68f5db4c812b82cfdc849f4c2ad9">
01. 공통·기능별 요구사항
</page>

<page url="https://app.notion.com/p/431c68f5db4c81d6a3e6ef826f630943">
02. 버전별 기준선·추가 및 변경
</page>

<page url="https://app.notion.com/p/431c68f5db4c818c8129e40ad5d21528">
03. Master Inventory·수락 및 추적
</page>

<page url="https://app.notion.com/p/431c68f5db4c8101a572cec9e1571aac">
04. 사용자 시나리오·Clarify·검증 경계
</page>

## 01. 문서 개요

2026-12-09 KST 조회 기준. 사용자용 결과 보고서이며 공식 승인·개발 계약을 대체하지 않는다. <mention url="https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac">작업 영역 통합 관리표 — 제작자용</mention>에서 접근한다. 최신화는 사용자 요청 시 원문 대조 후 수행한다.

## 02. 전체 현황 및 버전별 범위

| 버전 | 상태 | 주요 결과 | 원문 |
| --- | --- | --- | --- |
| V1 | 완료 | 공통 UI·데이터·검색·즐겨찾기·설정·MCP·영웅·도구; 영웅 도감 포함 | <mention url="https://app.notion.com/p/42bc68f5db4c81f6a45ce87311708a68">SDD-BASELINE-001 — SDD v1 요구사항 기준선 및 개발 인계 — v1.0</mention> |
| V2 | 완료 | 승인 기준선 및 MEDIA R002·RES R005·NAV19·ERR8 개정; 93 등록행은 전체 분모 아님 | <mention url="https://app.notion.com/p/42dc68f5db4c81b7b706c6093105d2db">SDD-V2-BASELINE-001 — V2 요구사항 통합 기준선 — v1.5</mention> |
| V3 | 완료 | 분석·전투 시뮬레이션·오류 해결 및 NAV/EXT 개정; 265 REQ/365 AC/141 TV | <mention url="https://app.notion.com/p/42ec68f5db4c81608d32f62b200981b0">SDD-V3-BASELINE-001 — V3 요구사항 통합 기준선 — v1.0</mention> |
| V4 | 진행 중 | 승인 기준선 96/96/40; 대형 콘텐츠 확장·시네마틱·AI 오류 검증; 8 REQ/AC R002 | <mention url="https://app.notion.com/p/42ec68f5db4c8130a0ead38b5901524c">SDD-V4-BASELINE-001 — V4 최종 요구사항 기준선 — v1.0</mention> |
| V5 | 진행 중 | 연구·지원 분류 35/35/17, 6개 결정 승인 | <mention url="https://app.notion.com/p/42ec68f5db4c810987cee2117dcdb27b">SDD-V5-BASELINE-001 — V5 최종 요구사항 기준선 — v1.0</mention> |
| V6 | 진행 중 | 외부 I/O 연구·지원 분류 24/24/14, 7개 결정 승인 | <mention url="https://app.notion.com/p/42ec68f5db4c818f8b91c0aefd37b154">SDD-V6-BASELINE-001 — V6 최종 요구사항 기준선 — v1.0</mention> |

## 07. 주요 결정 사항

원본 4개 출처와 Save 읽기 전용, Workspace 단일 편집, 별도 승인 Export. V1 및 구현 착수 범위 동결 유지. 미착수 V2\~V6는 승인 개정 가능, ID·이력·GitHub 동기화 유지. V4\~6 진행 중은 추가 작업 상태이며 기존 승인 기준선 철회가 아니다.

## 08. 제한 사항 및 사용자 확인

V1 대분류 도감 및 몬스터·골동품·던전·마을 전문 상세 제외. V5/V6 실제 엔진·외부 실행·비용·전송·배포 승인 아님. V4\~6 추가 작업 범위와 신규 개정은 별도 승인.

## 10. 개발 시 적용할 문서

해당 버전 기준선 및 승인 CR/Revision, <mention url="https://app.notion.com/p/42ec68f5db4c81539054f0075a3a7709">MASTER-PLAN-001 — V1~V6 통합 Audit 및 Master Plan — v0.1</mention>, 해당 상세 Plan. 보고서 요약을 개별 요구사항 대신 사용하지 않는다.

## 11. 검증 기록과 잔여 조건

V1 전체 원문 감사 잔여, V2 정식 추적 잔여, V3 PH-TV15 보류, V4 기술·권리, V5 G14, V6 D06/D18 OPEN. 제품 시험은 요구사항 승인과 별도.

## 12. 상세 자료 및 버전 관리

<mention url="https://app.notion.com/p/42bc68f5db4c81f6a45ce87311708a68">SDD-BASELINE-001 — SDD v1 요구사항 기준선 및 개발 인계 — v1.0</mention> · <mention url="https://app.notion.com/p/42dc68f5db4c81b7b706c6093105d2db">SDD-V2-BASELINE-001 — V2 요구사항 통합 기준선 — v1.5</mention> · <mention url="https://app.notion.com/p/42ec68f5db4c81608d32f62b200981b0">SDD-V3-BASELINE-001 — V3 요구사항 통합 기준선 — v1.0</mention> · <mention url="https://app.notion.com/p/42ec68f5db4c8130a0ead38b5901524c">SDD-V4-BASELINE-001 — V4 최종 요구사항 기준선 — v1.0</mention> · <mention url="https://app.notion.com/p/42ec68f5db4c810987cee2117dcdb27b">SDD-V5-BASELINE-001 — V5 최종 요구사항 기준선 — v1.0</mention> · <mention url="https://app.notion.com/p/42ec68f5db4c818f8b91c0aefd37b154">SDD-V6-BASELINE-001 — V6 최종 요구사항 기준선 — v1.0</mention>

[동결 철회 감사 v0.2](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/c57b12e3f1a030ef015b7d05e2efd9509e2db8e5/docs/architecture/MP-CR-03-FREEZE-WITHDRAWAL-INTEGRATED-AUDIT_v0.2.md). [GitHub 프로젝트](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer). 보고서 v0.1 최초 등록; 원문 버전과 독립.
</content>
</page>

<parent-data-source-schema url="collection://419c68f5-db4c-806b-94fa-000b1e526cd7">
The SQLite table definition for this page's parent data source. Use these column names and option values to set this page's properties, create sibling pages, or query the data source.
Rows mode can also query it: it takes structured filters and sorts, returns up to 100 rows, and keeps mentions, links, and formatting in property values.
These columns are read-only, so don't set them: "최종 수정".
<sqlite-table>
CREATE TABLE IF NOT EXISTS "collection://419c68f5-db4c-806b-94fa-000b1e526cd7" (
	url TEXT UNIQUE,
	createdTime TEXT, -- ISO-8601 datetime string, automatically set. This is the canonical time for when the page was created.
	"설명" TEXT,
	"버전" TEXT,
	"범주" TEXT, -- one of ["00.1 프로젝트 기준", "00.2 결정·변경", "10.1 공통 기능", "10.2 콘텐츠 Viewer", "10.3 제작·관리 도구", "20.1 데이터 모델", "20.2 관계·게임 규칙", "20.3 다국어 데이터", "30.1 공통 UI", "30.2 Hero UI", "30.3 기타 UI·시각", "40.1 시스템·데이터 처리", "40.2 서비스·렌더링", "50.1 서비스 계약", "50.2 데이터·작업 흐름", "60.1 구현 계획", "60.2 검증·이슈", "70.1 원본·이관", "70.2 AI 작업 기록"]
	"검증 상태" TEXT, -- one of ["미검증", "검증 필요", "부분 검증", "검증 완료"]
	"이전 버전" TEXT, -- JSON array of page URLs relating to collection://419c68f5-db4c-806b-94fa-000b1e526cd7 data source, you must "fetch" collection://419c68f5-db4c-806b-94fa-000b1e526cd7 to query this column
	"문서 상태" TEXT, -- one of ["Draft", "Review", "Confirmed", "Deprecated"] Default: "Draft".
	"문서 ID" TEXT,
	"문서 유형" TEXT, -- one of ["Project", "Requirement", "Data Model", "Frontend", "Backend", "Interface", "Flow", "Plan", "Test", "Issue", "Decision", "Log", "Reference"]
	"다음 버전" TEXT, -- JSON array of page URLs relating to collection://419c68f5-db4c-806b-94fa-000b1e526cd7 data source, you must "fetch" collection://419c68f5-db4c-806b-94fa-000b1e526cd7 to query this column
	"목차" TEXT, -- one of ["00 프로젝트 운영", "10 기능 요구사항", "20 데이터·게임 규칙", "30 프론트엔드·UX", "40 백엔드·아키텍처", "50 인터페이스·흐름", "60 개발·검증", "70 출처·기록"]
	"최종 수정" TEXT NOT NULL, -- ISO-8601 datetime string, automatically set. This is the canonical time for when the page was last edited.
	"이름" TEXT
)
</sqlite-table>
</parent-data-source-schema>
~~~~

### 설계 통합 정의서 — AI 관리 허브 v0.2

~~~~text
Here is the result of "fetch" for the Page with URL https://app.notion.com/p/430c68f5db4c8192a9b6fa280deb5948 as of 2026-12-09T10:25:06.247Z:
<page url="https://app.notion.com/p/430c68f5db4c8192a9b6fa280deb5948">
<ancestor-path>
<parent-data-source url="collection://419c68f5-db4c-806b-94fa-000b1e526cd7" name="문서 관리 데이터베이스 (Document Registry),b"/>
<ancestor-2-database url="https://app.notion.com/p/419c68f5db4c80f889d1f3fc2d6c639d" title=""/>
<ancestor-3-page url="https://app.notion.com/p/418c68f5db4c80329383d48c465b51e1" title="Darkest Dungeon Mod Tool — Project Home"/>
<ancestor-4-page url="https://app.notion.com/p/418c68f5db4c8013ac81c32ea0174a41" title="‣ "/>
<ancestor-5-page url="https://app.notion.com/p/40fc68f5db4c809d97a9efd3c3a6b20a" title="프로그램 제작 라운지"/>
<ancestor-6-page url="https://app.notion.com/p/40fc68f5db4c80eba211d06c558e51c3" title="‣ "/>
<ancestor-7-page url="https://app.notion.com/p/3d9c68f5db4c807dacdcfec42cefcfba" title="D"/>
<ancestor-8-page url="https://app.notion.com/p/3d9c68f5db4c8072a804f2983506dd4b" title="
‣  "/>
<ancestor-9-page url="https://app.notion.com/p/3b3c68f5db4c8081ba28f33572521830" title="일기"/>
<ancestor-10-page url="https://app.notion.com/p/3b3c68f5db4c806f86b9c1e0c0f4b834" title="‣ "/>
<ancestor-11-page url="https://app.notion.com/p/2aec68f5db4c8079bf18f8789055349a" title="직장"/>
</ancestor-path>
<properties>
{"url":"https://app.notion.com/p/430c68f5db4c8192a9b6fa280deb5948","검증 상태":"부분 검증","목차":"00 프로젝트 운영","문서 ID":"REPORT-PLAN-001","문서 상태":"Draft","문서 유형":"Plan","버전":"v0.2","범주":"00.1 프로젝트 기준","설명":"AI 탐색 및 통합 관리 허브; 하위 페이지·접기·기존 연결 DB 뷰. 기존 승인 원문 보존, 정본 통합 R1\\~R6 미완.","이름":"설계 통합 정의서 — AI 관리 허브 v0.2","최종 수정":"2026-12-09T10:23:56.176Z"}
</properties>
<iconMetadata>null</iconMetadata>
<content>
## 최종 관리 구조 — AI 설계 진입점

[현행 GitHub SDD 통합본](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/0bea99917376a5e64aac5ac9b8bed4886331f6c2/docs/architecture/SDD-MASTER-REQUIREMENTS-AND-DESIGN-CONSOLIDATED.md) — R6 1차 통합 정합성 검수 및 종료 기록. commit 0bea99917376a5e64aac5ac9b8bed4886331f6c2 / blob 84cc10274353bc388a76737f4d4167cb86168ec3, 저장 후 원문 재조회 일치.

1차 통합 본문 작성 및 범위 정합성 검수 종료. 전체 Master Design/개별 의미·물리 계약/추적은 부분 완료. R1/R2 기존 부분 완료, R3\~5 1차 본문 통합, R6 범위 검수 수행. R5 고정본의 64개 GitHub commit/path를 22개 tree에서 확인(누락0), 제작자 관리표·Master·두 통합 정의서·하위9개 총13페이지 조회 및 기존4 연결 DB 확인. 핵심 계약 수치·명칭과 버전/COM-AC 역할 일치 확인. 원문 전체/모든 Notion 링크/Registry 행 전수 의미 검수 아님. 남은 개별 계약은 기존 H01\~34/B01\~09/기능 Plan·Tasks·Verify에서 처리하고 별도 R7·세분화 관리 행을 추가하지 않는다. W14/W43 부분 완료, W33 상시. V1 동결/개발·기술 검증 병행, V2/V3 FULL TASKS NO-GO/제한 별도 승인, V4\~6 독립 Plan·연구. 실제 시험/CI/권리/QA/UAT/출시 승인 없음; R5 최신 자동화 조회 실패 및 merge checkout tree 미확인 한계 유지.

작업 시 아래 기존 하위 영역 중 필요한 것만 조회. 과거 R1\~R5 고정본은 해당 작성 시점의 근거.

작성 시점 기록 — R5 1차 검증·개발 인계 본문 통합 / 전체 부분 완료. 기존 T01\~08 기능별 AC/TV·증거·A01\~06/7위험/RIGHTS·B01\~09/H01\~34 및 Alpha/Beta 실제 수락·배포 연결. <mention url="https://app.notion.com/p/431c68f5db4c815fb97fe20b57f0793b">05. 검증·위험·호환·개발 인계</mention>에서 선택 조회. main 81e21c0 PR76 병합, PR head와 main tree 일치, CI122 실제 로그450 PASS; 별도 main push CI 0 및 merge checkout tree 미확인. PR66 Draft 미병합, CI117 416 PASS(격리 후보). 기술 자동화 최신 실행 결과 조회 실패, 기존 위험/권리 OPEN 및 PH-TV15 보류 유지. 실제 독립 QA·UAT·릴리스/운영 및 개별 전수 수락 잔여. 신규 제품 시험/CI/코드/Tasks/승인/ID/DB 없음. V1 개발/검증 계속, V2/V3 전체 Tasks NO-GO 유지.

작성 시점 기록 — R4 1차 본문 통합 완료 / 전체 부분 완료. V1 동결·Alpha 전체 승인 범위, V2 DP2-03\~09 7개 계약(93 등록 부분집합), V3 13 영역/265 REQ·365 AC·141 TV(1 보류) 및 P09 49/55 Route 증분·이관, V4\~6 승인 연구/Pre-Plan 경계를 <mention url="https://app.notion.com/p/431c68f5db4c810b85a1c172cafa5ac0">04. Version Plan·기능별 상세 설계</mention>에 반영. R3 공통 계약 재사용/확장/신규 분류, MP08/11 호환·확장 원칙, V7 이후 관리 방향 정리. 신규 DB/페이지/정식 ID/승인/Tasks/코드 없음. V4\~6 추가 요구사항 전수 대조·독립 상세 Plan, 개별 REQ/AC/TV·물리 binding·실제 선행 능력/B07\~09/기술·권리 및 당시 R5/R6 잔여(현행 결과는 상단 R6). V1 개발/기술 검증 계속, V2/V3 전체 Tasks NO-GO.

작성 시점 기록 — R3 1차 통합 완료 / 전체 부분 완료. PLAN03/04/05/06, API-COM, D01\~08 및 B02\~05/P09를 공통 상세 책임별로 통합하고 승인 V1·실제 코드·후속 물리 후보를 분리했다. 논리 DTO15, 후속 nested16 및 120 unique API 후보, I05 11테이블+4후보, I08 commit/복구, I11 CAS/외부 adapter, I12 6테이블 후보/신뢰·진단, P09 Route·UI/언어. 신규 구현/승인/정식 ID/DB/서비스/edge 없음. 실제 binding·개별 AC/TV 의미 검수·owner 승인·Windows/DB/Save/LOC2/rights 및 B07\~09, 선행 소비 잔여. V1 개발 및 기술 검증 병행, V2/V3 전체 Tasks NO-GO 유지.

공통 상세 계약 조회: <mention url="https://app.notion.com/p/431c68f5db4c81778404edba9c9250d3">02. 공통 시스템·백엔드·데이터·서비스</mention> · <mention url="https://app.notion.com/p/431c68f5db4c8157b5aaee0a1f52b5fd">03. 프론트엔드·UI/UX·Route</mention> · <mention url="https://app.notion.com/p/431c68f5db4c815fb97fe20b57f0793b">05. 검증·위험·호환·개발 인계</mention>. 기존 01은 Master Plan/계약 색인, 04는 버전별 적용·변경 범위. 새 DB 및 페이지 없음.

사용자 채택 — <date start="2026-12-09" />: 제작자와 AI의 관리 진입점 분리. 제작자는 <mention url="https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac">작업 영역 통합 관리표 — 제작자용</mention>에서 출시 목표·작업 영역 상태·결과 보고·잔여 조건·승인/다음 판단을 확인한다. AI는 <mention url="https://app.notion.com/p/430c68f5db4c81e09590d863c53212b2">요구사항 통합 정의서 — AI 관리 허브 v0.2</mention>와 <mention url="https://app.notion.com/p/430c68f5db4c8192a9b6fa280deb5948">설계 통합 정의서 — AI 관리 허브 v0.2</mention>를 먼저 조회한 후 필요한 하위 문서/원문/Revision만 선택적으로 확인한다. 상태 중복 관리, 새 세부 작업 ID/문서 남발 금지. 원문은 기존 Registry/Library/버전별 기준선·고정 GitHub 증거에 보존한다. 문서의 논리 연결과 실제 제품 검증을 구분. 기존 V1 동결·Tasks와 기술 검증 병행, V2/V3 전체 Tasks NO-GO 및 별도 제한 승인 유지.

| 상세 영역 | 현행 연결 |
| --- | --- |
| <mention url="https://app.notion.com/p/431c68f5db4c81778404edba9c9250d3">02. 공통 시스템·백엔드·데이터·서비스</mention> | ENV-05/현재 GitHub 설정, 개발 언어·기술 스택, GR 사전·생성 규격·공식 모딩·OSS 연구 원문 |
| <mention url="https://app.notion.com/p/431c68f5db4c8157b5aaee0a1f52b5fd">03. 프론트엔드·UI/UX·Route</mention> | UI/UX 통합 설계 및 제작자 보고서, Settings 언어 기준본·다국어 및 실제 UI 연계 |
| <mention url="https://app.notion.com/p/431c68f5db4c810b85a1c172cafa5ac0">04. Version Plan·기능별 상세 설계</mention> | 도구/분석·연구 소분류별 규칙/규격/오버홀 연구 연결, V4-2와 THM R002 |
| <mention url="https://app.notion.com/p/431c68f5db4c815fb97fe20b57f0793b">05. 검증·위험·호환·개발 인계</mention> | 기술·권리·배포 검증 근거, 보고서 및 실제 시험 경계 |

원본 물리 이동 없이 기존 DB 등록 및 연결 뷰 유지. 전체 REQ/AC/TV·물리 binding·제품 검증은 이전 잔여 상태 유지.

## AI 관리 진입점 — 설계 통합 정의서 v0.2

역사 기록: 최초 Alpha 통합 v0.1 (4deb960) 당시 상태. 현행 판정 및 전체 고정본은 상단 R6 참조. 기존 승인 원문과 ID/AC/TV는 그대로 보존.

<toggle heading="h2">
공통 설계 — 실제 작업에서 우선 확인할 계약

기준: <mention url="https://app.notion.com/p/42ec68f5db4c81539054f0075a3a7709">MASTER-PLAN-001 — V1~V6 통합 Audit 및 Master Plan — v0.1</mention> 및 <mention url="https://app.notion.com/p/42bc68f5db4c812490dfef16ad798921">PLAN-001 — 개발 단계 및 우선순위 — v1.1</mention>. 40개 논리 모듈/97개 최대 직접 업무 호출 allowlist, 20개 서비스 유지. 아래는 기존 D01\~08 및 후속 D08-A/B 적용 내용의 통합 요약. 고정본에 D01\~08 원문, 40개 모듈의 책임/소유권 표, 영웅·도구 추적, Export/MCP 상세 본문 포함.

| 공통 계약 | 현행 설계 및 책임 |
| --- | --- |
| D01/D04 조회·검색 | A05→A04-only; A07 조회와 편집 Protocol/권한 분리, A06·일반 I13에는 조회만. A03 parser, A04 snapshot/Index/LOC/Resource 조율. A05→A07 최대 허용표에 있어도 검색 실행 금지 |
| D02 출처 갱신 | A01 등록 성공 후 검증 SourceRef·scope·revision 반환, 호출자가 명시 RefreshSource 제출. 고정 I12 handler→A04, stale/취소 폐기, 실패 시 이전 정상본 유지. 동적 이벤트/역호출 금지 |
| D03 프로젝트 등록 | A13 명시 commit registry 권위, A16 읽기 projection; auto/recovery/staging 제외. A17 최초 Export 성공 이력과 현재 registry는 P02가 조합, 역호출 금지 |
| D05 원본·Import | 내부 RO viewer 또는 OS 폴더 reveal; 편집기 실행은 Workspace Copy만. 최초 신규 User Custom 보관본만 분리 목적지에 생성 가능, 기존 원본 덮어쓰기 금지 |
| D06 보호 | 각 owner 분리 쓰기, canonical root·identity·링크/alias·경로 교체·권한·승인 재검증. 실제 안전 입증 불가 fail closed; 원본/Workspace에 로그 출력 금지 |
| D07 저장·작업 | 단일 writer·OS lock·immutable snapshot·durable journal·revision pointer·멱등 recovery. DB/파일 단일 원자 transaction 가정 금지. OK/PARTIAL/ERROR/CANCELLED와 Task 상태, 실제 commit 효과 구분 |
| D08 이관 | 기존 모듈 경계·독립 구현; 외부 코드 직접 복사/권리 미확인 사용 금지. AST/DI/dispatch 실제 검사 별도 |
| D08-A/B | A11/I11 앱 자료·내부 계획 저장과 Workspace 분리. I08 제한 serializer/이미지 변환/GIF PNG 추출, A13 승인·commit/A14 검증. 미검증 포맷·Atlas 임의 편집·원본 쓰기 금지 |

PLAN03 Source→Scanner→Parser→Normalization→Index→LOC/Relation/Resource, SourceID/DataID/RecordID·Evidence·revision·stale 유지. PLAN04 DTO/Result/Page 및 P04-I01 CLOSED, I02\~08 OPEN. PLAN06 실제 물리 저장·복구·권한 조건 별도. B02\~05 물리 후보는 승인된 적용 버전/책임/권한/기술 검증 이후만 사용하며 V1 자동 소급 금지.
</toggle>

<toggle heading="h2">
프론트엔드·기능별 상세 및 버전 Plan

공통 AppShell/Toolbar/Sidebar/Home/검색/Favorite/Pin/설정/상태/반응형 재사용. V1 9/51, V2 9/49, V3 10/55 메뉴 구조, 실제 구현률 아님. 12-07 Figma 보류 결정이 기존 필수 인계 표현보다 우선. UX10 HOLD, 실제 Qt·시각/접근성/UAT 별도.

| 설계 | 주요 범위 및 책임 |
| --- | --- |
| V1 영웅 | PLAN07 6화면, 목록·뷰어·구성·도감·스킨·설정. X01/HD-U01 최신 승인 우선; A11/I11 제한 Build/만화 등록, 실제 계산·Spine·Save 검증 별도 |
| V1 도구 | PLAN08 65 문서 ID 색인(63 적용/2 제외, LOC014/ADV004 제외). A07 번역, A15 분석, A11/I11 내부 계획, A16 제작, A13/I08 저장, A14 검증 |
| Custom Mod 출력 | PLAN09 A17→A14/I08/I09, committed revision, 필수 관계/파일·manifest 검증, 승인·staging·게시·receipt. 생성/게임 인식/활성/적용 구분 |
| 문서 출력 | A18→A06/I10, frozen DocumentDataset, PPTX/XLSX/DOCX/TXT, source/revision/language/evidence 유지, 미검증 값 구분. PPT 예시 이미 제공, 추가 제출 불필요. V2 전용 템플릿/Report 소급 금지 |
| MCP | I13 제한 allowlist, 기본 OFF, 실제 지원·권한 교집합만 노출, 원본/DB/셸 직접 접근 및 A09/A10/A11/P02 호출 금지, local approval/revision/scope 검증, 미구현 미노출 |
| V2/V3 | V2 논리10/10·V3 13/13, 실제 물리 계약·선행 능력·B07\~09 검증 잔여. 고유 UI/기능 및 적용 공통 계약 분리 |
| V4\~6 | 상위 연구/확장 경계만 유지, 상세 구현·메뉴/Route·권한 미확정. 현재 출시의 직접 의존성만 우선 |

기존 <mention url="https://app.notion.com/p/431c68f5db4c8149b60bd490f1d9c111">01. Master Plan MP01~12·현행 계약 색인</mention> 및 하위 기능/컴포넌트·API·데이터·UI/UX 문서와 연결 DB 뷰 사용. 새 페이지·세부 작업 ID 생성하지 않는다.
</toggle>

<toggle heading="h2">
검증 및 개발 인계 — 알파/베타 출시 차단 조건

PLAN01\~10 조건부 승인 10/10, MP01\~12 상위 논리 설계12/12 유지. 7 위험 IDENTITY/RUNTIME/LOC2/WRITE/PACKAGE/LOADORDER/SAVE, RIGHTS, A01\~06, P04-I02\~08 및 H01\~34 원문 유지. 이전 NOT\_RUN/CI는 기록 시점의 증거이며 현재 제품 시험을 덮어쓰지 않는다. 실제 적용 기능별 안전/권리/정확한 AC/TV/Windows·게임/UIUX·회귀·UAT·배포 기준 준수. A01 안전 미확인 쓰기 차단, 독립 조회/개발은 기존 승인 범위 내 계속.

<mention url="https://app.notion.com/p/42ec68f5db4c81b39cffe0071550cd8b">TASKS-001 — V1 구현 작업 분해 및 실행 인계 — v0.1</mention>에서 최신 실제 구현/CI/시험 확인. B06 이후 V2/V3 선행 실제 능력·binding·이관 및 B07\~09 검수 별도, 전체 Tasks NO-GO 유지. 전체 문서 정리가 출시 관련 독립 개발을 차단하지 않는다.

남은 통합은 V1 개별 ID 의미/정본 DB 행·AC/TV 전수, V2/V3 증분·물리 설계·B07\~09, 이후 V4\~6·역사 보관. 기존 두 정의서와 동일 GitHub 통합본만 개정한다.
</toggle>

<toggle heading="h2">
목차 및 직접 탐색

- <mention url="https://app.notion.com/p/431c68f5db4c8149b60bd490f1d9c111">01. Master Plan MP01~12·현행 계약 색인</mention> — MP 전체 설계 근거와 최신 변경 연결.
- <mention url="https://app.notion.com/p/431c68f5db4c81778404edba9c9250d3">02. 공통 시스템·백엔드·데이터·서비스</mention> — 아키텍처, DB, API/DTO, Workspace, 권한, B02\~05 및 설계 Registry 연결 뷰.
- <mention url="https://app.notion.com/p/431c68f5db4c8157b5aaee0a1f52b5fd">03. 프론트엔드·UI/UX·Route</mention> — 디자인 시스템, V1/V3 UI, P09 및 UI/UX 자료실 연결 뷰.
- <mention url="https://app.notion.com/p/431c68f5db4c810b85a1c172cafa5ac0">04. Version Plan·기능별 상세 설계</mention> — V1\~6 고유·증분 범위, 개별 화면/도구.
- <mention url="https://app.notion.com/p/431c68f5db4c815fb97fe20b57f0793b">05. 검증·위험·호환·개발 인계</mention> — 기술·권리·H01\~34·B06 및 Tasks.
</toggle>

<toggle heading="h2">
AI 작업 규칙 — 필요한 부분만 읽기

1. 요청의 대상 버전·REQ ID·기능·작업 단계 확인.
2. 이 허브의 하위 페이지 또는 연결 DB 뷰에서 필요한 원문만 찾고, 적용 Revision/승인 및 대체 관계를 확인한다.
3. 정확한 원문·Master 공통 계약·버전별 변경과 검증 근거를 대조한다. 미확인·충돌은 OPEN으로 기록하고 임의 확정 금지.
4. 변경은 대상 버전 원문과 영향받는 공통 계약에만 반영한다. 기존 ID·승인 스냅샷·GitHub pin·시험 증거 보존. 문서 상태와 제품 실행 상태 구분.
5. 작업 종료 시 현행 정본 색인, 관련 Revision, 근거, 잔여 조건 및 <mention url="https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac">작업 영역 통합 관리표 — 제작자용</mention> 갱신. 전체 과거 대화나 전체 자료를 매 작업마다 재조회하지 않는다.
</toggle>

<toggle heading="h2">
연결 DB 및 연관 문서

<mention url="https://app.notion.com/p/42ec68f5db4c81539054f0075a3a7709">MASTER-PLAN-001 — V1~V6 통합 Audit 및 Master Plan — v0.1</mention> — 기존 공통 설계와 후속 변경 원문. 이 허브의 MP 목차가 원문 복제 또는 승인 대체를 의미하지 않는다.

<mention url="https://app.notion.com/p/419c68f5db4c80f889d1f3fc2d6c639d" type="database">문서 관리 데이터베이스 (Document Registry)</mention> · <mention url="https://app.notion.com/p/41ac68f5db4c8123be55f7c91432f5b1" type="database">프로젝트 설계 자료실 (Design & Development Library)</mention> · <mention url="https://app.notion.com/p/430c68f5db4c81e09590d863c53212b2">요구사항 통합 정의서 — AI 관리 허브 v0.2</mention> · <mention url="https://app.notion.com/p/42ec68f5db4c81b39cffe0071550cd8b">TASKS-001 — V1 구현 작업 분해 및 실행 인계 — v0.1</mention>

AI는 문서 상태와 실제 적용 계약·제품 검증 상태를 분리해 읽는다. 기존 보고서 및 B01\~06 기록은 아래 보존. R1\~R6에서 현행 정본을 확인하고 색인을 갱신한다.
</toggle>

## 하위 관리 페이지

<page url="https://app.notion.com/p/431c68f5db4c8149b60bd490f1d9c111">
01. Master Plan MP01\~12·현행 계약 색인
</page>

<page url="https://app.notion.com/p/431c68f5db4c81778404edba9c9250d3">
02. 공통 시스템·백엔드·데이터·서비스
</page>

<page url="https://app.notion.com/p/431c68f5db4c8157b5aaee0a1f52b5fd">
03. 프론트엔드·UI/UX·Route
</page>

<page url="https://app.notion.com/p/431c68f5db4c810b85a1c172cafa5ac0">
04. Version Plan·기능별 상세 설계
</page>

<page url="https://app.notion.com/p/431c68f5db4c815fb97fe20b57f0793b">
05. 검증·위험·호환·개발 인계
</page>

## SDD 통합 구조 및 버전별 변경관리 — <date start="2026-12-09" />

사용자 채택: 기존 SDD 산출물을 먼저 통합 정리하고, 이후 신규·변경 요구는 적용 버전별로 관리한다. 공통 계약에 영향을 주는 변경만 Master Plan의 현행 정본에 반영하고 관련 버전에서 참조한다. 이미 승인된 V1 스냅샷 및 구현 착수 범위는 동결·변경 승인 원칙 유지. 기존 문서 원문, ID, Revision, 변경 이력, 검증 증거는 보존한다.

| 논리 관리 영역 | 역할 |
| --- | --- |
| 프로젝트 기획·로드맵 | Alpha V1, V2 중간, Beta V3, V4\~6 후속 |
| Requirements | 승인 원문, 버전별 신규·변경, Clarify |
| Master Inventory | 요구사항·출처·중복/누락·REQ/AC/TV 추적 |
| Master Plan | MP01\~12 공통 설계·계약·의존성 |
| Version Plan | 버전별 고유·증분 구현 범위 및 적용 계약 참조 |
| 기술 검증·품질 | 위험·기술·권리·수락·UAT 증거 |
| Tasks/Implement | 구현·PR·CI 및 실제 기능 검증 |
| 문서 관리·자료실 | 기존 Registry/Library, 정본·과거 이력·근거 |

초기 운영 계획 기록(당시 미착수): [산출물 사전 조사](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/7e6d15a8122a2c15eb47c2f77eda62a89acc03bb/docs/architecture/MASTER-PLAN-ARTIFACT-OWNERSHIP-AUDIT_v0.1.json) 완료, [출시 우선 R1\~R6 운영 계획](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/552b5f7f18d383fc882a11b2b0076e7093ce1d57/docs/architecture/MASTER-PLAN-RELEASE-FIRST-CONSOLIDATION_v0.1.md) 채택, 실제 정본 통합 R1\~R6 미착수. <mention url="https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac">작업 영역 통합 관리표 — 제작자용</mention> W14 Master Plan 부분 완료(상위 논리 설계 완료 보존), W43 Master Inventory/추적 통합 부분 완료, V1 Plan 기존 완료 유지. 기존 V1 Tasks 및 기술 검증은 병행 유지, V2/V3 전체 Tasks NO-GO 및 기능별 승인 조건 유지. 별도 공개 V2 미정. 문서 물리 이동, 원문 재작성, 신규 요구사항, 코드/main 및 Tasks 변경 없음. 현행 통합 및 종료 판단은 상단 R6 참조.

## B06 — Plan 보완 현황 — <date start="2026-12-09" />

[B06 — 실제 선행 능력 검수 등록부](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/33cdc10793d6c0e86dc44fcc45ece67078321ae1/docs/architecture/B06-V2-V3-ACTUAL-PREDECESSOR-CAPABILITY-AUDIT_v0.1.json) · commit 33cdc10793d6c0e86dc44fcc45ece67078321ae1, blob f32c2aeef05f8bcd9294a5f8b2cd26faffdc0929 재조회 일치. main e9852893a250fd8237a044a68aca328052c17550, PR65 병합(03:08:37 KST), exact CI116 head e7a071a 및 tree 18d06d06c890798b896761c655dc576ea889324c 일치; 별도 main push CI 0. [CI116](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/actions/runs/48124900871) 실제 Windows job147685176802 408 PASS 27.75초. [PR66](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/pull/66) Draft head8b315da, [CI117](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/actions/runs/48127271694) job147693573088 416 PASS 28.57초, 미병합. CI113 PR64 398 PASS 36.19초, 세 job dependency/import/compile/Qt/wheel/install 성공. PR61\~65 병합, PR66/67 및 53/54/55 Draft. PR65 독립 NTFS 10시험만 병합, PR66 기존 경로 GENERIC\_READ handle guard 8 추가 시험 성공, write\_allowed=false, bootstrap/I08 실제 쓰기 미연결. A01 DEFERRED/RISK-WRITE OPEN, TV-W01\~16/SAFE-AC 실제 NOT\_RUN. T02/T03/T04 FOUNDATION 범위, T05-05 IMPLEMENTED\_PARTIAL, T06\~08 완료 근거 미확보. V1 17개 검수 묶음: 제한 환경 구현·검증1/기반12/제품 미구현3/검증 필요1(요구사항 진행률 아님). T02 과거 실제 [heroes.zip](http://heroes.zip) 30/30 Linux 제한 parser 관측 계승, 재실행 아님. 현재 SQLite \:memory\:, Workspace MemoryTransactionStore, I11 preferences/I12 diagnostics volatile, A07 XML 조회만, A17 preview만, A18/모드 도구/MCP 실제 활성 증거 없음. V1 51 소분류 중 bootstrap ready11, 35 deferred, 5 pending; hero.settings 정확 record route 미지원, 실제 UI 수락 아님. V2 논리10/10·49화면/784셀·등록93 부분집합 유지, DP2-03\~09 7계약별 V1 재사용/차단 조건 등록, 실제 V2 소비 능력 PASS0. P06 V3 13영역/265 REQ 중복 없이 동일 연결, 모든 실제 선행 능력 OPEN, 365 AC/141 TV/433 참조 및 PH-TV15 보류 유지. 기존 V3 제한 후보 COM01/02/04/07/12/13 및 NAV009/011/014(9개), V2 16그룹 후보는 별도 승인 전 미착수; 격리/읽기 전용/합성 범위만 검토 가능, 실제 효과 없음. A02\~06/RIGHTS 현행 추가 실증은 이번 재검사하지 않음(B08); 이전 게이트/7 risks 유지. 8 설계 pin·21 코드/검증 근거 pin(정적/발췌 포함), 새 제품 테스트·CI·정식 ID·모듈·간선·Tasks0. AI 검수 분류/의존성 매핑은 관리용이며 제품 수락/독립 리뷰/승인 아님. B06 정적·CI 증거 검수 완료, 실제 선행 능력 전체 부분 완료. V2/V3 전체 Tasks NO-GO. 다음 B07 실제 Route/UI 바인딩·Back/dirty/migration 검수, B08 기술 및 권리, B09 UAT/Release.

## B05 — Plan 보완 현황 — <date start="2026-12-09" />

[B05 — I12 신뢰 전달·Add-on·진단·로그 출력 책임 계약](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/b3e42d4853e07b7be942940e524a4b65c581de16/docs/architecture/B05-V2-V3-I12-TRUST-ADDON-DIAGNOSTICS-AND-LOG-WRITER-CONTRACT_v0.1.json) · commit b3e42d4853e07b7be942940e524a4b65c581de16, blob 1b931c0959262fabad6dda417e38aed79ae1ec22 재조회 일치. P04/P05/P07/P08/B02/B03/B04/MP02 8개 pin 확인. main 87b3c575 정적 검토: Qt single-flight TaskBridge의 operation/generation/sequence 및 V1 메모리 진단 유지, TaskEvent.result\_ref는 operation UUID로 인증 참조가 아님. I12 내부 5개 논리 책임(Worker/Trusted Registry/Add-on Broker/Diagnostics/Log Writer), 신규 모듈0. P04 기존 9 producer 그룹 유지, P05 3 결과 종류 후보 별도 승인 전 unbound. 세션·정확 ref·schema·digest·scope·dependency·권한·만료 재확인, pin은 eviction만 방지, 역사 관측은 명시적 읽기 전용; raw Save/외부 설정/결과 handle·grant 외부 노출·영속 저장 금지. P07 A0\~A2 제한 조회/가상/제안, A3\~A5는 독립 UI 승인 후 기존 owner만 효과 수행, I11 등록과 I12 실행/I13 MCP 분리, 실제 broker 호출 경로 unbound 및 OS 격리/SDK/IPC/권리 OPEN. B03 6테이블 DDL 변경 없음, 이벤트 dedup/watermark·정확 재검사 CAS·동일 snapshot·ERROR와 WARNING 분리·미완전 null; 취소·로그 삭제·격리로 오류 해결 금지, owner receipt와 진단 실패 독립. LG-01\~22 및 P08 8 Home 유형·기존 trace 유지. LG16\~20 로그 TXT/CSV/JSON UTF8 수동 출력은 A19 정책/preview 및 I12 제한 writer 후보 선택, CFG-02 Export 경로의 안전한 별도 대상, redaction 기본·원문/비밀 제외·명시 승인/백업/재읽기·제3자 변경 보호. I10 문서 형식 확장이나 A19→I10 신규 간선 없음. LG14/18 회전 파일·Logs/는 SQLite 권위 DB의 제한 redacted projection 후보, 물리 회전/용량/동기화 미검증; 30일/7·30·90 및 10MB/100MB 초기 후보 유지. MP02 기존 40/97, 관련 17쌍 허용표 검수, 신규 간선0; broker 허가 의미 아님. 합성 JS predicate 94/94(8 묶음), 제품 시험/실제 Add-on 실행/로그 파일 생성 0. AI 선택: I12 제한 로그 writer 및 P05 결과 discriminator·회전 projection 후보; 상위 권한 승인/실제 binding/Windows/보안/권리 검증은 OPEN. B05 설계 검토 완료, 전체 부분 완료; B01/B02/B03/B04 잔여 유지, V2/V3 전체 Tasks NO-GO. 다음 B06 실제 V1/V2 선행 기능·CI·제품 증거 검수.

## B04 — Plan 보완 현황 — <date start="2026-12-09" />

[B04 — I11 외부 Adapter·프로필/프리셋 교환 책임 계약](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/216ead418bd0027ae20e3f28c9e100121170ac20/docs/architecture/B04-V2-V3-I11-EXTERNAL-ADAPTER-AND-EXCHANGE-OWNERSHIP-CONTRACT_v0.1.json) · commit 216ead418bd0027ae20e3f28c9e100121170ac20, blob 400e1d78cfffc497034edec0916025aa6801b403 재조회 일치. main 87b3c575 정적 확인: I11 volatile registration/preferences, A11 bounded CAS, 실제 외부 연동 미검증. P05 15 ports/7 adapter ports/24 DTO/13 states 계승; B03 기존 7 collection 유지, P04 RPT26 및 P05 프로필 교환은 I11 제한 데이터 전용 Adapter 후보로 분리. A15 분석 전용, P02 독립 A11 요청 및 I12 신뢰 전달(B05); A13/I08·A17/I09·A18/I10 기존 책임 유지. MP02 기존 40/97, 관련 9 호출쌍 허용, 신규 간선0. MINT 11 조건부 승인 범위 유지, 정식 leaf AC/TV 추가 없음. 외부 UUID/경로/제목만으로 식별 금지, 미해결 Import는 초안 유지 및 명시 선택, CAS·정확 Revision, 교환과 외부 적용 분리. 외부 변경은 검증된 대상·스키마·백업·일회 승인·잠금/재확인·재읽기, 제3자 변경 시 복구 중지, 원본/Save RO. 합성 JS gate/outcome 검사 31/31 PASS, 실제 제품·매니저 실행·외부 쓰기 0. AI 선택: 제한 I11 소유권 및 교환 envelope 후보; Master app-only 기준을 실제 변경 승인한 것이 아님. OWNER\_OVERLAY/READ/WRITE/A01/A05/IDENTITY/RIGHTS/B03/B05 및 실제 binding OPEN. B04 설계 검토 완료, 전체 부분 완료, V2/V3 전체 Tasks NO-GO. 다음 B05 I12 신뢰 전달·Add-on·진단·외부 로그 writer 책임.

## B03 — Plan 보완 현황 — <date start="2026-12-09" />

[B03 — DB·영속 저장·트랜잭션·이관 계약](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/52f64e3dd43174aa33e48d22188f513ce8fe470a/docs/architecture/B03-V2-V3-PERSISTENCE-TRANSACTION-AND-MIGRATION-CONTRACT_v0.1.json) · commit 52f64e3dd43174aa33e48d22188f513ce8fe470a, blob c37e5f5d692742e1e6be597c0f68064da4e86415 재조회 확인. main b0f35999 정적 소스 확인(실제 V1 CI 신규 실행 없음): I05 11테이블 메모리 SQLite 및 checkpoint codec v1/v2, I08 volatile transaction/HS18 내부 구성 파일, I11 volatile registration/preferences, I12 memory diagnostics, 실제 영속 adapter 미구현. I05 11+4 수정 DDL 보존, known LOC mapping VERIFIED만·미확인 raw 별도, complete-only publish 및 source\_publication/index\_meta/identity atomic, partial/stale은 기존 정상본 유지, retire/clear 시 publication 제거·identity/tombstone 보존. I08 실제 기존 JournalState 8개에 checkpoint 대응, immutable revision/manifest/current pointer/journal/receipt 및 9 저장 항목, pointer·manifest·journal 일치 후 registry, INDEX\_PENDING 저장 성공과 파생 index 실패 구분, HS18 별도 DB 금지, autosave 5분·backup10 기본 및 보호 참조 유지. I11 기존 7 collection 보존+P04/P07/MTL/AL typed 후보, 기존 codec 호환·CAS·미해결 route/Favorite/Pin 유지, 외부 파일 교환/manager B04 승인 전 unbound. I12 단일 별도 SQLite 진단 후보 6테이블(메타/episode/accepted event/log/owner receipt projection/resolution receipt), 이벤트 watermark+dedup+CAS+원자 update, 로그 삭제/retention과 미해결 분리, 미완전 aggregate null, 레거시 warning 미분류 보존. P04 Save/ToolResultRef session only, P07 live grants/session volatile. 4 owner별 copy/validate/activate/복구·ledger 계약; 분산 transaction/자동 rollback/downgrade 금지. 기존 22 families/13 V3 영역/40모듈/97간선 유지. 새로운 합성 SQLite 3.46.1 임시 파일 18/18 PASS(DDL SHA256 953861cae536753ccf3ab08bd2cb2546fb7dddbdaaa444704c543510e01c6015 정확 일치), 정상 close/reopen 및 pre-commit 주입 롤백 확인, 실제 Windows/제품 DB·power loss·권한·이관 시험 아님. 기존 P03 9개 합성 검사는 역사 근거, 이번 미재실행. AI 선택: I12 SQLite 및 신규 물리 schema/경로·migration ledger는 계약 후보, 실제 저장 경로/codec/DDL binding/Windows A01 및 제품 AC/TV 미검증, B03 설계 범위 완료·실효 검증 포함 전체 PARTIAL, P03 PARTIAL. B01/B02 잔여 및 B04/I11 외부 adapter, B05/I12 trust/broker/외부 log writer 별도. V2/V3 전체 Tasks NO-GO, 신규 정식 ID/모듈/간선/실제 제품 코드/main/기술 게이트 해제 0.

## 최종 통합 검수 결과 및 B01/B02 보완 — <date start="2026-12-09" />

[최종 통합 검수 등록부](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/7d635deaa7f7622707f0bf28f95de8ba922e0b95/docs/architecture/V2-V3-MASTER-FINAL-INTEGRATED-REVIEW_v0.1.json) · [B01 등록 개별 추적](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/048028818df79f28aa18ff707020c0a48657404b/docs/architecture/B01-V2-REGISTERED-LEAF-TRACE-AND-AC-ROLE-REVIEW_v0.1.json) · [B02 API·중첩 DTO 정합화](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/abff9d3d708924fde87b94c71c493483a7810318/docs/architecture/B02-V2-V3-PORT-AND-NESTED-DTO-CONSOLIDATION_v0.1.json) 저장 및 고정본 재조회 확인. 이전 A11→A19 검출은 P05 flows의 금지 설명을 정규식으로 추출한 오탐. 명시 pair 배열만 재검사 P03 66/P04 29/P05 17/P06 19/P07 31/P08 27/P09 32, 합집합 78/78 기존 허용 97 내, 신규 모듈/간선 0. 34 Master 인계 원문 유지, H22\~25 범위 외. 통합 검수 작업 자체 완료(제한 유지), P01\~P10 중 8 범위 완료/2 부분 완료 + 최종 감사 완료 = 9/11, 제품 진척률 아님. B01 현행 Notion 5페이지 93/93 요구 원문·수락 근거 문구 일치: 개별/inline 조건36, 그룹25, 별도 번호 AC 없는 원문 정책32. 기존 공통 AC는 참조 후보, TV는 선행 후보, 16 그룹 전수 개별 의미·E04 50 제한/역사 예외 유지, P02 PARTIAL. P04 RPT26 기존 등록 정확 일치·설계 우선 적용만. B02 기존 61 목표 계약+P04\~08 64 증분 원시 항목125/고유 후보 key120(실제 API 수 아님), 중복 이름5(A18.export\_document/preview\_report\_dataset, A19.list\_errors/record\_task/delete\_logs) 우선 적용/호환 규칙, 7 묶음 책임 정리, 중첩 DTO 후보16·순수 합성 검사24/24. 기존 V1 [SourceType.SAVE](http://SourceType.SAVE) 존재하나 일반 SourceScope/인덱스 편입 금지. A15 외부 매니저 generic 예약 held, I11 app-only 유지 및 외부 제한 adapter 별도 승인, I12 trust/broker/diagnostic 경계 분리, 로그 외부 writer 미지정. 실제 타입 구현/DI/AST/dispatch/DDL/Windows/권한/UI/선행 기능 미검증, P03 PARTIAL. B01/B02 보완 진행했으나 전체 완료 아님. B03\~05 물리 저장/owner 검토, B06\~09 구현/Route/기술·권리/UAT 별도 유지. 이전 감사 스냅샷 PR63 병합 CI112 396 PASS, PR64 당시 draft CI113 398 PASS, 본 작업에서 최신 PR 상태 재확인하지 않음. V2/V3 전체 Tasks NO-GO, 제한 후보 별도 승인. 공식 ID/제품 코드/main/실제 제품 시험/자동화 변경 없음.

## 01. 문서 개요

2026-12-09 KST 조회 기준. 사용자용 결과 보고서이며 공식 승인·개발 계약을 대체하지 않는다. <mention url="https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac">작업 영역 통합 관리표 — 제작자용</mention>에서 접근한다. 최신화는 사용자 요청 시 원문 대조 후 수행한다.

## 02. 전체 현황

| 범위 | 상태 | 결과 및 제한 |
| --- | --- | --- |
| Master Plan | 완료 | 12/12 상위 논리 설계, 34 인계 그룹; 실제 구현·검증 제외 |
| V1 | 완료 | PLAN01\~10 10/10 조건부 승인; 기능별 기술 게이트 유지 |
| V2 | 부분 완료 | 논리 10/10 종료; P03 API/DB/DI, P04 Save·Report, P05 외부 매니저 설계 후보 확보; 최종 통합 및 실제 binding 미완 |
| V3 | 부분 완료 | 논리 13/13 종료, 433 참조 처분; 물리 후보 정합화 및 선행 능력 미입증 |
| V4\~V6 | 확인 필요 | 상위 논리 범위 존재, 독립 상세 Plan 미확인 |

## 05. 주요 설계 결과

40 모듈/97 최대 허용 간선/20 서비스 유지. 원본 보호, Workspace 단일 writer, 앱 전용 데이터 분리, 명시적 Export, 신뢰된 참조·권한·revision 검증. V2 외부 매니저 Adapter는 별도 승인 전 실제 효과 비활성. V3 전투 분석은 선행 기능 및 실제 규칙 검증 필요.

## 08. 제한 사항 및 사용자 확인

V2/V3 전체 Tasks NO-GO. 제한 후보도 별도 명시 승인 필요. V2 I11/I12 책임 overlay 및 물리 통합 승인 잔여. V1 조건부 설계 승인은 제품 검수 완료가 아니다.

## 10. 개발 시 적용할 문서

<mention url="https://app.notion.com/p/42ec68f5db4c81539054f0075a3a7709">MASTER-PLAN-001 — V1~V6 통합 Audit 및 Master Plan — v0.1</mention> · <mention url="https://app.notion.com/p/42bc68f5db4c812490dfef16ad798921">PLAN-001 — 개발 단계 및 우선순위 — v1.1</mention> · <mention url="https://app.notion.com/p/42fc68f5db4c814aa60ad247386e85f1">V2-DETAIL-PLAN-001 — V2 상세 설계 작업 계획 — v0.1</mention> · <mention url="https://app.notion.com/p/42ec68f5db4c815f98c8d7e0d23a7691">SDD-V3-PLAN-001 — V1~V3 기준선 동결 및 V3 논리 PLAN — v0.1</mention>. <mention url="https://app.notion.com/p/42bc68f5db4c81f6a45ce87311708a68">SDD-BASELINE-001 — SDD v1 요구사항 기준선 및 개발 인계 — v1.0</mention> · <mention url="https://app.notion.com/p/42dc68f5db4c81b7b706c6093105d2db">SDD-V2-BASELINE-001 — V2 요구사항 통합 기준선 — v1.5</mention> · <mention url="https://app.notion.com/p/42ec68f5db4c81608d32f62b200981b0">SDD-V3-BASELINE-001 — V3 요구사항 통합 기준선 — v1.0</mention>. 승인된 개별 API/DTO 및 허용 간선 계약 우선.

## 11. 검증 기록과 잔여 조건

V2 P03 합성 SQL 9/9, P04 순수 설계 검사 31/31, P05 37/37; 제품 시험 아님. V2 정식 추적 16그룹, 실제 인터페이스/권한/통합 검토, V3 실제 선행 능력 및 물리 계약, A01\~06/권리/제품 검증 잔여.

## 12. 상세 자료 및 버전 관리

<mention url="https://app.notion.com/p/42ec68f5db4c81539054f0075a3a7709">MASTER-PLAN-001 — V1~V6 통합 Audit 및 Master Plan — v0.1</mention> · <mention url="https://app.notion.com/p/42bc68f5db4c812490dfef16ad798921">PLAN-001 — 개발 단계 및 우선순위 — v1.1</mention> · <mention url="https://app.notion.com/p/42fc68f5db4c814aa60ad247386e85f1">V2-DETAIL-PLAN-001 — V2 상세 설계 작업 계획 — v0.1</mention> · <mention url="https://app.notion.com/p/42ec68f5db4c815f98c8d7e0d23a7691">SDD-V3-PLAN-001 — V1~V3 기준선 동결 및 V3 논리 PLAN — v0.1</mention>. [V2 P05 계약](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/001ff064e9c9a68da7d75e5d5d6b2b6104f05e28/docs/architecture/P05-V2-EXTERNAL-MANAGER-ADAPTER-PHYSICAL-CONTRACT_v0.1.json) · [V3 통합 검토](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/410ee8153b05e511c153ed4f266eda35da7f1300/docs/architecture/V3-DETAIL-PHYSICAL-RECONCILIATION-AND-ENTRY-GATE_v0.1.json). 보고서 v0.1.
</content>
</page>

<parent-data-source-schema url="collection://419c68f5-db4c-806b-94fa-000b1e526cd7">
The SQLite table definition for this page's parent data source. Use these column names and option values to set this page's properties, create sibling pages, or query the data source.
Rows mode can also query it: it takes structured filters and sorts, returns up to 100 rows, and keeps mentions, links, and formatting in property values.
These columns are read-only, so don't set them: "최종 수정".
<sqlite-table>
CREATE TABLE IF NOT EXISTS "collection://419c68f5-db4c-806b-94fa-000b1e526cd7" (
	url TEXT UNIQUE,
	createdTime TEXT, -- ISO-8601 datetime string, automatically set. This is the canonical time for when the page was created.
	"설명" TEXT,
	"버전" TEXT,
	"범주" TEXT, -- one of ["00.1 프로젝트 기준", "00.2 결정·변경", "10.1 공통 기능", "10.2 콘텐츠 Viewer", "10.3 제작·관리 도구", "20.1 데이터 모델", "20.2 관계·게임 규칙", "20.3 다국어 데이터", "30.1 공통 UI", "30.2 Hero UI", "30.3 기타 UI·시각", "40.1 시스템·데이터 처리", "40.2 서비스·렌더링", "50.1 서비스 계약", "50.2 데이터·작업 흐름", "60.1 구현 계획", "60.2 검증·이슈", "70.1 원본·이관", "70.2 AI 작업 기록"]
	"검증 상태" TEXT, -- one of ["미검증", "검증 필요", "부분 검증", "검증 완료"]
	"이전 버전" TEXT, -- JSON array of page URLs relating to collection://419c68f5-db4c-806b-94fa-000b1e526cd7 data source, you must "fetch" collection://419c68f5-db4c-806b-94fa-000b1e526cd7 to query this column
	"문서 상태" TEXT, -- one of ["Draft", "Review", "Confirmed", "Deprecated"] Default: "Draft".
	"문서 ID" TEXT,
	"문서 유형" TEXT, -- one of ["Project", "Requirement", "Data Model", "Frontend", "Backend", "Interface", "Flow", "Plan", "Test", "Issue", "Decision", "Log", "Reference"]
	"다음 버전" TEXT, -- JSON array of page URLs relating to collection://419c68f5-db4c-806b-94fa-000b1e526cd7 data source, you must "fetch" collection://419c68f5-db4c-806b-94fa-000b1e526cd7 to query this column
	"목차" TEXT, -- one of ["00 프로젝트 운영", "10 기능 요구사항", "20 데이터·게임 규칙", "30 프론트엔드·UX", "40 백엔드·아키텍처", "50 인터페이스·흐름", "60 개발·검증", "70 출처·기록"]
	"최종 수정" TEXT NOT NULL, -- ISO-8601 datetime string, automatically set. This is the canonical time for when the page was last edited.
	"이름" TEXT
)
</sqlite-table>
</parent-data-source-schema>
~~~~