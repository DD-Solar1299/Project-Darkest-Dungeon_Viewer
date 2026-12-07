# UX-07-02 — 영웅 뷰어 기본·확장 와이어프레임 v0.1

2026-12-07 · Draft / 사용자 시각 검토 대기. SDD-HERO-001 v1.1 FIN-04, REQ-HERO-VIEWER-001, FE/API/BE-HERO-001, PLAN-07-04 및 07-09 Runtime 정합화 우선. PLAN-07 조건부 설계 종료 승인 유지. UX-04 색상, UX-05 간략 AppShell, UX-06 CS/CD/CN/CU 및 UX-07-01 정확 선택 연결 재사용. 기존 SDD V1~V3, 요구 ID/AC/TV, P0~P2/후속 단계, 40모듈/97간선 및 제품 코드/기술 게이트 변경 없음. Figma 보류. 실제 제품 구현 또는 기술 검증 아님.

## HV-WF-01 기본 화면
```text
[검색 Hero Dropdown (roster + 이름 + 출처)] [‹/›] [목록]
[Data ID / Source / RecordRef] [Skin Dropdown] [확장 화면 열기]
┌─ Preview Canvas (좌측) ───────────┬─ Skill / Action (우측) ──────┐
│ Spine / 실제 animation / FX     │ [전투 | 야영] [레벨]          │
│ Flip / Bone / Background       │ Skill 목록 / Action Dropdown  │
│ Pan / Zoom / Focus              │ 설명 Hover / Click / Pin / ESC│
│ Play Pause Stop Reset Loop Speed│ 사용 위치 4 3 2 1             │
│ Δt / Seek / View Reset          │ 대상 위치 1 2 3 4 / 유형       │
└─────────────────────────────────┴───────────────────────────────┘
[Basic | Source | Raw | Localization | User Changes | Related | FileRef]
[Related Files: Path / Type / Source / Exists] [Workspace File Drop]
```
공통 헤더 CS는 목록 전체 중복 없음. 동일 ID 다른 출처 정확 RecordRef. Dropdown roster portrait와 목록 standing 구분. backend default_skin_id(사용자 변경→명시 메타→ID 정렬 첫 항목), 실제 스킨별 portrait; UI 임의 기본값 금지. 선택 언어→참조→영어→ID 및 UI 번역 별도. 전투/야영 분리, 실제 레벨별 데이터·아이콘·스킬/Action/FX 근거. 직접 Action 변경이 스킬 범위를 바꾸지 않음. 연결 없음은 임의 매핑 금지. 샘플은 합성 Hero 3개/스킨/스킬, 동일 ID 복수 출처, roster 자리 및 모의 default 값, 검색/이전다음/목록 이동 의도만. 실제 목록/언어 전환/지원 route/파일 API 미연동. 스킬 레벨 값은 UI 조작만, 실제 레벨별 범위 생성 없음.

## HV-WF-02 공통 Preview 및 설명

| 제어 | 의미 |
| --- | --- |
| Play / Pause | 실제 재생 / 현재 시간 보존 |
| Stop | 시작 시간 복귀, 스킨·스킬·Speed/Loop·전투 불변 |
| Playback Reset | 재생 상태 초기화; 샘플 1×/Loop ON 후보 |
| Loop / Speed / Seek | 시간 기반, 실제 duration, Δt 또는 검증 keytime |
| Flip / Bone / Background | 좌우 반전, 실제 Runtime BoneWorld만, 배경 |
| Pan / Zoom / Focus / View Reset | 화면 조작만 초기화, 재생/Build/전투 불변 |
| Tooltip / Rich Tooltip / Popover | Hover ON, Click 상세, 이탈 닫기, Pin, ESC, OFF에도 Click |
| RelatedLink | 검증된 exact ref·지원 목적지, 미지원 이유 표시 |

실제 2.1.25/27 목표, A12 resource_set(Skel/Atlas/PNG 및 다중 texture/FX, 실제 animation_names/version)→P03 RuntimeAdapter. METADATA_READY≠PLAYBACK_VERIFIED≠visual_correctness. 누락 FX만 격리; 필수 리소스/버전 미지원 재생 제한. 메뉴 이탈/교체 stop→release 및 늦은 handle 해제, 실제 ACK 검증 필요. Vector Phase1 제외. 샘플은 3초 도형 시간 루프/seek/속도/반전/pan/zoom/키보드 포커스, 실제 캐릭터·Bone·FX 아님. Bone 버튼 비활성(가짜 뼈 금지), 모의 리소스 시나리오. Hover/Click/Pin/Esc 샘플; 전역 설정 및 화면별 override 제품 계약 유지. 원문 근거/수치/조건/지속 등 없는 정보 생성 금지. 정확 reset 기본값/단축키/FX 정리 후보. 실제 브라우저 이벤트 및 자원 해제 미검증.

## HV-WF-03 범위 및 확장 화면
```text
[공통 Hero/Skin/Skill/Action] [← 기본 화면]
[공통 Preview / Playback] [공통 스킬·설명·정적 범위]
[BuildSnapshot: 기본 / 사용자 / Save] [최종 스탯·레벨·장비·효과]
┌─ Allies 4 3 2 1 ──────────────┬─ Enemies 1 2 3 4 ──────────────┐
│ 고유 instance_id / actor       │ monster ref / 다열 점유         │
│ 빈 슬롯 / 클릭 / Drag & Drop   │ target / HP PROT Dodge 저항     │
└────────────────────────────────┴─────────────────────────────────┘
[Party Name / 사용 가능 여부·사유 / 실제 유효 대상]
[Expected Result (상태 불변)] [Execution Result (임시 상태)]
[명시 실행] [Battle Reset] [Skill / Effect / Monster 링크]
```
전환 버튼(Tab 아님) 최초 Basic, 전환 Stop, 유효 영웅/스킨/스킬/속도/Loop/표시 유지, 확장 지연 로드, 유효 이전 배치 유지. 변경 시 stale preview/target 무효, 실제 재조회. 샘플은 확장 영역 DOM 조건부 생성, 데이터 지연 로드 서비스 미연동. 영웅 변경 시 관련 선택 재평가 및 기존 배치 초기화(후보); 언어 변경만 리소스 재로드하지 않음(제품).
- HV-RANGE001/002: 정적 사용열/대상열 및 진영·자신/무작위/단일·다중, 원문/정규화/검증 별도. 모르는 토큰 UNKNOWN. 실제 관측 divine_grace .launch 43/.target @4321 및 nebula_miller_JN1 .target ~1234는 의미 검증 아님. 샘플은 자체 배열 fixture만 사용, 전투/야영 분리. UI에서 실제 유효 대상을 추측 금지.
- HV-BUILD001~008: 기본/사용자/Save 불변 snapshot, 최종 능력치·스킬 레벨·장비·장신구·기벽·질병·효과, 직접/저장/계산값 별도. 부분 구성의 미해결 참조와 Save 미검증은 영향 실행 제한. 편집은 Build/Settings.
- HV-FORMATION001~010/TARGET001~008/RANGE003: 양 진영 4열, 클릭/Drag & Drop, 빈 슬롯/개체 ID/동일 클래스 복수, 실제 다열 점유/충돌/경계/행동 영웅, Monster 선택·HP/PROT/Dodge/저항/효과 및 확인된 대기/피격/사망 애니/FX. 샘플 고유 개체/클릭/드래그/다열 충돌 및 단일 fixture 후보 표시. 슬롯 편집 위치·행동 영웅·유효 대상 별도 선택, 합성 몬스터 2종 추가 후보 Dropdown. 실제 MonsterSelector/데이터/규칙 미연동. self/random/multiple/조건부 유형은 표시 계약만, 임의 판정 금지.
- HV-PARTY001: 원본 검증 매칭 시 이름, 불일치 없음, 미확인 별도. 샘플 미확인 고정.
- HV-RESULT001~011: 예상 피해 범위/확률/회복/효과/잔여HP 상태 불변; 단일 명시 실행 검증된 실제 결과(피해, 명중/빗나감, 치명타, HP·스트레스 회복, 효과/저항, 이동·다중·조건부), 임시 BattleInstance만 변경. 입력 fingerprint/revisions/generation, 중복·stale·오류 차단, 계산 성공과 애니/FX 성공 분리. 샘플 예상 상태만 UNVERIFIED, 모든 수치 미확인, 실행 항상 차단. 연속 턴·몬스터 AI·Vector 후속 제외. Battle Reset 독립, 원본/Save/Build/Workspace 불변.

## HV-WF-04 기본 상세 / 파일
REQ-HERO020/090~092/100~102: Basic/Source/Raw/Localization/User Changes/Related 및 FileRef, 실제 DataID/Source/Skin/전투 스킬/Action/Weapon/Armour/Art Resource/관련 파일. Path/가능 Absolute Path/Type/Source/Exists, 내부 RO Viewer·검증 OS 열기. Drop→P02→A13 Workspace Import preview, 충돌 기본 Skip·통지, overwrite 별도 승인, 원본 불변. 샘플은 합성 FileRef, 실제 열기 비활성, Drop 파일 수 감지만(내용/경로 읽지 않음) 및 preview 문구. 실제 읽기/쓰기/registry/Export 없음. 기존 등록 Source copy(UX-07-01)와 외부 Drop 구분.

## HV-WF-05 시각 후보 및 서비스 경계
1920/1280/800 폭 프리셋, UX-05 240/56 sidebar, 48/32 bar 후보. Preview 좌/스킬 우 1.65:1, 우측 최소260px, canvas 높이280px, panel gap12, 좁은 폭 단일열; 배치/범위 양 진영 4→1 / 1→4 표현 후보. 실제 창/DPI/언어/접근성/배율 검증 필요. 실제 디자인 변경 승인 아님.
기존 P02→A06/A09/A11/A13/P03, P03→A12, A06→A04/A08/A07(read)/A12/D03, A12→I07/D03. P02는 A11 불변 사용자 구성 전달, A06→A11 금지. UI 직접 FS/SQLite/Parser/업무 계산 금지. 12개 기존 조회 API 그대로. Source/index/record/build/workspace revision 및 request generation 별도. 샘플은 합성 모델, 실제 서비스 호출/기술 증거 아님.

## 기존 AC 16개 묶음 연결
| 기존 HV-AC | 와이어프레임/계약 |
| --- | --- |
| 001~003 | 기본/확장 버튼 독립 전환 |
| 004 | 유효 선택·설정 유지, 정지, 확장 지연 로드 |
| 005~008 | 정확 Hero/Skin/roster/검색/fallback/default_skin_id |
| 009~011 | Skill/Action/실제 resource/FX 연결 |
| 012~014 | 시간 재생·표시·Bone·Focus |
| 015 | 정적 launch/target 범위·대상 유형 |
| 016~017 | Hover/Click/Pin/ESC·관련 이동 |
| 018~020 | FileRef/RO 열기·Import/Skip |
| 021~022 | BuildSnapshot/Save 참조 |
| 023~024 | 양 진영 4열·고유 개체·점유·Monster |
| 025~026 | 사용 가능/유효 대상/사유 |
| 027 | 파티 원본 규칙 매칭 |
| 028~030 | 예상·실행 결과·검증 게이트 |
| 031 | Battle Reset·원본/Build 불변 |
| 032~034 | 누락·오류·미지원·실행 제한 |
| 035~036 | 언어 변경·stop/release·늦은 응답 |
HV-TECH001~014, TEST-001 PLAN-07-04 그대로. P0 기존 기본/범위/설명, P1 모드·구성·몬스터·Save·배치·파티, P2 검증 전투 결과, 후속 연속 턴/Vector. 모든 실제 AC/TV NOT_RUN 유지; 해당 단계의 제품 완료를 주장하지 않음.

## 산출물과 검증
- [HTML 미리보기](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/60eee38e85f0048d9758cae5794b49bb33881ba9/docs/uiux-lab/hero-viewer.html) · 자체 SVG 도형, 합성 레코드 및 범위, 기본/확장, 시간 기반 mock 재생, 독립 Reset, 설명, 배치, 예상/실행 게이트, 파일 표시. 외부 의존성 없음.
- 순수 모델 39/39 통과: initial basic and backend supplied skin; mode stops retains valid settings; expanded lazy flag; return preserves formation; exact source and backend skin; valid skill retained; invalid skill cleared to available choice; skin retains action skill; no invented action mapping; action independent range; seek clamp; loop wraps; no loop ends; stop returns start but preserves speed; playback reset independent view; view reset independent playback; collision blocked; outside ranks blocked; empty slot insertion; duplicate classes separate instances; multi occupied target once; actor unavailable; unknown token blocks; camp separate; unverified save blocks; invalid target unchanged; valid fixture target; expected no calculation or mutation; execute never allowed; changes invalidate preview; battle reset separate playback skin; hover off; hover off click works; pinned leave remains; escape unpins; late response blocked; hover description independent of selected skill; click detail with hover disabled; escape clears description target. JS 구문 검사 통과. DOM/브라우저/Notion embed/Qt/DPI/스크린리더/실제 Spine·Bone·FX/Save/게임 규칙/파일/서비스/UAT 미실행. 사용자 승인 대기. 실제 A02~A06 별도 검증 상태 변경 없음. 실제 게임 자산 없음. 다음 UX-07-03 영웅 구성. Draft PR #53 유지, main/제품 코드 불변.

## 근거
- [SDD-HERO-001 v1.1](https://app.notion.com/p/42ac68f5db4c8136ae2ac5e04f173926)
- [REQ-HERO-VIEWER-001](https://app.notion.com/p/42ac68f5db4c81e582e3cce7cfaf86bf)
- [FE-HERO-001](https://app.notion.com/p/418c68f5db4c8190b777d2c58e739f6b)
- [API-HERO-001](https://app.notion.com/p/418c68f5db4c81eaa892c43f96bddb39)
- [BE-HERO-001](https://app.notion.com/p/418c68f5db4c816fb83bef27a1c3056d)
- [PLAN-07](https://app.notion.com/p/42ec68f5db4c8182b30bc3cbf1b9e25d)
- [TEST-001](https://app.notion.com/p/418c68f5db4c818c9ab2de5773027a13)
- [UX-06](https://app.notion.com/p/42fc68f5db4c81518b66c9e019e8b1a7)
- [UX-07-01](https://app.notion.com/p/42fc68f5db4c8126ac01f4474c9f6a8a)
