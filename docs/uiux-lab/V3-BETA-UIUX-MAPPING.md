# V3 Beta UI/UX 작업 및 초기 화면 매핑 — v0.1

Draft / 2026-12-09 KST. 공식 요구사항/PLAN/제품 변경 아님.

## 1. 2026-12-09 — Alpha/Beta 병행 작업 경계 및 V3 화면 매핑

사용자 결정: Alpha(V1) 실제 프론트엔드 설계·제작은 별도 대화, 현재 대화는 V3 Beta 전체 화면 요구사항 매핑 및 UI/UX 설계 전용. Alpha 공통 구현 결과를 참조하되 별도 대화의 작업 상태를 임의 변경하지 않음. 14절 사용자 변경 요청 유지. UX-10 HOLD, V2/V3 전체 Tasks NO-GO 및 기존 승인 범위 유지. 실제 Beta 제품 구현/라우트 활성화/병합 승인은 이번 결정에 포함되지 않음.

| 작업 관리 ID(제안) | 작업 | 종료 조건 | 상태 |
|---|---|---|---|
| BUX-01 | V3 기준선·화면 인벤토리 | 55개 route 후보, global/internal 구분, 최신 통합/개별 기준 및 overlay 고정 | 초기 목록 추출 |
| BUX-02 | 요구사항 양방향 추적 | 계승 V1/V2 + V3 REQ/AC/TV의 화면·내부 진입·비UI 책임 및 예외 연결, 미연결 명시 | 대기 |
| BUX-03 | Alpha 공유 계약·V3 차이 | 실제 공유 컴포넌트 ID, props/상태/이벤트, 토큰/아이콘, 공통 변경 영향, 버전별 차이, 고정 증거 | 대기 |
| BUX-04 | V3 AppShell·공통 UX | Data Sources 체크 dropdown, 열린 화살표, hover/pin, 10 아이콘, navigation/Back/권한·상태 | 대기 |
| BUX-05 | 계승 화면 상세 설계 | 49개 계승 화면 기준 확인 및 V3 변경 반영; Alpha 공통 재사용 | 대기 |
| BUX-06 | V3 전문 기능 화면 | 6개 신규 프로파일 및 내부 화면·조건부 진입 설계, 실제 기능 미연동 명시 | 대기 |
| BUX-07 | 다국어 차이표 | 14개 기준 카탈로그와 UI 키 비교, 신규/변경/누락/변수·문맥 확인, 실제 연동은 Alpha 공통 기반과 협의 | 대기 |
| BUX-08 | V3 통합 검토용 HTML | 전체 화면 탐색과 실제 사용자 UI 구조, test harness 분리; 실제 제품 코드와 혼동 금지 | 대기 |
| BUX-09 | 통합 검수/인계 준비 | 사용자 변경 검수, Alpha 차이·UI coverage·잔여 기술 게이트, 사용자 확인 및 별도 승인 | 대기 |

Alpha 결과를 받을 때 공통 변경은 컴포넌트 ID/변경 전후/적용 버전/이벤트·상태 계약/고정 commit/검증 근거/영향 화면을 기록하고 Beta에서 수용 여부 검토. Alpha가 끝날 때까지 Beta 설계를 중단하지 않고 공통 미확정 사항은 후보로 표시. 실제 구현은 제품 Tasks 및 기술 게이트에 따름.

초기 근거: [P09 고정 원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/e6cdcb33d9c8c1ba4a52bc03c33a0c569706e4e2/docs/architecture/P09-V2-V3-ROUTE-UIUX-AND-SERVICE-INTEGRATION-CONTRACT_v0.1.json). V3 55 소분류 route 후보(중복 0), V2 component contract 연결 49개/784셀, V3 extension 필드 11개, global 3개, internal_views 전체 계약 30개(버전 적용 여부 개별 확인). 이는 P09 데이터의 구조 추출이며 REQ/AC/TV 전수 검수·실제 라우트 동작·V3 개별 컴포넌트 적용성 검증 아님. P09의 후보 판정 및 open evidence 유지. 다음 BUX-01 최신 원문 기준 고정 및 BUX-02 화면별 추적.

## 2. 초기 55개 화면 인벤토리

P09 V3 행 그대로 추출. route ID와 owner는 계약상의 후보이며 실제 구현 지원 증거 아님. 각 행의 개별 REQ/AC/TV 및 최신 CR 대조는 미수행.

| 대분류 | 화면 | Route 후보 | 프로파일 | 서비스 후보 | 계승 셀 수 | V3 확장 필드 | 상세 요구사항 추적 |
|---|---|---|---|---|---:|---|---|
| 데이터 파일 | 기본 게임 | data.base | source | A05, A06, A08 | 16 | — | PENDING |
| 데이터 파일 | 로컬 모드 | data.local | source | A05, A06, A08 | 16 | — | PENDING |
| 데이터 파일 | Steam Workshop Mods | data.steam | source | A05, A06, A08 | 16 | — | PENDING |
| 데이터 파일 | 사용자 커스텀 모드 | data.custom | source | A05, A06, A08 | 16 | — | PENDING |
| 데이터 파일 | Workspace Copy | data.workspace | workspace | A13, A14 | 16 | — | PENDING |
| 데이터 파일 | 모드 내보내기 | data.export | package | A17 | 16 | — | PENDING |
| 영웅 | 영웅 목록 | hero.list | list | A05, A06 | 16 | — | PENDING |
| 영웅 | 영웅 뷰어 | hero.viewer | viewer | A06, A08, A12 | 16 | 있음 | PENDING |
| 영웅 | 영웅 구성 | hero.build | virtual | A06, A11 | 16 | — | PENDING |
| 영웅 | 영웅 도감 | hero.codex | codex | A06, A08 | 16 | — | PENDING |
| 영웅 | 영웅 스킨 | hero.skin | skin | A12, A13, A14 | 16 | — | PENDING |
| 영웅 | 영웅 설정 | hero.settings | editor | A13, A14 | 16 | — | PENDING |
| 몬스터 | 몬스터 목록 | monster.list | list | A05, A06 | 16 | — | PENDING |
| 몬스터 | 몬스터 뷰어 | monster.viewer | viewer | A06, A08, A12 | 16 | — | PENDING |
| 몬스터 | 몬스터 구성 | monster.build | encounter | A06, A08 | 16 | — | PENDING |
| 몬스터 | 몬스터 도감 | monster.codex | codex | A06, A08 | 16 | — | PENDING |
| 몬스터 | 몬스터 스킨 | monster.skin | skin | A12, A13, A14 | 16 | — | PENDING |
| 몬스터 | 몬스터 설정 | monster.settings | editor | A13, A14 | 16 | — | PENDING |
| 골동품 | 골동품 목록 | curio.list | list | A05, A06 | 16 | — | PENDING |
| 골동품 | 골동품 뷰어 | curio.viewer | viewer | A06, A08, A12 | 16 | — | PENDING |
| 골동품 | 골동품 도감 | curio.codex | codex | A06, A08 | 16 | — | PENDING |
| 골동품 | 골동품 스킨 | curio.skin | skin | A12, A13, A14 | 16 | — | PENDING |
| 골동품 | 골동품 설정 | curio.settings | editor | A13, A14 | 16 | — | PENDING |
| 던전 | 던전 목록 | dungeon.list | list | A05, A06 | 16 | — | PENDING |
| 던전 | 던전 뷰어 | dungeon.viewer | viewer | A06, A08, A12 | 16 | — | PENDING |
| 던전 | 던전 구성 | dungeon.build | layout | A06, A13, A14 | 16 | — | PENDING |
| 던전 | 던전 도감 | dungeon.codex | codex | A06, A08 | 16 | — | PENDING |
| 던전 | 던전 스킨 | dungeon.skin | skin | A12, A13, A14 | 16 | — | PENDING |
| 던전 | 던전 설정 | dungeon.settings | editor | A13, A14 | 16 | — | PENDING |
| 마을 | 마을 모습 | hamlet.list | hamlet | A06, A12 | 16 | — | PENDING |
| 마을 | 마을 뷰어 | hamlet.viewer | viewer | A06, A08, A12 | 16 | — | PENDING |
| 마을 | 마을 구성 | hamlet.build | layout | A06, A13, A14 | 16 | — | PENDING |
| 마을 | 마을 도감 | hamlet.codex | codex | A06, A08 | 16 | — | PENDING |
| 마을 | 마을 스킨 | hamlet.skin | skin | A12, A13, A14 | 16 | — | PENDING |
| 마을 | 마을 설정 | hamlet.settings | editor | A13, A14 | 16 | — | PENDING |
| 도감 | 기벽 / 질병 | codex.quirk_disease | codex | A06, A08 | 16 | — | PENDING |
| 도감 | 버프 / 디버프 | codex.buff | codex | A06, A08 | 16 | — | PENDING |
| 도감 | 장신구 | codex.trinket | codex | A06, A08 | 16 | — | PENDING |
| 도감 | 아이템 / 자원 | codex.item | codex | A06, A08 | 16 | — | PENDING |
| 도감 | 효과 / 효과검색기 | codex.effect | codex | A06, A08 | 16 | — | PENDING |
| 도감 | 영웅의 기상 / 절망 | codex.affliction | codex | A06, A08 | 16 | — | PENDING |
| 도감 | 일지 | codex.journal | codex | A06, A08 | 16 | — | PENDING |
| 도감 | 원본 데이터 조회 | codex.raw_data | raw | A06, A08 | 16 | — | PENDING |
| 도감 | 설정 | codex.settings | editor | A13, A14 | 16 | — | PENDING |
| 분석 및 연구 | 데이터 관계 탐색기 | analysis.relations | relation_path | A08 | 0 | 있음 | PENDING |
| 분석 및 연구 | 게임 시스템 탐색기 | analysis.systems | rule_research | A06 | 0 | 있음 | PENDING |
| 분석 및 연구 | 전투 시뮬레이션 | analysis.combat | combat_virtual | A06 | 0 | 있음 | PENDING |
| 분석 및 연구 | 밸런스 분석 | analysis.balance | analysis_compare | A06 | 0 | 있음 | PENDING |
| 분석 및 연구 | 성능 분석 및 최적화 | analysis.performance | measurement | A19 | 0 | 있음 | PENDING |
| 분석 및 연구 | 리포트 | report.main | rpt | A06, A18 | 16 | 있음 | PENDING |
| 도구 | 모드 관리 | tools.mod_manager | mm | A15, A11 | 16 | 있음 | PENDING |
| 도구 | 모드 생성 | tools.mod_builder | mc | A16, A13, A14 | 16 | 있음 | PENDING |
| 도구 | 일괄 조정 및 자동화 | tools.batch_automation | batch_preview | A13, A14 | 0 | 있음 | PENDING |
| 도구 | 내보내기 | tools.document_export | doc | A18 | 16 | — | PENDING |
| 도구 | 자원 관리자 | tools.resource_manager | resource | A07, A12, A13, A14 | 16 | 있음 | PENDING |

## 3. 별도 화면 및 내부 진입

- home: V1 existing, V2+ errors, V3+ extension
- favorites: exact stored page/ref, unresolved retained
- settings: global toolbar; V3 extensions internal

P09 internal_views 30개는 전체 계약의 항목 수로 V3 전용 개수 아님. BUX-01에서 버전별 적용 및 정확 목적지 확인. 내부 진입을 55개 메뉴에 중복 추가하지 않음.

## 4. 근거 및 제한

- [요구사항 통합 정의서](https://app.notion.com/p/430c68f5db4c81e09590d863c53212b2)
- [V3 기준선](https://app.notion.com/p/42ec68f5db4c81608d32f62b200981b0)
- [NAV-MATRIX](https://app.notion.com/p/42ec68f5db4c815d99cdcc2f99529ccb)
- [UI/UX 통합 설계](https://app.notion.com/p/430c68f5db4c815c8aded80522af44e0)
- [P09 원문](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/e6cdcb33d9c8c1ba4a52bc03c33a0c569706e4e2/docs/architecture/P09-V2-V3-ROUTE-UIUX-AND-SERVICE-INTEGRATION-CONTRACT_v0.1.json)

P09 review gaps 원문 요약: V2 행별 REQ/AC/TV 부분 완료, V3 전체 컴포넌트 적용성 미검수, 저장 route 이관·동적 route·지원/Qt·접근성·DI 미검증. 72개 후보와 UX10 HOLD 유지. BUX-01~09는 설계 관리 번호(정식 REQ/AC/TV 아님). 실제 시험 NOT_RUN.
