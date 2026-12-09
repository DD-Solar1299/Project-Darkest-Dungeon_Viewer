# SDD 요구사항·설계 통합 — 현행 작업용 v0.1
2026-12-09 KST / 1차 실내용 통합 / Alpha 우선. 기존 승인 원문과 고정 증거의 파생 조회 문서, 새 승인 기준선 또는 새 요구사항 등록부 아님. V1 승인 조항·PLAN01~10의 공통 계약과 기능 범위를 우선 통합하고 V2~6은 개정 및 적용 경계만 관리한다. 원문·ID·검증 상태·기존 Tasks 불변. 단일 활성 조회 요약 + 정확한 출처; 상세 ID 원문은 기존 Inventory/DB/문서에서 조회. 본 파일은 추가 작업 추적 단위가 아니며 이후 같은 파일을 개정한다.

## AI 운영
작업 대상 버전과 기능 → 아래 관련 절 → 필요할 때만 원문 ID/Revision/승인·AC/TV/실제 증거 확인. 충돌 시 명시 승인된 대체 조항을 우선; 불명확하면 OPEN, 임의 병합·추론 금지. 변경은 해당 버전 원문과 영향을 받는 공통 계약만 수정한 뒤 통합 조회를 갱신. 완료 선언은 문서/기술/구현/실제 수락을 구별. 작업 현황은 W14/W43 기존 범위로만 관리하고 새 세부 작업 ID·DB·페이지를 만들지 않는다.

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

## 버전별 증분 및 변경 권위
| 버전 | 적용 경계 | 원문 |
| --- | --- | --- |
| V1 Alpha | 위 승인 범위·FIX15/29; 이후 명시 승인 범위 명확화(HD-U01 등). 전체 승인 기능 수락 필요 | [V1 기준선](https://app.notion.com/p/42bc68f5db4c81f6a45ce87311708a68) |
| V2 중간 | 전체 콘텐츠·편집·자원·Report/Save·외부 매니저 조건부. MEDIA R002/RES R005/NAV A~D/ERR 및 승인 개정; 9/49, 93 등록 부분집합, 정식 추적 잔여 | [V2 기준선](https://app.notion.com/p/42dc68f5db4c81b7b706c6093105d2db) |
| V3 Beta | V1/V2 계승+분석·연구·전투 시뮬레이션·자동화·EXT. FIX30+승인 overlay+EXT R002+NAV A~D+ERR; 265/365/141, NAV22/32/15, 10/55. 259/359/136은 역사. PH-TV15 보류 | [V3 기준선](https://app.notion.com/p/42ec68f5db4c81608d32f62b200981b0) |
| V4 | 창작 8영역+NAV 지원, THM/CM R002, AIC 오류 연계, 96/96/40 기존 승인 스냅샷, 추가 작업 별도 | [V4 기준선](https://app.notion.com/p/42ec68f5db4c8130a0ead38b5901524c) |
| V5 | 엔진 연구·지원 분류 35/35/17, G14 OPEN; 실제 실행·권리 별도 | [V5 기준선](https://app.notion.com/p/42ec68f5db4c810987cee2117dcdb27b) |
| V6 | 외부 I/O 연구·지원 분류 24/24/14, D06/D18 OPEN; 실제 연동/전송/실행/비용 별도 | [V6 기준선](https://app.notion.com/p/42ec68f5db4c818f8b91c0aefd37b154) |
MP-CR-03 승인 정책: V1 및 착수 범위 동결, 미착수 버전 승인 개정 허용. V4~6 정확 메뉴/Route 미확정. 실제 V2/V3 FULL TASKS NO-GO, 제한 후보 별도 승인. 전체 승인 기능의 출시 수락과 개별 기술 게이트를 낮추지 않는다.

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

2026-12-09 KST. 기존 PLAN03/04/06 승인 및 D01~08, D08-A/B를 보호한다. 아래는 현행 공통 구현 계약과 후속 물리 후보의 구분된 통합 본문이다. B02~05/P09의 v0.1 설계 후보는 승인된 V1 실제 API/권한을 대체하지 않는다. 본문은 새 정식 ID/Revision/edge/승인 생성이 아닌 기존 계약의 선택 조회용 통합. 원문 정확한 승인·필드/DDL/시그니처가 우선. 작업 상태는 W14/W43만 관리한다.

### 적용 권위 및 데이터 처리
- V1 승인: [PLAN03](https://app.notion.com/p/42cc68f5db4c81bbbdfec29e96f46a4f), [PLAN04](https://app.notion.com/p/42cc68f5db4c81fab52dffba322e70a9), [PLAN06](https://app.notion.com/p/42dc68f5db4c8130ac1ce37734e80dc6), [API-COM-001](https://app.notion.com/p/418c68f5db4c818c96ecf0c0581f5def). 승인된 논리 책임/COM-AC01~12와 실제 Python 시그니처 구별. MP02 40/97 및 MP05 20 서비스 유지.
- SourceID 및 등록 revision(A01/I11) → A02 scan/fingerprint/manifest → A03 format parser(원문, 반복, span, 오류 보존) → A04 normalize/identity/Index publish → A05 search/A06 viewer/A07 LOC read/A08 relations. A05→A04-only, 조회/편집 DI·Protocol 격리. SourceType SAVE는 별도 읽기 전용 세션이며 일반 4종 우선순위/Index 등록에 넣지 않는다. 동일 data_id 복수 출처 유지; DataID만으로 exact RecordRef 선택 금지.
- 실제 A04 publish는 complete authorized generation만 활성화. source revision, index revision, record revision, workspace revision 및 UI generation은 대체 불가. 실패/취소/부분 관측은 이전 정상본과 stale/pending 표기, 원본 불변. A08 claim은 후보/직접 관계/추론 근거 구별. UI/게임 언어 독립, 게임 선택→참조→영어→data_id. 지원되지 않는 LOC2/실행/공식 계산은 UNKNOWN/UNSUPPORTED, 가짜 0 금지. 연구 GR/모드 생성 규격은 기존 설계 02의 근거를 참조하며 관측을 게임 규칙 승인으로 승격하지 않는다.
- main 81e21c07e6b7ed2a9e4f441281ff7e138d186443 실제 정적 소스 확인: [bootstrap.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/bootstrap.py) worker에 IndexStore()/MemoryTransactionStore()/SessionRegistrationStorage(), create_preferences SessionPreferencesStorage, create_diagnostics SessionDiagnosticStorage. 실제 제품의 디스크 영속 저장 구현으로 판정하지 않는다. [identity.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/shared/models/identity.py) SourceType.SAVE 별도 scope, exact RecordRef; [read_session.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/shared/contracts/read_session.py) LOC_FILES/LOC_DIAGNOSE 포함. PR76 병합 확인, CI122 450 PASS는 TASKS-001 기록의 PR 시험(별도 main CI 재실행 아님). 번역 진단 읽기 전용, A07.list_diagnostic_files / diagnose_indexed, exact FileRef/hash/index revision, 목록 최대500/관측 언어128, 25k entry/500 issue 진단 제한은 당시 임시 구현 조건, 실제 LOC2 변환/편집/전체 제품 수락 아님.

### 공통 DTO 및 호출 계약
[B02](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B02-V2-V3-PORT-AND-NESTED-DTO-CONSOLIDATION_v0.1.json)의 기존 논리 계약/상세 후보 15종 필드 및 불변조건을 색인한다. 실제 V1 물리형은 shared/models 및 contracts, 승인 PLAN04/API-COM을 대조하여 호환 유지한다(이 표를 현재 모든 Python 생성자 시그니처로 해석 금지).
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

V2/V3 B02 후속 후보 125 raw / 120 unique key(5 중복) 및 nested 16종. 120은 실행 API 수가 아니다. 아래 대표 25개 대상 시그니처는 B02의 설계 후보 그대로이며 V1 메서드에 자동 소급하지 않는다. 전체 포트·호출자·대상·권한·실패 필드는 고정 JSON base_operations/overlay_operations/precedence를 선택 조회한다.
| 포트 후보 | 대상 시그니처 | 권한·불변조건 |
| --- | --- | --- |
| A01.discover | discover(request: SourceDiscoveryRequest) -> Result[tuple[SourceCandidate,...]] | local user selected root, four original types; Save excluded |
| A01.register | register(candidate_token: UUID, expected_registry_revision: int, context: RequestContext) -> Result[SourceUpdate] | trusted preview and explicit confirm; CAS; return refresh intent only |
| A04.refresh | refresh(scope: SourceScope, *, expected_revision: int, generation: int, cancelled: CancelCheck) -> Result[IndexRefreshReceipt] | existing fixed P01 refresh dispatch; A13 only after committed pointer; CAS single writer |
| A04.query | query(query: Query, *, allowed_sources: tuple[UUID,...], expected_index_revision: int) -> Result[Page[RecordSnapshot]] | scope intersect, cursor binding, stable order; None vs empty |
| A05.search | search(query: Query, *, allowed_sources: tuple[UUID,...]) -> Result[Page[RecordSnapshot]] | A04-only active; IME and latest request policy P01; history independent A11 |
| A05.suggest | suggest(prefix: str, *, allowed_sources: tuple[UUID,...], source_filter: tuple[UUID,...] \| None, language: str, limit: int = 10) -> Result[tuple[SearchSuggestion,...]] | bounded search; source authorization first |
| A06.project_domain | project_domain(request: DomainProjectionRequest, context: RequestContext) -> Result[DomainProjection] | existing 49 screens and current supported fields; layout/virtual != runtime, no Save decoder or invented rule |
| A07.resolve_indexed | resolve_indexed(source_id: UUID, *, key: str, selected: str, reference: str \| None, data_id: str \| None) -> Result[LocalizedValue] | fallback language independent of actual translation, duplicate source separate |
| A07.read_format | read_format(file: FileRef, context: RequestContext) -> Result[LocalizationSnapshot] | verified format only; A04 matched corpus gate |
| A07.preview_translation | preview_translation(request: TranslationChangeRequest, context: RequestContext) -> Result[ChangePreview] | selected occurrence+fingerprint; preserve tokens and approved translations; A13 sole write |
| A07.apply_translation | apply_translation(preview_id: UUID, context: RequestContext) -> Result[WorkspaceStatus] | trusted local approval retained internally by A13; no automatic candidate apply, no own store |
| A08.get_relations | get_relations(ref: RecordRef, *, allowed_sources: tuple[UUID,...], direction: RelationDirection, expected_index_revision: int, page: PageRequest) -> Result[Page[RelatedItem]] | direct/derived/inferred/user/AI roles not conflated; reverse uses same evidence |
| A09.resolve_menu | resolve_menu(route_id: str) -> RouteResolution | registry known, unavailable remains reason; physical route names P09 |
| A09.resolve_record | resolve_record(ref: RecordRef, capability: str) -> RouteResolution | no external MCP navigation; context saved by UI; no auto-save/discard |
| A10.change_favorite_or_pin | change_favorite_or_pin(intent: FavoriteChange, expected_revision: int) -> Result[FavoriteSnapshot] | CAS, exact stable ref; no game mutation |
| A11.change_user_collection | change_user_collection(request: UserCollectionChange, context: RequestContext) -> Result[UserCollectionSnapshot] | independent glossary/TM/profile/guide references; no game package by default; A07/A15 no direct A11 |
| A13.preview_edit | preview_edit(intent: EditIntent, context: RequestContext) -> Result[ChangePreview] | supported lexical/typed fields only; unknown byte preservation; exact generation and base fingerprint |
| A13.approve | approve(preview_id: UUID, context: RequestContext) -> Result[ApprovalStatus] | local trusted user confirmation; opaque grant kept inside coordinator, no caller token issuance |
| A13.apply | apply(preview_id: UUID, context: RequestContext) -> Result[WorkspaceStatus] | same approved context; stage only; new draft generation, invalidates reports |
| A14.validate | validate(snapshot: WorkspaceSnapshot, context: ValidationContext) -> Result[ValidationReport] | exact bound revisions/ruleset/fingerprint; evidence scope, mandatory unknown blocks as policy; no approval |
| A14.recheck | recheck(ref: WorkspaceRef, context: ValidationContext) -> Result[ValidationReport] | fresh committed snapshot; no stale report reuse |
| A17.preview_export | preview_export(request: PackageRequest, context: RequestContext) -> Result[PackagePreview] | leased committed snapshot only; destination protected; final validation preview not grant |
| A17.export_package | export_package(preview_id: UUID, context: RequestContext) -> Result[ExportReceipt] | separate approval with destination+snapshot+ruleset+overwrite binding; I09 staging and readback; never install |
| A18.preview_document | preview_document(request: DocumentRequest, context: RequestContext) -> Result[DocumentPreview] | A06-derived trusted projection only; format PPTX/XLSX/DOCX/TXT; non-A06 P04 held |
| A18.export_document | export_document(preview_id: UUID, context: RequestContext) -> Result[DocumentReceipt] | recheck trusted projection, rights, protected destination, stage/reopen; no game validation bypass |

중복/우선 규칙:
- A18.preview_report_dataset, A18.export_document: P04 preview_report_dataset(DocumentRequest, InternalResolvedInputs, RequestContext) candidate supersedes P03 reserved ToolResultRef-only input for report. Existing A06 direct preview_document remains. Single A18 export_document(preview_id,context), not second writer. P04 trust and rendering gates, no activation.
- A15.external_manager_operation: Generic P03 reservation remains held; use P05 A15 compare/map/compatibility and separate A11 restricted adapter candidate; actual I11 owner approval unresolved.
- A19.list_errors, A19.record_task, A19.delete_logs, A19.snapshot: Preserve existing V1 signatures; P08 typed query, immutable snapshot/IssuePage and trusted receipt envelope are additive candidate adapter semantics. Do not overload by implicit runtime coercion. A19.record_extension_diagnostic is projection through same P01 fixed bridge, not separate arbitrary writer. Log export preview only; actual writer owner held.
- A09.resolve_record, A09.resolve_menu, A09.resolve_analysis_route, A09.resolve_issue_target: Existing menu/record functions stay compatible. P09 NavigationIntent/RouteResolution is shared target schema; analysis/issue routes are typed wrappers invoking same pure resolution policy, no separate store or authority.
- A13.preview_edit, A13.preview_batch_rule, A13.preview_resolution, A14.recheck, A14.recheck_validation: Batch/issue-specific preview are typed wrappers over A13 preview/approve/apply and existing A14 recheck contracts; no second writer, no direct A14→A19. A13/A17/P05 apply_or_export is a flow label, not a generic API.
- A11.get_challenge_preset, A11.change_challenge_preset, A11.get_mod_profile, A11.change_mod_profile, A11.list_extensions, A11.change_extension: Typed app-owned collections only, separate kind-specific revisions and validation. P04/P05 external exchange and P07 execution not inherited from A11 app ownership.
- I12 candidate.inspect_target, I12 candidate.prepare_launch, I12 candidate.start_session, I12 candidate.receive_request, I12 candidate.cancel_or_revoke, I12 candidate.collect_receipt: I12 launcher/broker candidate not assigned active graph edge; no actual enum/handler, no I13 substitute.
nested 후보 필드와 타입(필드 nullable은 원문 필드별 확인; 실제 enum/type 승인 아님):
| 후속 타입 | 필드: 타입 | 불변조건 |
| --- | --- | --- |
| ProjectionSection | key: str; records: tuple[RecordSnapshot,...]; evidence: tuple[Evidence,...]; coverage: Coverage; status: existing support/result projection | key must be registered supported domain section; empty complete vs partial distinct; evidence immutable |
| VerifiedTypedEdit | field_id: str; target: RecordRef\|FileRef; field_path: tuple[str\|int,...]; before_fingerprint: Fingerprint; value: TypedFieldValue; unit: str (nullable); schema_version: str | only owner-verified schema fields and explicit Workspace target; typed candidate, no arbitrary path or dynamic expression; TokenEdit remains existing supported variant |
| TypedFieldValue | kind: BOOL\|INT\|DECIMAL\|TEXT\|REFERENCE\|NULL; value: tagged bool\|int\|finite Decimal\|str\|RecordRef\|None | tag and value exact; bool != int; NULL only schema permits; absence not null; Decimal finite; reference exact source |
| UserCollectionChangePayload | kind: registered collection discriminator; collection_id: UUID; expected_revision: int; action: owner allowlisted operation; item: kind-specific immutable DTO | no generic dict; preserve V1 preferences schema; P04 preset, P05 internal profile, P07 registry independently typed, other kinds unsupported until exact schema approved; CAS |
| LoadConstraint | before: SourceRef; after: SourceRef; kind: DEPENDENCY\|USER_ORDER\|OBSERVED_ORDER; evidence: tuple[Evidence,...]; verification: Verification | different exact source UUID; both within scope; observed order not game precedence; unknown dependency advisory; cycle is conflict not automatic repair |
| CompositionSelection | workspace_ref: WorkspaceRef; member: RecordRef\|FileRef; action: INCLUDE\|EXCLUDE\|REPLACE; replacement: RecordRef\|FileRef (nullable) | replacement iff REPLACE; member exact committed workspace manifest; preview only, no raw arbitrary file |
| DependencyIssue | target: RecordRef\|FileRef; related: RelatedItem (nullable); error: ErrorInfo (nullable); support: SupportDecision | at least related or error; missing/ambiguous/unsupported distinct; not inferred relation |
| PackageConflict | relative_path: str; prior_fingerprint: Fingerprint (nullable); proposed_fingerprint: Fingerprint; reason: str; decision: UNDECIDED\|SKIP\|EXPLICIT_REPLACE | canonical relative only; decision not approval; exact current destination fingerprint and separate A4 grant; no overwrite protected root |
| ToolArgsEnvelope | tool_id: str; schema_version: str; payload: approved operation-specific immutable DTO | I13 OFF; no generic arbitrary JSON-to-command, local host creates RequestContext; reject unknown/extra keys; no Save/Addon/manager effects |
| DocumentRequestTarget | dataset_ref: ToolResultRef; dataset_fingerprint: Fingerprint; format: PPTX\|XLSX\|DOCX\|TXT; language: str; selected_fields: tuple[str,...]; template_id: UUID; template_revision: int; destination_ref: UUID; overwrite_scope: str (nullable) | P04 exact trusted handle+scope, required evidence cannot be suppressed; output approval separate; A18 direct viewer adapter may construct trusted input; no PDF/MD, no raw Save |
| SupportDecision | operation: str; target_ref: RecordRef\|FileRef; version: str; support_status: existing support policy; verification: Verification; reason: str (nullable); evidence: tuple[Evidence,...]; required_gate: str (nullable) | support, evidence and actual execution independent; no new official enum; unknown not supported |
| ResourceLayoutElement | element_id: str; owner: RecordRef; file: FileRef; role: verified resource role; x: finite Decimal (nullable); y: finite Decimal (nullable); width: finite Decimal (nullable); height: finite Decimal (nullable); unit: str (nullable); order: int (nullable); evidence: tuple[Evidence,...] | positions and units unknown if not observed; dimensions nonnegative; view transform separate from native coordinates; no game runtime claim |
| NavigationIntentTarget | origin_route: str; target_route: str; subview: str (nullable); target: RecordRef\|SourceRef\|FileRef (nullable); revision: RevisionContext; generation: int; action_kind: MENU\|RECORD\|HANDOFF\|BACK | exact route and required ref capability; target absent only allowed for menu or approved same context; P09 dirty guard; stale requery, no fallback data ID |
| DiagnosticQueryTarget | scope: GLOBAL\|SOURCE\|TARGET; source_ref: SourceRef (nullable); target: IssueTargetRef (nullable); snapshot_revision: int (nullable); page: PageRequest (nullable) | scope discriminator and exact target consistent; count independent of page; partial aggregate unknown; no raw paths |
| IssueRecheckReceiptTarget | issue_id: UUID; episode: int; key: IssueKey; state_revision: int; checked_revision: RevisionContext; current_revision: RevisionContext; coverage: COMPLETE\|PARTIAL\|UNKNOWN; verdict: PRESENT\|ABSENT_VERIFIED\|UNKNOWN; event_watermark: int; evidence: tuple[Evidence,...]; operation_id: UUID; effect: owner effect receipt | trusted fixed owner only, same exact predicate+scope and current revision vector, complete coverage and accepted watermark; unknown effect keeps OPEN |
| SaveReadScopeBoundary | selection_id: UUID; source_ref: SourceRef[source_type=SAVE]; root: private Path; root_identity: verified handle identity; expected_manifest: tuple[SaveFileSpec,...]; format_profile: verified decoder profile (nullable); read_budget: trusted limits | existing SourceType.SAVE exists at pinned V1 identity code, but not registered SourceScope or index precedence; source_ref session-only, manually selected; no raw external serialization; no actual decoder assumptions |
공통 가드: immutable typed DTO, arbitrary dict/명령 coercion 금지, 권한은 trusted local host에서 생성, preview≠grant≠commit. PARTIAL/ERROR/CANCELLED 및 빈 결과·unknown 구분. 실제 canonical signature/DI/dispatch/owner approval 및 per-leaf AC 의미 검수 OPEN.

### 영속 저장 책임 및 스키마
[B03](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B03-V2-V3-PERSISTENCE-TRANSACTION-AND-MIGRATION-CONTRACT_v0.1.json)의 저장 후보를 기존 owner별로 통합. I05/I08/I11/I12는 실제 현재 volatile임을 별도 표시한다. I09/I10은 별도 출력 책임; 네 owner를 단일 DB/분산 트랜잭션으로 합치지 않는다.
| Owner | 후속 설계 위치 | 권위 및 사용 경계 | 호출 경계 |
| --- | --- | --- | --- |
| I05 | app-owned index DB and independently verified backup/checkpoint | identity_map + retired_sources not disposable; derived index rebuildable | A04/I05 |
| I08 | approved Workspace root, immutable snapshots, pointer/journal | only committed user changes authoritative; draft/recovery distinct | A13/I08 |
| I11 | app-owned typed JSON envelopes / existing registration codec | registration/settings/favorites/pins and user libraries authoritative | A01/A10/A11 via existing I11 |
| I12 | app-owned separate diagnostic SQLite candidate | diagnostic episode/events/receipt projection; no actual effect authority | A19/I12 |
| I09 | separate approved game Mod output | A17 receipt and immutable package | A17/I09 |
| I10 | separate approved document output | A18 receipt and document only | A18/I10 |

I05 현재 [store.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/backend/index/store.py)의 :memory: SQLite 11테이블, B03의 의미/키 색인:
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
후속 4 후보: storage_meta, source_publication, localization_occurrence_meta, unresolved_localization_observation. B03 corrected_delta_sql 및 correction_precedence를 사용하고 기존 base_ddl/SQL 함수/제약은 원문 고정, 임의 DDL 보강 금지. P03 review corrected SQL, not earlier permissive delta. No schema version selected from document revision.
- Stage scan/parse in worker memory before SQL write. Prepare exact source revision/scope/generation marks stale/pending; last valid publication remains prior, not current. Verify exact source still registered and not retired through trusted input, no direct I05→I11 call.
- Only complete successful authorized generation may BEGIN IMMEDIATE, recheck generation/source revision/scope and current index revision under writer, publish records/files/derived indexes and identity revisions plus source_publication and index_meta in same transaction; no fabricated locator/LOC key. Failure before commit rolls back, abort exact generation. Partial/unknown observations can be diagnostics, no new authoritative source_publication or tombstones.
- Retire/reconcile only explicit trusted I11 tombstone via existing A04 flow, deletes derived records/files/publication atomically; preserves identity_map/retired_sources. clear_derived removes publication and derived, marks stale, keeps identities. Existing historical source_publication cannot be treated as current.
- Checkpoint and DB backup on verified stable writer state (no active write); exact identity key+UUID+revision+payload fingerprint+tombstone+retired IDs; compare independent trusted digest. Rebuild with original identity authority; never generate replacement UUID for historical unknown. Source revision and index revision separate, cursor invalidation only after activation. No Save entries.
내구성 후보: Candidate persistent SQLite path under approved app data, one writer, per-connection FK ON, deterministic dd_casefold/dd_hero_candidate functions before DDL, serialized schema change; explicit version registry. Journal mode selected after isolated Windows evidence (no WAL assumption). Whole DB backup with consistent checkpoint, verify old normal; no raw DB sharing or UI direct SQL.
기존 checkpoint codec v1/v2는 순수 codec이며 디스크 연결 아님. identity_map/retired_sources는 재빌드에서 보존, 독립 trusted digest 없이 새 stable ID 발급 금지. 실제 Windows journal/락/DDL 활성화/이관 미실행.

### Workspace·설정·저장/복구
승인 V1: A13/I08 단일 writer/commit, A14 exact validation, D08-A 앱 내부 자료/계획 A11/I11 분리, D08-B I08 제한 serializer/이미지 변환/GIF PNG 추출만. [transaction.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/backend/workspace/transaction.py) MemoryTransactionStore, HS18 내부 구성은 같은 Workspace 계보/파일 ID로 관리, 실제 내구 commit 아님. 아래는 B03의 미활성 물리 후보(실제 경로 확정 아님).
| 후속 파일·영역 | 형식/정보 | 권위/제약 |
| --- | --- | --- |
| current.json | schema_version:int; workspace_id:UUID; revision:int; transaction_id:UUID; manifest_sha256:str | only current authority when matching confirmed journal and manifest |
| revisions/<revision>/manifest.json | schema_version:int; workspace_id:UUID; revision:int; parent_revision:int\|null; transaction_id:UUID; files:[{file_id:UUID,path:canonical_relpath,sha256,size,origin:{SourceRef,FileRef,RecordRef\|null}\|null}]; manifest_sha256:str | immutable; digest computed excluding own digest field, canonical serialized bytes; origin raw paths internal only |
| revisions/<revision>/files/<relative_path> | exact file bytes | immutable snapshot; preserve unknown and encoding; no links/reparse |
| journal/<transaction_id>.json | schema_version:int; tx_id:UUID; operation_id:UUID; workspace_id:UUID; expected_old_pointer\|null; proposed_pointer; draft_generation:int; draft_fingerprint; validation_report_ref; ruleset_version; index_revision; state; reason; updated_at_utc | write-ahead state; verified before current pointer considered committed |
| staging/<transaction_id>/ | same manifest+files; not published | isolated temp, no registry entry |
| recovery/<recovery_id>/ | schema_version; workspace_id; base_ref\|null; base_fingerprint\|null; generation; draft manifest/files; created_at; fingerprint | not committed; never output directly |
| backups/<backup_id>.json | verified revision pointer/ref, manifest fingerprint, created_at, retention class | reference immutable historical revision; user saved backups excluded from automatic cleanup |
| validation/<report_id>.json | ValidationContext, RuleObservation list, blockers and evidence refs | only bound to exact fingerprint/index/ruleset; not approval |
| receipts/<operation_id>.json | bound request fingerprint, tx id, commit receipt state, safe error metadata | replay detection; no secret approval token persisted |
| 후속 journal 상태 | 정확한 의미 |
| --- | --- |
| PREPARING | journal with exact previous/proposed pointer, draft and operation fingerprints |
| PREPARED | staged bytes and manifest verified; bound validation and local one-use grant recheck before promotion |
| PROMOTED | immutable revision present, pointer may not yet be confirmed; this is not COMMITTED |
| COMMITTED | pointer readback, matching manifest and confirmed journal; registry may expose |
| INDEX_PENDING | commit stays saved, derived index refresh failed/pending; no rollback |
| COMPLETED | exact refresh receipt, no repeated commit |
| ABORTED | known no effect or old pointer independently verified |
| RECOVERY_REQUIRED | ambiguous pointer/effect/manifest/journal, block affected project |
| 처리 단계 | 계약 |
| --- | --- |
| PREPARING | trusted local authority, target canonicalization + expected base/generation/fingerprint, stage journal; exclusive project writer; leases protect existing revision |
| STAGED_AND_VALIDATED | copy/write temp within root, fsync file and manifest where supported, validate exact staged bytes and ruleset; unknown mandatory blocks; acquire/recheck grant before pointer switch |
| POINTER_SWITCH | same-volume atomic replace candidate, re-open and compare exact fingerprint, revalidate path handles and permission immediately before switch; no actual Windows semantics claimed |
| COMMITTED | durably confirm matching pointer+journal; only then A13 registry-visible, reset corresponding dirty generation; future edits remain dirty |
| INDEX_PENDING | invoke permitted A13→A04 refresh after commit; failed/cancelled refresh does not roll back saved snapshot; mark index stale, retry idempotently |
| COMPLETED | index revision and confirmed receipt recorded; only exact receipt returned; retention eligible after confirmed commit and leases release |
| 실패·예외 | 처분 |
| --- | --- |
| before pointer switch | ABORTED; old current pointer+bytes preserved, dirty stays; remove only known staging after recovery inspection |
| pointer switch uncertain or journal mismatch | RECOVERY_REQUIRED; no success, no auto choose; verify old/proposed manifests and explicit recovery; block affected project only |
| after confirmed pointer | INDEX_PENDING on failure; never mark save failed/rollback; retry derived refresh |
| duplicate operation_id | same bound request return existing terminal receipt; changed fingerprint/context reject conflict; session grant not replayable |
| read lease held | do not delete referenced revision; maintenance blocks until release; other project independent |
| restore | verified backup/recovery snapshot -> new draft generation; explicit commit later; no direct overwrite |
| autosave | separate recovery draft; 5min default, 1/3/5/10/15/off; keep dirty, committed unchanged |
| delete workspace | explicit scoped confirmed target, original and Export paths untouched; retain journal/evidence per approved policy, permanent delete separate |
| retention | default recent 10, options 5/10/20; exclude current, user saved, recovery required and active leases; never delete by unverified path |
HS18: Use existing typed internal configuration file and lineage, preserve exact file_id, plan_id, workspace_id, base/draft generation, schema_version, content hash; no separate config DB or copy from old observations as current. Existing volatile save is not durable commit; fresh scan, schema, native/dependency validation before restore preview. Exclude reserved internal metadata from game output according to existing HS19 policy; actual packaging proof open.
I11 현재 [preferences.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/backend/settings/preferences.py) SessionPreferencesStorage와 등록 codec. B03 기존 collection 분류(실제 디스크 구현 아님):
| Collection | 책임/제약 |
| --- | --- |
| registration | exact root_ref/source_id/type/mod_id/revision/status/internal canonical path, source identity and retired refs; A01→A11 |
| settings | typed SettingsSnapshot section patches; separate UI/game/reference/document/target language; no token secrets |
| favorites_and_pins | exact FavoriteTarget and Pin; unresolved target retained; no silently rebind by data_id |
| search_history | existing max20 and enabled; duplicate recent first; clear explicit; independent saved query conditions |
| user_libraries | existing build/comic/relation refs; translation glossaries/style/rules/TM/prompts and guide refs; typed scope, version, active pointer; no source duplication |
| mod_profile_internal | ordered exact source refs, profile revision, internal plan only, observed actual state separate; P02 invokes A11 after A15 plan |
| translation_reference_versions | immutable official corpus versions, active pointer, user data independent; update/restore validates and retains prior active on fail |
후속 collection 후보: challenge_preset — P04 RPT19–26 app-owned typed only; extension_registry — P07 four categories metadata only; links ON, other three OFF by default; modding_technique — P06 MTL app-owned typed candidate, no external exchange; localization_reference — P06 AL existing glossary/TM and existing reference version policy, not second authority. Existing registration codec canonical bytes preserved (platform/schema_version/revision/scopes/retired_source_ids); no generic wrap that breaks V1. For each other supported collection explicit codec version, UUID/revision and independent SHA-256; candidate JSON envelope from P03. Preserve old typed schema, no generic Mapping accepted for mutation. Unknown/invalid schema fails closed; never auto default to empty when previous normal unreadable.
- Read trusted current envelope and expected revision+fingerprint; verify target owner and local capability, lock per collection; reject stale/unknown type; stage sibling temp under verified app path.
- Canonical serialize and validate readback; backup previous normal with hash; exact current fingerprint recheck just before replace; atomic replace candidate and reopen verify; only then publish new revision; cancellation before switch no effect; unknown effect recovery-required.
- Do not cross-commit multiple collections as one transaction; related versions linked by explicit intent, reconcile exact owner revision, no cross-store implicit rollback. Source retirement I11 authority first then explicit A04 I05 retire/reconcile; pending stale until complete; if index fails no source registration rollback. No external files touched.
- Old Route aliases P09 migration preview; exact persisted IDs and ref context, unresolved tombstone, codex.media requires sound/video evidence/user choice; preserve record pin, favorite, sidebar pin separately. No grant persistence, no auto launch on startup; do not store raw Save/result handles.

### 호환 및 저장 이관
B03 owner별 독립 이관, 실제 NOT_RUN. 입력→검증→실패 처분:
| Owner | 기존 상태 | 변환 | 검증 | 실패 |
| --- | --- | --- | --- | --- |
| I05 | current memory index/checkpoint codec v1/v2; 11 tables | copy durable identity rows exactly; reconcile trusted registry tombstones; build fresh 11+4 tables using registered SQL functions, FK ON; rebuild derived from authorized complete read; no partial publication | exact ID/key/revision/tombstone equality, retired source union from trusted registry only, monotonic new index revision, schema singleton, integrity/FK, complete supported scope; unknown/partial remains stale | stop if missing identity authority; no regenerate stable IDs; preserve old; invalidate cursors only after confirmed activation |
| I08 | current volatile draft, transaction simulation and HS18 config | preserve file_id/origin/bytes, exact manifest & parent revision; copy immutable historical snapshots; versioned config as internal typed file, not new store; migrate draft into recovery/explicit preview, not committed | hash & typed WorkspaceSnapshot equality, pointer/journal/receipt reconciliation, fresh native validation; original hash unchanged | old normal preserved; unknown pointer/journal recovery-required; restore into new draft, no revision rollback or auto commit |
| I11 | current registration codec and session preference models | one typed collection at a time, copy/validate/CAS, preserve unresolved route and record refs; no auto grant or default fabricated evidence; add app-owned candidate collections only with versioned schemas | per-kind counts, exact IDs/refs, typed roundtrip, schema and fingerprint, source registry/tombstone consistency | failed replace old verified copy; ambiguous media route preserve unresolved; unknown format read-only/hold; no external exchange |
| I12 | current bounded session diagnostic store | candidate six-table DB; preserve legacy issue ID and source/ref, classification LEGACY_UNCLASSIFIED when warning/identity unknown; do not silently mark resolved or drop; mint new event watermark under owner | exact issue IDs/counts/episode history, log count/truncation separate, accepted-event and receipt links, integrity/FK, unresolved count unknown until classification/coverage known | keep old snapshot and degraded incomplete flag; no blind empty DB as normal; actual prior lost sessions unavailable |
공통 이관: inventory exact existing schema/version/path/identity and authority; unknown version stop and preserve; current memory != disk format → explicit scoped approval and exclusive verified migration lease; record old normal and independent backup manifest; no original game/Save access or mutation → prepare candidate copy under same owner verified root; version-specific transform only, preserve unknown fields via supported version policy or hold; no guessing unsupported data → validate counts/IDs/revisions/hashes, FK/integrity where applicable, readback, non-rebuildable authority and source isolation; show unresolved list, no silent fallback → separate owner activation via approved atomic candidate; reopen and verify exact pointer/receipt; record completion only after verified readback; partial cross-owner migration remains blocked by compatibility check; no distributed transaction claim → failure before switch keeps prior normal; uncertain switch recovery-required, inspect both old/new before approval; no blind rollback; if candidate confirmed and later derived failure, preserve saved owner and mark stale; old backup retained, no destructive downgrade. ledger는 owner namespace, 비밀/grant 영속화 금지. - I05 derived index no source write; source registration I11 authority, A04 trusted refresh or retire; index failure doesn't undo I11
- I08 committed receipt authoritative; A13→A04 derived refresh after verified commit; diagnostic projection through trusted P01→A19→I12; I12 failure not effect failure
- I09/A17 and I10/A18 separate approved output destination and receipt; no shared output DB authority, no actual installed mod
- P04 Save/report trusted result refs volatile; P07 extension metadata I11, sessions/leases/grants volatile; P05 external adapter authority unresolved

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

### I11 외부 연동 및 앱 소유권
[B04](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B04-V2-V3-I11-EXTERNAL-ADAPTER-AND-EXCHANGE-OWNERSHIP-CONTRACT_v0.1.json): MP02 I11 app-only remains binding; no game path writes. Select restricted I11 adapter and typed exchange target owner; Master explicit overlay approval and exact capabilities required before binding. No general IO. MINT-001~011 조건부 scope 승인과 실제 외부 설정 쓰기 권한 구분.
| 책임 | 기능 | 적용 상태 |
| --- | --- | --- |
| I11 core | B03 7 collections unchanged; app CAS | no external effect |
| I11 manager adapter | P05 private probe/read/preview/backup/apply/readback/restore | UNBOUND |
| I11 exchange adapter | P04 challenge preset and P05 mod profile only | UNBOUND |
| A15 | pure compare/map/order/dependency; no direct A11 or external IO |
| I12 | trusted injection and redacted receipt projection; B05, no business writer |
상태축: Source priority / internal planned order / observed manager configuration / manager recognition / actual game runtime order/override UNKNOWN until A05 / historical Save observation via P04 only. 실제 게임 load order는 A05 검증 전 UNKNOWN.
프로필: P05 ModProfile/ProfileMember/ProfileChangeRequest; B03 mod_profile_internal collection. CREATE/COPY/EDIT/IMPORT exact immutable revisions; copy/import new profile default, explicit update exact destination revision and approval. No auto active profile switch/apply/install/sync. Foreign UUID/title/path not local identity; typed portable namespace/id/version hints and ordered enabled flags untrusted. Independent A15 exact map via trusted transport. Unresolved imports stay draft until mapping or explicit omission with new preview; no fabricated SourceRef or silent removal. Existing exact locally retired ref remains tombstone. Distinct profile and collection revisions, CAS under lock with expected digest; previous versions immutable; no cross-store rollback.
교환: MOD_PROFILE P05, CHALLENGE_PRESET P04 RPT26만 대상 후보. Explicit selected regular file, bounded strict decode; duplicate keys, unknown schema, invalid types, executable content, links/traversal rejected. No network/path auto-resolution. Exact mapping/validation and collection revision preview; explicit grant, re-read file hash, CAS app-only. P04 finite grammar and default cloning. Exact immutable version, explicit canonical destination disjoint from protected roots and manager config; exclusive no-clobber creation or verified equivalent. Overwrite only same-kind supported output with explicit approval and verified backup/restore. Stage/validate/recheck/readback; uncertain effect recovery required. No implicit manager apply or mod/document/Save output.
Manager: Exact version/build/schema/scope, read/write independently gated. No nearest parser fallback or auto launch. Protected game/mod/Workshop/Save/Workspace/output, ambiguous or linked target denies external write. Safe protected read only through existing approved owner, no generic access. OBSERVED→COMPARED→PREVIEW_READY→BACKUP_VERIFIED→APPROVED→PREPARED→APPLYING→READBACK→CONFIG_APPLIED. Exact backup/restore contract; one-use local grant binds base/proposed/comparison/backup/profile/index/adapter/schema/target/scope; verified exclusive quiescence or documented transaction, fresh handle/fingerprint recheck. Pre-effect abort; mismatch observe first; only exact own effect and authorized rollback; otherwise RECOVERY_REQUIRED. Separate restore preview/grant. CONFIG_APPLIED not game success. Same op and bound fingerprint returns known receipt; unknown effect no retry. Retain unresolved backup/journal, verify current target and backup before restore, no third-party overwrite; exact readback; no cross-store atomicity. Actual Windows crash/lock/power-loss/ACL tests required.
B04 15 ports/7 adapter ports/24 DTO/13 상태 기존 상세 유지, 합성31/31 당시 증거. 명시 Master owner overlay, 실제 schema/API/version, A01/A05/RIGHTS, persistence/transport 및 AC/TV/binding/UAT 필수.

### I12 신뢰·Add-on·진단
[B05](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B05-V2-V3-I12-TRUST-ADDON-DIAGNOSTICS-AND-LOG-WRITER-CONTRACT_v0.1.json): I12 existing Worker/Logging operation lifetime and diagnostic storage; A19 diagnostic policy; no UI change or business-effect ownership. Five logical responsibilities within I12: Worker Runtime, Trusted Result Registry, Add-on Broker candidate, Diagnostics Store, Diagnostic Log Writer candidate. A19 controls query/redaction/preview/receipt policy; I12 owns constrained log-only serializer and writer through existing P01→A19→I12, subject to explicit Master owner overlay approval and implementation evidence. No new graph permission. 실제 A19/I12은 [diagnostics.py](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/81e21c07e6b7ed2a9e4f441281ff7e138d186443/src/dd_viewer/backend/services/common/diagnostics.py) 및 SessionDiagnosticStorage 기반. B05 I12 5 논리 책임의 overlay 미승인/미활성. 
ToolResultRef 후보 필드: result_id: UUID; session_id: UUID; operation_id: UUID; generation: int; producer: fixed owner enum; result_kind: fixed discriminator; payload_fingerprint: Fingerprint; scope_fingerprint: Fingerprint; schema_version: str. Host fixed producer handler result matches independently bound operation/generation/context; actual typed payload and permitted kind/schema; OK or explicitly usable PARTIAL with coverage. ERROR/CANCELLED no normal result handle. Defensive copy/canonical typed serialization (stable keys, ordered lists, explicit tags, finite values). Never trust caller-created Result, digest alone or existing TaskEvent.result_ref as authentication. Cross-thread A11 result only through reviewed fixed transport. Exact registry membership, every ref field, session, producer-kind-consumer allowlist, current permission and scope subset, dependency/revision vector, digest and schema, expiry/revocation. Owner projects permitted subset; all required refs coherent or reject; no UI-provided InternalResolvedInputs. In-flight lease prevents eviction only, never bypasses revocation/expiry/current authorization. Revalidate immediately before use/owner effect. Bounded session-only, monotonic elapsed deadline candidate, explicit pin until terminal, budget eviction unpinned; if all pinned refuse new mint, never silently drop evidence. Session close invalidates refs/grants; revision change invalidates current use. Explicit frozen historical observation only for allowlisted historical read/report scope, not current apply/validation, current permission still required; no automatic Save reread or history. Numeric budgets/TTL, canonical codec, real dispatch/DI pending. P02 receives safe projections and opaque ref only. A06/A15/A18/A11 consume injected private typed inputs, not direct I12 call. Add-on/MCP never mint or receive live ToolResultRef, grants, private payload, raw Save/manager bytes. Existing A18 preview binds exact dataset and rendering inputs, no recomputation.
| 승인 검토 producer | 후속 kind | 허용 소비 후보 |
| --- | --- | --- |
| A04 via A06 | SAVE_OBSERVATION | A06 analyze/compare/challenge; no direct A18 raw Save |
| A06 | VIEWER_PROJECTION | A06 report, A18 document |
| A06 | REPORT_DATASET | A18 document only; report composition if typed and authorized |
| A15 | MOD_LIST\|MOD_DIFF\|INTERNAL_PLAN | A06 report, A18 tool document via exact approved projection |
| A16 | COMPOSITION\|DEPENDENCY\|COMMITTED_MANIFEST | A06 report, A18 document |
| A07 | LOCALIZATION_PROGRESS\|VALIDATION_OBSERVATION | A06 report, A18 document |
| A12 | RESOURCE_METADATA | A06 report, A18 document |
| A14 | VALIDATION_REPORT | A06 report, A18 safe validation document |
| A11 | CHALLENGE_PRESET | A06 challenge only; not raw A18 or MCP |
P05 kind 확장은 Names are B05 proposed discriminators for P05 typed outputs; no existing enum claim. P05 owner review + B04 approval + B02 exact kind/consumer signature mapping needed before mint; safe A15 MOD_LIST/MOD_DIFF/INTERNAL_PLAN projections only to report, no raw manager config to A18.
| 권한 후보 | 이름 | 조건 | 실제 효과 owner | 금지 |
| --- | --- | --- | --- | --- |
| A0 | read | approved exact Source/RecordRef and redacted bounded projection | A05/A06/A08 | no raw FS/DB/Save/secret |
| A1 | virtual | verified calculation, virtual state only | A06/D03 | no implicit A0 or mutation |
| A2 | draft | typed proposal and nonmutating preview; explicit scopes for any reads | A13/A14 | no staging/commit/export |
| A3 | workspace | separate local one-use grant bound to exact approved preview/target/revisions | A13/I08 | only owner performs effect; actual A01 and support required |
| A4 | mod_export | separate local one-use grant, committed validated snapshot and exact destination | A17/I09 | no automatic install or overwrite |
| A5 | external_settings | separate local one-use grant, verified protected-root-external interface, backup/readback/restore | P05 A11/I11 | unbound owner overlay and actual external adapter; no direct addon effect |
A11 metadata CAS only; A09 display pure; static inspect/prepare/start/receive/revoke/receipt remain I12 candidate caller UNBOUND. Explicit local launch, verified exact target/package/dependencies/rights/policy/OS isolation, host-authenticated bounded IPC fixed typed enum, principal/session/sequence/deadline/quota. Default deny/no inherited capability. A0-A2 bounded read/virtual/proposal only; A3-A5 proposal to existing local UI and separate one-use owner grant, not effectful IPC. No arbitrary command, shell, network, direct source/Save/Workspace/DB or inherited handles/credentials. External tool independent process; local guide inert, links manual HTTP(S). No auto installation/launch or restored grants. No in-process plugin or I13 bypass. First reject new requests and invalidate sessions/grants, cancel pre-effect eligible work; already committed owner receipt wins, unknown effect recovery-required. No arbitrary process termination of game/manager; terminate only verified contained session. Exit code is not effect result. OS isolation mechanism, package/SDK/IPC implementation, quotas and real Windows containment tests open. 등록/활성/실행 구분, 기본 LINK ON, EXTERNAL_ADDON/INTERNAL_ADDON/USER_GUIDE OFF. 재시작 세션/grant 복구 금지.
B03 I12 진단 DB 6테이블(미활성):
| 테이블 | 역할 |
| --- | --- |
| diagnostic_meta | schema/snapshot revision, monotonic accepted event watermark, completeness |
| issue_episode | canonical typed cause/target/field tuple, episode/state/severity/classification |
| accepted_event | event ID and producer/op/generation/sequence, payload digest, monotonic accepted watermark |
| log_entry | independent redacted log rows; deletion never cascades to issues |
| task_receipt_projection | redacted owner receipt outcome, not source-of-truth effect |
| issue_resolution_receipt | exact trusted owner predicate/scope/revision/watermark/evidence |
- I12 only authenticated fixed producer; canonical key tuple normalized under exact versioned owner rule, full tuple equality, bounded encoding, no raw secrets/absolute path in public projection. Unknown targets operation/event scoped. SQL constraints do not prove auth, key canonicalization, schema type, actual effect, owner identity. All validation in typed repository before write.
- One writer transaction: validate event identity+digest and op/generation/sequence; exact replay no-op, changed digest conflict; allocate monotonic watermark from meta, insert accepted event + open/update episode/log/receipt projection + increment snapshot revision atomically. No watermark reuse, no blind retry on uncertain commit. Receipt projection may advance only from trusted owner monotonic outcome, cannot authorize effects; effect source remains original I08/I09/I10/P05 owner.
- Resolve only trusted current exact predicate+scope+revision vector, full coverage, no newer observation, known effect; CAS state_revision/latest_watermark under writer; update OPEN→RESOLVED and insert resolution receipt atomically, increment snapshot revision. No direct set-resolved, warning downgrade/disable/log delete/partial absence cannot resolve. Recurrence new episode, previous history retained. Receipt projection not resolution by itself.
- P08 global total distinct unresolved ERROR; WARNING separate, 8 approved buckets plus residual count (no ninth formal category); legacy classification or coverage unknown yields null/unknown with last verified labelled. Log truncation distinct from issue completeness. All UI same immutable snapshot; log deletion and retention never erase active issue/event identity or resolution receipt. 30d default 7/30/90; 10MB/file 100MB total candidate log policy only, DB page reclamation/limits not equated. No automatic deletion of accepted-event replay ledger or unresolved records until retention/replay proof; pressure -> fail closed and incomplete, no false zero.
- Restart validate schema/integrity/FK, metadata singleton, watermark and receipt linkage, owner reconciliation, replay dedup, incomplete state until known. Bounded memory fallback, no recursive logging failure, preserve owner outcome even if diagnostics fails. No prior memory sessions recoverable. Restore backup verified before activation. Actual I12 trust/broker B05 held; no persistent ToolResultRef, approvals, secrets, raw Save or addon live handles.
B05 진단 이벤트: Only fixed trusted P01 bridge, producer-specific typed observation and verified owner receipt. Bind event UUID and producer/operation/generation/sequence/digest; accept exact replay no-op, changed duplicate conflict, unknown authority rejected. Task sequence monotonic not contiguous due to legitimate cancel ordering; Add-on IPC uses strict per-session replay/sequence policy. Missing required evidence marks completeness incomplete; never infer resolved or no effect. Single I12 writer atomically updates accepted event/watermark, episode, log, receipt projection and snapshot revision; no recursion on store failure. 이슈 해결: Versioned full semantic cause/target/field tuple, unknown operation/event scoped; duplicates update episode; reappearance after resolution new episode. Only trusted owner exact predicate/scope/current revision/full coverage/latest watermark/known effect + ABSENT_VERIFIED resolves, CAS and receipt atomic. Delete log/disable/quarantine/approval alone not resolution. Existing actionable warnings retained as legacy until recheck; distinct global unresolved ERROR, WARNING separate; 8 exclusive buckets and residual unclassified, incomplete null not zero; shared revision Home/statusbar/log. 효과/상태 분리: TaskState and ResultStatus distinct from effect and issue. P07 HOST_EFFECT_PENDING is nonterminal, FAILED_NO_EFFECT maps to B03 NO_EFFECT plus failed task; do not insert new outcome enum without schema review. B03 NO_EFFECT/PROPOSAL_ONLY/COMMITTED/RESTORED_VERIFIED/RECOVERY_REQUIRED/UNKNOWN. Owner receipt authoritative, diagnostic projection redacted and non-effectful. Cancellation after commit not rollback. Diagnostic failure never rewrites owner receipt. Bounded fallback, last verified labelled, no prior volatile history recovery.
로그 출력: A19 prepares/authorizes local explicit export; I12 narrowly scoped serializer+writer candidate. Existing P08 prepare_log_export stays preview; proposed apply_log_export(preview_id,context) -> Result[DiagnosticExportReceipt] under A19/I12 only, B02 approval pending; no active new API. P01 local UI path only. TXT/CSV/JSON UTF-8 only. Typed allowlisted safe rows: timestamp, severity, stable code/category/key, localized safe message if selected, safe feature, pseudonymous or explicitly allowed references, operation/issue IDs as permitted; schema/version/coverage/filter/snapshot metadata. No raw Save, config, full file, translation corpus, token, password, arbitrary exception, command payload or untrusted addon free text. Default redact paths/identifiers; optional safe approved exact path field only when available/allowed, no secret or protected Save location ever. CSV formula-safe text escaping candidate (leading formula/control chars, quotes/newline handling), JSON strict encoding, TXT escape control characters; real format tests pending. Freeze exact selected filter/all-log snapshot, row set/count, completeness, selected fields/locale, format/codec version, redaction policy and digest; local approved destination opaque ref, expected fingerprint/existence, expiry/session/operation. Review included fields, redaction and overwrite scope. Later appended rows not part of labeled historical snapshot; deleted/expired/revoked rows invalidate preview, no resurrected logs. No user-submitted raw data or paths in grant. Separate trusted one-use local authorization. CFG-02 approved Export root or explicitly approved safe log destination within established policy; distinct log file target, do not forbid entire approved Export root. Reject source/game/mod/Workshop/Save/Workspace/app private data and existing unrelated mod/document output overlap, traversal, links/reparse/hardlinks/ambiguous ACL or target. No network, elevation, remote transmission or automatic upload. New files no-clobber, existing same-kind log export only explicit overwrite+verified backup/restore; no arbitrary overwrite. Preview → validated snapshot/destination → explicit grant → lock/recheck → stage+parse/readback → no-clobber/verified replace → reopen exact hash/format/count → receipt. Backup before overwrite; exact old/current/staged digests and operation identity, candidate app-private journal for uncertain effects (not new diagnostic DB or fifth authority); no secrets/grant persist. Cancel before effect safe, after effect use actual readback, unknown recover required. Rollback only exact own effect and authorization; third-party changes preserved. Replay same operation and bound digest returns known receipt, changed conflicts, unknown no retry. Log export does not resolve/delete issues or alter business effect. LG-13 30d default, 7/30/90 choices; applies to ordinary logs only. LG-14 rotating file logs 10MB/file and 100MB total initial technical candidates, LG-18 app Logs/ location candidate: B03 SQLite remains sole authoritative diagnostic store; optional bounded redacted rotating file projection (not second issue authority) proposed for LG14/18. Physical rotation, synchronization, limits, retention reconciliation and safe directory remain open; do not equate SQLite page size with rotating files or mark LG14 complete. No export to app private Logs path via public writer; open folder local read action only when actual path bound. On log writer failure bounded nonrecursive fallback, diagnostics health separate.
B05 기존 synthetic94/94, B03 SQLite18/18, B02 24/24는 기록 시점 합성 검증이며 실제 store/broker/log writer 시험 아님.

### 출력·권한·검증 경계
V1 승인 PLAN09 별도 상세 본문 유지: A17/I09 Custom Mod, A18/I10 문서 PPTX/XLSX/DOCX/TXT, I13 MCP OFF·동일 지원 서비스/권한 교집합·로컬 승인, 원본 및 Save RO. I12 로그 TXT/CSV/JSON 후보는 A18 문서 출력과 다른 책임. P04 Save session-only manual read, A06 분석·A18 safe report projection, raw Save/manager payload/외부 arbitrary command 금지. 미지원 포맷·권리·실제 쓰기 fail closed. 
기존 COM-AC 역할 연결(신규 ID/수락 추가 아님):
| 기존 AC | 상위 공통 설계 확인 책임 | 현행 검증 경계 |
| --- | --- | --- |
| COM-AC01/02/03/12 | Source/Index/identity/search/LOC·오류 | D01/D02/D04, TV-D, 실제 데이터/LOC2 |
| COM-AC04 | A09 Route/Back/context | 실제 exact binding·회귀 |
| COM-AC05/06/07/08 | A13/I08/A14/A17/I09 안전·revision·최종 검증 | A01/WRITE, A05/PACKAGE, SAFE/TV-W |
| COM-AC09/10 | I13 같은 조회/권한 및 OFF | 실제 MCP·권리·실행 |
| COM-AC11 | A18/I10 문서 4종 | 실제 renderer/권리/파일 readback |
R3 완료 범위: 공통 실제 소비용 조회 본문(데이터/DTO/서비스, storage/권한/Route, 실패/이관/진단) 통합, V1 실제 소스 정적 확인. 기존 40/97, 20서비스, 22데이터군, COM-AC01~12, R1/R2 추적 수치·승인 그대로. B02~05/P09의 원문 pin과 실제 권위 분리. 미완: 모든 120 후보 물리 시그니처/전수 AC/TV·DI/AST/dispatch/실제 DB·Windows/Save/LOC2·rights, B07~09 및 V2/V3 actual predecessor, V4~6 물리 상세. R3 통합 범위는 1차 본문 반영 완료/전체 부분 완료. B07은 관련 계약 정리 후 독립 진행 가능, FULL TASKS NO-GO 유지. 신규 제품 시험/CI/코드/main/승인/정식 ID/파일/DB/Tasks 없음. 
| 고정 설계 근거 | blob |
| --- | --- |
| [B02-V2-V3-PORT-AND-NESTED-DTO-CONSOLIDATION_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B02-V2-V3-PORT-AND-NESTED-DTO-CONSOLIDATION_v0.1.json) | 384e580dc89c63b58a8bf903f9242a579f80fb7a |
| [B03-V2-V3-PERSISTENCE-TRANSACTION-AND-MIGRATION-CONTRACT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B03-V2-V3-PERSISTENCE-TRANSACTION-AND-MIGRATION-CONTRACT_v0.1.json) | c37e5f5d692742e1e6be597c0f68064da4e86415 |
| [B04-V2-V3-I11-EXTERNAL-ADAPTER-AND-EXCHANGE-OWNERSHIP-CONTRACT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B04-V2-V3-I11-EXTERNAL-ADAPTER-AND-EXCHANGE-OWNERSHIP-CONTRACT_v0.1.json) | 400e1d78cfffc497034edec0916025aa6801b403 |
| [B05-V2-V3-I12-TRUST-ADDON-DIAGNOSTICS-AND-LOG-WRITER-CONTRACT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/B05-V2-V3-I12-TRUST-ADDON-DIAGNOSTICS-AND-LOG-WRITER-CONTRACT_v0.1.json) | 1b931c0959262fabad6dda417e38aed79ae1ec22 |
| [P09-V2-V3-ROUTE-UIUX-AND-SERVICE-INTEGRATION-CONTRACT_v0.1.json](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/8f0174a68e6d8c3fdb0885d8a98e24c1b68732d0/docs/architecture/P09-V2-V3-ROUTE-UIUX-AND-SERVICE-INTEGRATION-CONTRACT_v0.1.json) | 94bce4b0332b25365c6642762cf472fdf98f770f |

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

## 검증·출시·인계
PLAN01~10 기존 조건부 승인 10/10 및 Master MP01~12 상위 논리 설계 12/12 유지. 7 위험 IDENTITY/RUNTIME/LOC2/WRITE/PACKAGE/LOADORDER/SAVE 및 RIGHTS와 A01~06 실제 기술 조건, P04-I02~08, H01~34 잔여 원문 유지. 실제 제품 수락은 해당 버전 REQ/AC/TV·Windows/게임/안전·UIUX·회귀·이관·UAT·배포 증거. A01 fail closed, 해당 기능별 게이트; 전체 문서 정리 완료가 V1 독립 구현의 선행 조건 아님. 현재 T05~08 및 실제 구현/기술 상태는 TASKS-001/기술 검증 최신 원문 조회, 이전 CI/NOT_RUN은 당시 기록이지 현재 모든 테스트 상태를 덮어쓰지 않음. Beta는 V2 실제 선행 능력과 V1/V2 계승 검증 필요. V4~6 독립 관리.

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
V1 승인 기준선 주요 표·영웅/도구 설계 추적표, D01~08, 40 모듈 책임, 출력/MCP 본문, V2~6 버전별 개정 경계를 한 문서로 통합했다. 원문 및 명시적 최신 정정 적용; 신규 승인/정식 ID/기능·코드·main·Tasks 변경 없음. 기존 545 후보 경로의 본문 전수 감사, V1 805개 개별 의미/AC/TV, V2 상세 추적 및 V3 물리 계약 전체, 실제 기술/권리/제품 실행, Notion DB 행 정본 매핑은 아직 미완. R1~R6 전체 완료 아님. 새 분할 작업·개별 관리대장 생성 없이 기존 두 허브 및 동일 통합본을 갱신한다.


## 현행 관리 구조 및 연구·UI 언어 연결 — 2026-12-09 KST

사용자 채택: 제작자는 [WORK-AREA-001 작업 영역 통합 관리표](https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac) 한 곳에서 출시 목표, 작업 상태, 결과, 제한, 승인/다음 판단을 관리한다. 기존 [Project Dashboard](https://app.notion.com/p/419c68f5db4c8162a584c90cd63ef75c)는 진입점만 유지. AI는 [요구사항 통합 정의서](https://app.notion.com/p/430c68f5db4c81e09590d863c53212b2) 및 [설계 통합 정의서](https://app.notion.com/p/430c68f5db4c8192a9b6fa280deb5948)에서 관련 절/원문/Revision만 선택 조회한다. [프로젝트 가이드](https://app.notion.com/p/419c68f5db4c811c8e72da2d4eec454d) 운영 규칙 반영. 기존 Registry/Library DB 항목은 속성/이력 보존을 위해 물리 이동/복제하지 않고 직접 참조한다. 새 페이지/DB/세부 작업 ID 없음.

| 설계 영역 | 직접 조회 위치 및 주요 근거 |
| --- | --- |
| 공통 시스템·백엔드·데이터·서비스 | [설계 02](https://app.notion.com/p/431c68f5db4c81778404edba9c9250d3): ENV-05, Python 3.14.10/PySide6 6.11.3/pytest 9.2.0/SQLite, Windows x64 및 GitHub 설정; [GR v1.0](https://app.notion.com/p/42fc68f5db4c81ec9a5fc73288685fb1), [생성 규격 v0.3](https://app.notion.com/p/430c68f5db4c814daceec23df4348b12), [공식 문헌](https://app.notion.com/p/430c68f5db4c81c39322ea88209e460a), [OSS 권리](https://app.notion.com/p/431c68f5db4c81b98211cf8ddc44907f). 실제 엔진·권리·지원 형식 검증 별도. |
| 프론트엔드·UI/UX·Route | [설계 03](https://app.notion.com/p/431c68f5db4c8157b5aaee0a1f52b5fd): UI/UX 통합 설계, 제작자 보고서, P09, [Settings 언어 기준본](https://app.notion.com/p/42dc68f5db4c81fcb477fa95c7da9738), [언어 인계 고정본](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/9dd596795d403e9b7a391510f439e83645cdac40/docs/architecture/ui-terminology/UI-LANGUAGE-BASELINE-HANDOFF_v1.0.md). 기본 13+ko2 1개, 1,189키/파일, 정적 기준본 완료; 실제 UI 연계·글꼴·폴백·게임 LOC2/UAT 잔여. UX10 HOLD. |
| Version Plan·기능별 상세 설계 | [설계 04](https://app.notion.com/p/431c68f5db4c810b85a1c172cafa5ac0): [BM 표본](https://app.notion.com/p/42ec68f5db4c818a8a6fc1bd58ad316c), [THM R002](https://app.notion.com/p/42ec68f5db4c819c86cdd03a9328f04c); 기존 메뉴/도구 소분류에 연구 근거 연결. V2 제작자 가이드 및 Scene Composer, V3 MTL 모딩 기법 도감/구현 방식 분석은 모드 생성 내부, MA 구성·변경점 분석은 모드 관리 내부 진입(정확 leaf 검토), 자원 관리자 번역/폰트, 일괄 조정 및 분석·연구에 검증된 근거만 사용. V4 테마 창작은 기존 기능 확장, Route 미확정. |
| 검증·위험·호환·개발 인계 | [설계 05](https://app.notion.com/p/431c68f5db4c815fb97fe20b57f0793b): A01~06 계획/고정 증거, GR/생성 규격 실제 게임 시험, OSS/배포 권리, Tasks/CI/제품 UAT 경계. 최신 시험 원문 별도 조회. |

W35~40은 부분 완료(언어 제작·정적 기준판 및 원문 연결 확인, 실제 제품 검증 잔여). W19/W26/W28~30은 검증/Tasks 근거 연결 보완, 실제 상태 유지. W15 사용자 UI/UX 보고서와 AI 상세 설계 분리. W33 단일 관리 구조. 기존 승인 ID·V1 Tasks·기술 게이트·코드/main·제품 시험 변경 없음. 이 개정은 문서 관리와 연구 참조 연결이며 개별 REQ/AC/TV 전수 통합, 실제 서비스 binding, 완결 QA/UAT 보고서 작성 완료가 아니다.
