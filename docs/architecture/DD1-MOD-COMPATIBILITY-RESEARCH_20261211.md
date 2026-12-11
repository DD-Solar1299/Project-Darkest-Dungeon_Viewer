# DD1 모드 호환성 독립 연구 — 2026-12-11 KST
상태: RESEARCH_STARTED / FILE_OVERLAP_PILOT_COMPLETE / ENGINE_NOT_RUN. 사용자 결정: 이 대화의 호환성 연구는 BM08 이후 개별 표본 분석 및 본 개발과 독립 병렬 작업. 향후 제품 버전에서 자동화 후보로 사용하되 실제 적용은 승인된 계약/버전 게이트를 따른다.
## 기준 및 책임
- 프로젝트 가이드 https://app.notion.com/p/419c68f5db4c811c8e72da2d4eec454d ; WORK-AREA-001 W39/W40 https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac ; BM master https://app.notion.com/p/42ec68f5db4c818a8a6fc1bd58ad316c.
- V3 AMM 승인 원문 https://app.notion.com/p/42ec68f5db4c81c0b68ffb20c80eee5e : AMM-003 의존성, 004 고급 충돌, 005 게임 동작 호환성, 006 복합 충돌. MA/AMM 모드 관리 소유권과 A05 실효 로드, A06 Save, Workspace/Export 기존 게이트 존중. 신규 REQ/AC/TV/작업 ID 없음. V3 전체 Tasks NO-GO 변경 없음.
- 착수 main 81e21c07e6b7ed2a9e4f441281ff7e138d186443; 독립 branch research/mod-compatibility-20261211, 이 연구 기록만 수정. Main/코드/승인 계약/원본/Save 변경 및 게임 실행 없음.
- BM01/02/03/05/06/07의 고정 분석 자료를 우선 활용. BM04 보류, BM08~11는 새 산출물 인계 후 추가. BM12 특수 표본 별도. 전체 모딩 기법 합성의 기존 순서는 변경하지 않는다.
## 실제 입력과 검증
지정 Drive https://drive.google.com/drive/folders/1z1y9MVktClWiUaJQytnP1RGAwDsIN3zY. 이번에 아래 3개 파일의 실제 다운로드, SHA256 및 ZIP CRC를 확인.
|입력|bytes|SHA256|Drive|
|---|---:|---|---|
|BM02 Review|2151519|bbd5624d24ba4efb419b1ef9ce3924d9b8f4dec1be026597e34dd19c21dcac71|https://drive.google.com/file/d/1UCUbV8yV5uY-l_HgZCljjo7EmFLZ0zjF/view|
|BM05 Review|3189217|1022389687eded87f6e6b993c734c08177ef8cada90ecd4b87a59ae2b8c37e52|https://drive.google.com/file/d/1l4XDQUsxEtyUWGRvho1mS5W-CkLWGcAp/view|
|BM07 reconstructed supplement r1|243234|671ca01a85953faeddcc2b8bcd8c78a4faf5a3ba4b18749b09dcacc98a475df7|https://drive.google.com/file/d/18kiPLxMO5Rs7bYUc2Gkc5nj5xgEjYZxe/view|
BM07 r1 is reconstructed 20261210, not original 178160-byte supplement; no assertion of equivalence or use in the pair scan. BM02/BM05 package manifests 47/47 and 72/72 member SHA256/size pass, ZIP CRC pass. No bundled code executed. Original files not rehashed. BM05 historical DRIFT_DETECTED remains.
## Pilot: BM02 (A) × BM05 (B)
Read analysis/03_File_Inventory.csv in both review archives, filter source=sunward or pbd; 1165 and 5701 unique exact paths. Baseline source=base 18604 and 18630 historical inventories; compare per-path only if both recorded Base hashes are valid and identical. Casefold/NFC path intersection also 29, no within-source normalization collisions in these inventories. Not a certification of current installation or loader behavior.
Classification of 29 common relative paths: 13 both_changed_distinct; 7 B_base_identical_A_changed; 1 A_base_identical_B_changed; 5 identical_bytes; 3 base_path_absent_one_or_both (package metadata/preview). 26 non-package overlaps, of which 21 differ. These are overlap candidates, not proven collisions. Distinct files with same record ID or cross-file references are outside this pilot; 29 is not total conflicts. Package-level files remain separate, not merge targets.
|Path|class|A SHA prefix|B SHA prefix|
|---|---|---|---|
|campaign/quest/number.quest.generation.json|both_changed_distinct|2617896737ce|52f8be0f0573|
|campaign/town/provision/provision.character_background.png|both_changed_distinct|e5b7606e0f96|e284cd6e28fb|
|campaign/town/quest_select/quest_select.background.png|both_changed_distinct|25b1030f4579|e1a575eb508a|
|campaign/town_events/town_events.quest_type_event_guarantees.json|both_changed_distinct|baedcc79f1c5|cccaa1f5bf58|
|colours/base.colours.darkest|A_base_identical_B_changed|7890726aa5b4|7c8455365594|
|modfiles.txt|base_path_absent_one_or_both|1bc627559aa1|d960fa79ecf4|
|monsters/collector/collector_A/collector_A.art.darkest|both_changed_distinct|04c964a47944|559b64c7ebf0|
|monsters/collector/collector_B/collector_B.art.darkest|both_changed_distinct|04c964a47944|06cf051587ae|
|monsters/collector/collector_C/collector_C.art.darkest|both_changed_distinct|04c964a47944|559b64c7ebf0|
|monsters/maggot/maggot_A/maggot_A.art.darkest|B_base_identical_A_changed|5405702a756c|77e2b00ae257|
|monsters/maggot/maggot_B/maggot_B.art.darkest|B_base_identical_A_changed|c0865b0d928b|77e2b00ae257|
|monsters/maggot/maggot_C/maggot_C.art.darkest|B_base_identical_A_changed|192c64f26024|77e2b00ae257|
|monsters/shambler/shambler_A/shambler_A.art.darkest|both_changed_distinct|941869bf6c48|bca8d190439a|
|monsters/shambler/shambler_B/shambler_B.art.darkest|both_changed_distinct|941869bf6c48|437be6230911|
|monsters/shambler/shambler_C/shambler_C.art.darkest|both_changed_distinct|941869bf6c48|437be6230911|
|monsters/skeleton_common/skeleton_common_A/skeleton_common_A.art.darkest|both_changed_distinct|296ec6056b6d|af3b934813d3|
|monsters/skeleton_common/skeleton_common_B/skeleton_common_B.art.darkest|both_changed_distinct|9d7ca5b389f9|af3b934813d3|
|monsters/skeleton_common/skeleton_common_C/skeleton_common_C.art.darkest|both_changed_distinct|f4acd86046e4|d286cfc5f337|
|monsters/spider_spitter/spider_spitter_A/spider_spitter_A.art.darkest|B_base_identical_A_changed|7defdcc19dd6|9a8e9bc478fb|
|monsters/spider_spitter/spider_spitter_B/spider_spitter_B.art.darkest|B_base_identical_A_changed|3313f79de194|9a8e9bc478fb|
|monsters/spider_spitter/spider_spitter_C/spider_spitter_C.art.darkest|B_base_identical_A_changed|862b54543994|9a8e9bc478fb|
|overlays/poptext_health_damage_block.png|identical_bytes|7cecdbdbd31d|7cecdbdbd31d|
|overlays/poptext_health_damage_block_onset.png|identical_bytes|6d9bbb1aedf4|6d9bbb1aedf4|
|overlays/tray_health_damage_block.png|identical_bytes|8870ff8ecf8f|8870ff8ecf8f|
|preview_icon.png|base_path_absent_one_or_both|34fabc8116a9|432fb1216f9f|
|project.xml|base_path_absent_one_or_both|e8ac3dfd3b32|6ebbb5176bf8|
|scripts/raid_settings.json|B_base_identical_A_changed|c5e5a49741bd|38f55f33daff|
|shared/tutorial_popup/tutorial_popup.health_damage_block.png|identical_bytes|4cbd1d8bdf50|4cbd1d8bdf50|
|shared/tutorial_popup/tutorial_popup.stealth.png|identical_bytes|31dd096ba75d|31dd096ba75d|
Full hashes are in the pinned input CSVs. No claim of registered/active file, effective override winner, lost functionality or runtime. Even identical bytes may have duplicate registration or differing dependencies. Same-Base comparisons do not establish global Base equality.
## Research sequence and automation candidates (not approved implementation)
1. Pin each source version, DLC/difficulty/build scope, enabled profile/ordered mods when available, archive/member hashes, parser and rule versions. Preserve provenance and exclusions. Reuse current indexes; six completed specimens yield 15 unordered pair scopes, each can require both orders; multi-mod profiles separate. Missing source blocks only affected analysis.
2. Index file paths, namespace-qualified record keys, field/value/types/order/pointers, typed references, resource groups, package manifest/registration. Compute path overlap, record collisions across files, missing/ambiguous refs, dependency cycles, conditional and global rule interactions. Do not interpret lexical Unknown as broken ref.
3. Compare Base/A/B at typed field or array semantic keys. Distinguish identical, one-sided, disjoint candidate, same-field disagreement, delete/edit, ordered list change, opaque binary, unknown schema. Never generic deep merge/ID rename; reference closure, external hardcoded IDs, array order, DLC and active provider must be verified. Maintain source contributions and rejected alternatives.
4. Loader rule evidence per family: append/replace/merge/first-last/unknown, scope and build, verify using isolated synthetic fixtures under existing A05 constraints. Check package visibility and effective graph separately. No actual applied winner before observation.
5. Patch proposals only: base/donor intent and policy, before/after, rationale, exact input hash preconditions, output plan, affected relations, unresolved choices, rollback. Default dry-run, human approval, Workspace Copy only; no source/Save overwrite, no automatic export. Prefer feature-selective coexistence over arbitrary global balance averaging.
6. Validate schema, refs, assets, dependency/order, then isolated runtime (boot/new disposable profile, dungeon generation, combat, progression, save/reload only under approved A06 scope). Compare standalone A, B, A+B orders, patch + A+B. Scope evidence by build/DLC/mod version; no overall compatible from partial test. Rights OPEN.
7. Future automation: deterministic candidate detection and incremental invalidation by hash; rules tagged evidence/approval/revision. Only verified rule families become automatic proposals. Safe cases still preview; ambiguous cases manual, unsupported blocked. Automated patch write/export requires existing authorization and safety gates, never automatic installation or Save mutation. Regression fixtures and expected/actual separate.
8. Machine-readable evidence schema candidate: input_manifest, overlap_candidates, semantic_diff, relation_impact, loader_rule_evidence, resolution_proposals, validation_matrix, run_manifest (versions/hash/coverage/limitations). Reuse existing schemas when available; no new product DB/ID. Stable fingerprint of source identities+record+field+rule version; separate assessment and runtime states; re-open when any input changes.
## Storage / next
Research text and technical evidence retained in isolated GitHub branch; Notion BM owner and W39/W40 coordination to be linked. User-designated Drive is primary file archive; existing Drive originals unchanged. This turn verified input retrieval, not new Drive artifact upload. No redistribution of game/mod assets. Next: all six existing BM Review inventory pair scan, then selected semantic comparison of quest generation, event guarantees, raid settings and monster art; verify full projection sufficiency and only fetch Full archives as needed. BM08 individual analysis proceeds independently.

## 2026-12-11 — 사용자 목표 정정 및 연구 범위 구체화
사용자 명시: 이 연구의 최종 목표는 ChatGPT 대화 자동화가 아니라 DD1 Data Viewer & Mod Tool 제품에서 서로 다른 오버홀/모드를 실제로 함께 사용 가능한 환경으로 구성하는 것. 프로그램이 파일/문서 분석, 데이터 관계·의미 일관성 연결, 시스템 및 테마 통일을 자동화하고 필요시 외부 AI를 MCP로 활용. 내부 AI 모델/Provider/API 채팅/Orchestrator 탑재는 용량·구현 복잡성 때문에 현재 제외. 기존 MCP-C01/C03/C10/C11 및 원본 보호 유지. 기존 연구 29개 경로 후보 결과와 증거 수준 불변.
- 원본 기준: 동일 빌드/활성 DLC/난이도/스코프의 Base 데이터+확인된 게임 규칙을 읽기 전용 비교 기준으로 삼음. 소스 코드/엔진 바이너리 수정은 범위 밖. Base는 의도와 변경의 공통 비교 기준이지 강제 밸런스 기준이 아님. 목표 테마/기준 모드/유지 기능은 사용자 정책으로 명시. 모드가 없다는 이유로 삭제 판정하지 않고 실제 등록·우선권 및 제거 선언을 확인. 공통 Base hash 불일치/형식·로더 불명은 해당 경로만 차단.
- 4단계 통합 연구: (1) 구조/등록/실효 로드 및 의존성 (2) 기능·상태·조건·연쇄 참조의 의미 보존과 일관성 (3) 전투/경제/진행 수치 및 공유 시스템 규칙의 통합 정책 (4) 문서·로컬라이제이션·세계관·대사·시각/오디오 테마 정합성. 문서 주장은 원본 정의/관측/사용자 선택과 분리; 텍스트 의미 유사만으로 참조/충돌/신규 연결 확정 금지. 권리 불명 리소스 복제 및 임의 생성 금지.
- 자동화 정의: 프로그램 내부 결정론적 파서/인덱스/비교·관계 추적·검증된 변환 규칙/템플릿/일관성 검사·미리보기·재검사. 규칙의 적용 조건, 반례, 검증 수준, 변경안과 롤백 보존. 모드별 특성 및 콘텐츠 보존을 기본 목표로 하되 사용자가 제외/기준/충돌 해결을 결정. 다중 모드 조합에서 새로운 상호작용 검증 필요. 테마의 정성적 판단·모호한 문서·수치 의도는 사용자 또는 선택적 외부 AI 제안, 자동 승인 금지.
- 책임 재사용: V3-AMM-003~009,011~013,016,019~024 및 MA(구조·변경점), DRE(관계), BA/CS(밸런스/전투), V4-THM-001~012(설정/테마/일관성)와 기존 ModCreation/Workspace/Validation/Export; SDD-MCP-001 외부 AI 주도, UI/MCP 공통 Backend Service, MCP OFF 또는 실패해도 독립 작동. 일반 기능 자체의 자동화와 무인 예약 실행을 구별. 외부 AI 연결 시 승인된 데이터 범위·기존 권한 및 변경/Export 승인만 허용. 새로운 서비스/DB/REQ/AC/TV나 실제 제품 버전 배정 승인 아님.
- 성공 기준(연구 후보): 선택된 각 모드의 유지 기능과 제외 사항 명시, 근거 연결 및 누락/모호한 관계 표시, 통합 전후의 규칙/테마/수치 변화 보고, 실효 로드와 실제 기능 보존 및 게임 진행/회귀 확인, 새 게임/기존 Save 호환 구별, 버전 변화시 stale. 단순 파일 중복 제거/부팅 성공/정적 PASS를 전체 호환으로 판정하지 않는다. A05/A06 및 RIGHTS 게이트 불변.
- 연구 순서 수정: 기존 15쌍 경로 비교를 출발점으로 ID/필드/참조 + 각 모드의 기능 목록/공유 시스템 및 문서 근거 맵을 함께 구축. 대표 기능 보존 시나리오와 테마 목표를 먼저 정의하고 합성 fixture→실제 자료의 후보 생성→격리 런타임 시험. 이후 통합 정책/검증 규칙의 재사용 가능성 판정 및 AMM/THM 소유자 인계. BM08 이후 개별 분석 독립. 현재 본 작업은 연구이며 코드·요구사항·버전·원본/Save·실게임 적용 변경 없음.
- 근거: https://app.notion.com/p/42ec68f5db4c81c0b68ffb20c80eee5e (AMM), https://app.notion.com/p/42ec68f5db4c814e879ecf762cb9de48 (THM R002), https://app.notion.com/p/42ac68f5db4c819f9672dd39f814921d (MCP).

## 2026-12-11 — DLL 연구 분류 및 버전 경계 사용자 채택
사용자 결정: DLL 분석 기능은 V4로 앞당기고 실제 DLL 수정·엔진 확장은 V5에 유지한다. DLL 및 게임 엔진 연구는 모드 호환성 및 통합 연구의 하위 자산으로 편입한다. 기존 G14 연구 원문과 ENG 계약 재사용, 별도 연구 DB/작업 ID/중복 엔진 없음. V3는 기존 MA/AMM 파일 인벤토리·해시·확인 가능한 의존성/미지원 표시만 유지하며 전문 DLL 분석 추가로 Beta 출시를 차단하지 않는다.
- V4 읽기 전용 분석: PE 헤더/아키텍처, import/export, 의존 라이브러리, 문자열·메타데이터, 동일 빌드 원본 대비 바이너리 변경, 확인 가능한 함수/호출 및 게임 데이터 관계, 엔진 의존·충돌 후보와 근거/미확인 표시. 심화 분석은 권리/기술 조건 및 외부 도구 결과 수입 후보; 실제 동작 확정이나 전문 디컴파일러 자체 구현 필수 아님. 미확인 DLL 의존 기능은 자동 통합 및 필수 게임용 출력 차단; 독립 데이터 범위는 기존 승인 계약 내 계속.
- V5: DLL 수정·hook/ABI/실제 런타임·엔진 확장 및 엔진 수준 호환성 해결은 기존 ENG/G14와 별도 실행·권리·안전 승인 유지. V4 정적 분석 PASS가 V5 실제 동작 PASS로 승계되지 않는다. V6 외부 I/O 경계 불변. 원본 4종 및 Save RO; V4 DLL 실행/주입/패치/설치/배포 미승인. 도구 채택 및 의존성 라이선스 미검증.
- 자산 분류: 기존 BM/GR/MOD-SPEC 및 DLL/게임 엔진 연구의 증거·버전/해시·도구/라이선스·지원 한계 연결. G14 정본 https://app.notion.com/p/42ec68f5db4c81cf9021f3b407ac131d ; ENG https://app.notion.com/p/42ec68f5db4c818c83e6ef20a859470a ; DA https://app.notion.com/p/432c68f5db4c81a6b6bed75cde30a2f9 . 연구 병행, Beta 이후 제품 구현. 사용자 채택은 버전 방향 및 자산 분류; 정식 REQ/AC/TV Revision, 통합 Inventory 및 상세 Plan 동기화는 기존 V4/V5 담당과 충돌 확인 후 별도 완료 판단. 제품 구현/실게임 시험 없음.

## 2026-12-11 — 연구 내용 통합 및 단계별 DLL 배치 확정 방향 (사용자 정정)
직전 '하위 자산/영역' 표현을 정정한다. 별도 DLL 폴더나 독립 호환성 연구 단위를 추가하지 않고 동일 모드의 파일·레코드·기능·관계·충돌·통합 정책·검증 증거에 DLL/엔진 근거를 직접 통합한다. 기존 G14/ENG 원문은 참조하고 중복 저장/재분석하지 않는다.
- 공통 인벤토리: DLL 경로·해시·PE architecture·import/export·라이브러리 의존성·출처/빌드/권리·분석 상태를 기존 파일/기능 증거에 연결. V3에서 기존 파일 식별/해시와 제한적인 읽기 전용 PE 헤더 및 import/export/라이브러리 의존 분석을 추천 배치대로 수용하되 Beta 출시 필수 조건으로 확대하지 않는다. 부담/미검증 시 V4 이관, 미지원은 Unknown.
- V4: 동일 빌드 원본 대비 DLL 비교, DLL과 게임 데이터 관계, 함수·호출 구조 조건부 정적 분석(외부 도구 결과 활용 우선), 기능별 엔진 의존성·충돌 후보를 기존 모드 통합 매트릭스에 연결. 런타임 동등성/실제 충돌 확정 금지. 미확인 의존 기능 자동 병합 차단, 독립 데이터는 승인된 범위 내 처리.
- V5: DLL 간 엔진 기능 충돌 해결 연구, 실제 런타임 관측, DLL 수정 및 엔진 확장. 기존 ENG/G14와 권리/실행/안전 승인 유지. V1~V2 범위 및 V6 경계 불변.
- 동일 Source/Revision/hash/기능 ID 기준으로 데이터와 바이너리 근거를 결합하고 변경 영향·패치 후보·검증 시나리오에 함께 전달. G14 자료의 분석 가능성과 실제 동작 증거는 별개. 기존 DA 연구 최신판/제품 채택판 구분. 사용자 배치 방향 채택, 정식 REQ/AC/TV·로드맵·Plan 개정 및 제품 시험은 별도 미완; 새 ID/DB/제품 코드/원본 변경 없음.

## 2026-12-11 — 사용자 승인 배치 및 요구사항 개정 인계
사용자 요청 「그래 반영하고 개발자산 통합에 전달할 대화문」. 버전 배치와 기능 범위 승인. 기존 REQ/AC/TV ID와 우선순위를 보존하고 중복 기능을 새로 만들지 않는다. 아래는 개정 작업의 범위 계약이며 개별 Revision 동기화/실제 구현 승인과 구분한다.
| 소유 계약 | 개정 범위 | 수락·검증 조건 |
| --- | --- | --- |
| V3-MA-001/008/009, AMM-003~006 | 기존 인벤토리/의존/충돌 결과에 읽기 전용 PE/아키텍처/import/export/라이브러리 의존 후보 연결. Beta 필수 조건 아님, 부담/미검증 시 V4 이관 | 지원/미지원/파싱 실패/미확인 구분, DLL 실행 없음, 실제 의존·충돌 단정 금지 |
| V4-THM-001/AC01 | 복수 모드 통합 목표, 기준 환경, 유지/제외/조정 기능, 사용자 통합 정책 | 선택·출처·revision 추적, 계획만으로 원본/Workspace 변경 없음 |
| V4-THM-004/AC04 | R002 계승, 검증된 형식/규칙에 따른 다중 변경점 병합 미리보기, 기존 Creator/BAA 전달. 미확인 충돌 수동 검토 | 동일/독립 변경과 경쟁/순서/미지원 구분, 승인 전 쓰기 금지, 결과/근거 추적 |
| V4-THM-009/AC09 및 COM-008 | 기존 MA/AMM/DRE/GSE 근거 소비, 동일 빌드 DLL 비교·데이터 관계·조건부 함수/호출 정적 분석. 외부 분석 결과 우선, 엔진 의존 표시 | 권리/환경/해시/분석 한계, 실제 동작과 정적 추론 구분; 엔진 의존 미확인 필수 기능 차단 |
| V4-THM-011/AC11 | 보존 대상 기능 단위 통합 검증·재검증, R002 상태 및 revision 계승 | 정적/합성/실게임/출력 상태 분리, 보존 실패/미검증/제외 명시 |
| V4-THM-012/AC12 | 기존 Workspace/Validation/Export로 통합 호환 패치 후보 연결 | 승인·권리·필수 검증, 원본/Save RO, 명시 Export 유지 |
| V5-ENG-001~005/AC001~005 | V3/V4 정적 근거 재사용; DLL 간 엔진 기능 충돌 및 런타임 관측/수정/확장 연구 유지 | G14/RIGHTS/실행 승인 유지, 실제 빌드/조합별 시험 전 지원 확정 금지 |
THM-002/003/005~008/010, SYS/ECO/DUN/STY, V3 MA/AMM/DRE/BAA/BA/CS/MTL 및 기존 Creator/Validation은 기존 범위 재사용. MCP 선택, 자체 AI 내장 제외(이 통합 기능 범위). V4 제품 목표 Content, System & Mod Integration; Beta 완료 후 구현, 연구 선행 병행. V3 기존 승인 기능 축소 없음. V5 실제 엔진 지원 미확정. V1/V2/V6 불변. 기존 V4/V5 병렬 요구사항 작업의 동일 경로·Revision 충돌을 피하기 위해 본 변경분을 담당자에게 인계한다. Main에서 기존 Master Inventory 경로 조회 404; 역사 고정본 29a63042470743e4c39cd681f4f7978046716c7c 조회 가능. 최신 담당 브랜치 확인·통합 Inventory/Change Set/AC/TV 추적 동기화 전 정식 개정 종료 선언 금지. 제품 시험 NOT_RUN.

## 2026-12-11 — 1차 다중 모드 파일 비교 완료 (21쌍)
기존 BM01/02/03/05/06/07 Review와 BM08 Full(별도 파서/원본 미포함) 실제 7 ZIP 다운로드. 전체 CRC 정상, 내부 manifest 442/442 크기/SHA256 일치. 원본 게임·모드 바이트/현행 설치 재해시 없음. BM01 previous6399, BM06 GRLAB 제외. 모드 행 16886, 정규화(NFC, slash, casefold) 중복키0. BM05 mod hash 미확인6은 공통 경로에 없음. 기존 Base 인벤토리 행/해시 불일치·제외 상태 유지; BM08 Base 없음. 파일 해시가 같아도 등록/실효 동작을 확정하지 않는다.
[Drive 연구 산출물 r1](https://drive.google.com/file/d/1B0wCN947ZPcHxSQvE9ypUH9ksdSAwDHm/view) ZIP 60070 bytes SHA256 620d919b5940a403c51cbcaefae2142fdbec1ee592a0b22b8c929aa26663dbf1; 로컬 CRC/내부 manifest 검증 및 Drive metadata 크기/해시/parent 일치. 원본 리소스 없음. Input Manifest, Pair Summary, Path Overlap Candidates(705행 full SHA), Binary Evidence(6행), Artifact Manifest, README.
| 조합 | 공통 경로 | 양쪽 변경 | 동일 | 한쪽 변경 | Base 부족/부재 | 패키지 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| BM01×02 |13|5|1|1|4|2|
| BM01×03 |19|2|6|0|9|2|
| BM01×05 |241|155|10|22|52|2|
| BM01×06 |9|1|0|0|6|2|
| BM01×07 |22|9|6|5|0|2|
| BM01×08 |4|0|0|0|2|2|
| BM02×03 |14|0|10|0|1|3|
| BM02×05 |29|13|5|8|0|3|
| BM02×06 |5|1|0|0|1|3|
| BM02×07 |10|4|0|1|2|3|
| BM02×08 |6|0|0|0|3|3|
| BM03×05 |10|4|3|0|0|3|
| BM03×06 |4|0|0|0|1|3|
| BM03×07 |10|2|2|1|2|3|
| BM03×08 |4|0|0|0|1|3|
| BM05×06 |272|6|177|5|81|3|
| BM05×07 |14|3|0|1|7|3|
| BM05×08 |5|0|0|0|2|3|
| BM06×07 |4|0|0|0|1|3|
| BM06×08 |5|0|0|0|2|3|
| BM07×08 |5|0|0|0|2|3|
| 총 |705|205|220|44|179|57|
고유 경로563; Base 부족/부재179=역사 Base 경로 부재167+BM08 Base 미확보12. 패키지57은 modfiles.txt/project.xml/preview_icon.png 명시 제외(다른 비게임 파일/실제 등록 미확인). 비교 순서는 패키지→유효 mod hash→동일 hash→BM08 Base 미확보→Base 경로/유효 해시/동일 해시 조건→한쪽 또는 양쪽 변경. 205건의 폴더별 관측 monsters87/campaign46/dungeons34/heroes27/fx4/shared3/audio1/colours1/curios1/raid1. BM02×05 기존 29건 분류 재현(패키지3 분리). 실제 충돌/로드/게임 검증 NOT_RUN.
### 통합 연구 우선 사례
- campaign/quest/number.quest.generation.json: BM01/02/05/06/08 5개 상이 해시(79977d7707ee/2617896737ce/52f8be0f0573/195197f478bb/fd82f6b707f5). BM08 M07 관측 generation [5,9,11,12,14,15,17,20]; BM02 Review document-level Modified와 generation 필드만 확인, 다른 모드의 정확 배열 미확보. 배열 합치기/최댓값 자동 선택 금지. 주차/인덱스/게임 규칙·진행 영향 및 A05 실효 로드 검증 후 정책 후보.
- campaign/town_events/town_events.quest_type_event_guarantees.json: BM01/02/05/07 4 상이 해시. BM08 M07 보고서 10개 selector 선언은 해당 파일 동일 경로 제공자로 단정하지 않음. 지역/퀘스트/이벤트 해금 기능 보존과 관계 추적 우선. BM08 M01/02 질병 진화·치료, M05/06 지역 및 7 plot chain, M11 보급/경제 연결을 기능 단위 시험 후보로 사용. 실제 의미/런타임 미확정.
- campaign/town/quest_select/quest_select.background.png: BM01/02/05/07/08 5 상이 해시. 단일 슬롯/실효 승자 미확인; 테마 정책 선택 및 표시 확인, 이미지 자동 합성 금지.
- DLL/엔진 근거는 동일 분석에 포함: BM01 localization/SDL2.dll, fmod.dll, fmodstudio.dll, glew32.dll, steam_api.dll 및 localization.exe 총6개, 기존 inventory PE partial/실행 금지. Base 동일 경로 없음. 경로/명칭상 번역 도구 관련 후보일 뿐 엔진 확장 여부 UNKNOWN; 나머지 6개 표본 inventory에서 .dll/.exe/.so/.asi/.dylib 0, 다른 형태 엔진 의존 배제 불가. 원시 바이너리 미확보, PE 상세 재검사/함수/호출/실행 없음; G14-05 별도 BLOCKED_INPUT 유지.
### 다음 및 인계
완료=7개 역사 inventory 21쌍 파일 경로 후보 비교, 기록/보존. 미완=전체 typed ID/필드/참조/기능·테마/문서 의미 및 패키지 등록·실효 로드, 실제 병합/게임/Save 호환. BM08 정적 분석 제한 유지, BM04 보류/BM09~12 후속 인계. 다음 작업은 위 quest generation / event guarantees 원본·모드별 전체 값 및 관련 지역/plot/loot/이벤트 관계 근거 확보 후 필드 비교 및 합성 정책 시험, 필요시 Full ZIP 선택 조회. 기존 MA/AMM/THM/ENG/G14 계약 및 A05/A06/RIGHTS 유지; 새 ID/요구사항/main/제품 코드/원본/Save 변경 없음.

## 2026-12-11 — r2 퀘스트 생성·이벤트 보장 필드 비교 및 병합 정책 연구
### 개발 자산 재사용 및 입력
DA-01~08 현행(DA-03 공통 자산 소비, DA-06 연구/채택 Revision 분리, DA-07 인계) 및 GR https://app.notion.com/p/42fc68f5db4c81ec9a5fc73288685fb1, MOD-SPEC https://app.notion.com/p/430c68f5db4c814daceec23df4348b12, BM 연구 및 r1을 재조회. 기존 GR-10/11 및 MC-11-02(event action/Buff reference), MC-12-01/02/03(경로/manifest/strict JSON) 소비; 새 제품 규칙 승인 아님. Drive GR archive https://drive.google.com/file/d/1gw32YjOMUKzTcg-rbk3BJfor2nPlLl8o/view SHA256 a27141bc81fe5e4666ef40292b3035848056adae0cf22d3f31ae18c0ab170ad6, nested GR-01_12_Dictionary_v1.0.zip: campaign_values_unified.csv 32 target scalar rows and source_manifest.csv. GR historical campaign.zip relative member paths quest/... and town_events/... matched BM01/02/05/06/07 Base campaign/... inventory exact SHA256:
- number.quest.generation.json 555cadc19a7de37b75a21938e60f9eea748287a8031194782effda507507f304.
- town_events.quest_type_event_guarantees.json a1b837aa9101c765f2f5d39ebfe207b43d53d00998150f67c3a51aed0332467b.
BM02 Full SHA 5a9c1f3ca424b20d9612fa7c44249902a39fa7f9d716f21b9192ca6c435c1b5b; BM05 Full ddb767ee2a9aded8e1e6f9dbf3a41797d5ba692961be800a2510dcdab86c7505; BM06 Full d2c1cb860c83b27dac606af41e51f99d2ae4238cbffa0f18a8acc481d16299e6; BM07 Full 5a113e564e4cce9af150fc2d7743eae79282f39bc75e1bf6e48102af45f2ecee; BM08 Full 03f4bc0e0fa14f4e5884b05386f4f416d2305fdcd4de7ebe040b21b0d63be26f; BM01 Review f6352a3a9dd4e23dee51e47d359ff7244cf5d3d49c538a523d802e054259b240. Actual archive SHA rechecked, selected projections read. BM01 Full 303947297 bytes connector 413 (>268435456 limit); only inventory changed hashes, no scalar values. BM08 historical Base not included; compare observation only. Same-name DLC Crimson Court file SHA 4b5078fca4659146f0cb31650fd5f6f4ff61be0c3e2885b341fca26039f85767 distinct, do not mix. Raw current installation not rehashed.
### Quest count array: exact field projection
/generation/number/number_of_quests_per_town_visit_table (8 values, positional semantics unverified). BM02/05/06 analysis/json_scalar_index.jsonl and BM08 30_Technical_Field_Evidence.jsonl. Base [2,6,8,9,10,11,12,13]; BM02 [2,8,10,11,13,14,15,16]; BM05 [5,8,10,14,16,18,20,22]; BM06 [50,50,50,50,50,50,50,50]; BM08 [5,9,11,12,14,15,17,20]. BM02/05/06 same historical Base; different full arrays. Positional slots 0..7 not assumed literal week or max quest count. Actual loader/DLC priority, index boundaries, UI capacity, generated regions/type availability/plot, reward/loot, save progression not tested. No concatenation, max, sum, average or per-index auto-combination. Single distinct changed whole array with proven matching baseline yields preview only, multiple competing arrays POLICY_REQUIRED. Even disjoint changes require policy until slot semantics proven; invalid/unknown base or type/length blocks. BM08 comparison baseline blocked. BM01 unknown values.
### Event guarantees: exact selectors and relationships
Field /quest_type_event_guarantees; observed records dungeon_type, quest_type, event_id. Candidate key (dungeon_type,quest_type), unique in extracted Base/BM02/BM05/BM07, not verified engine uniqueness or order. Counts Base 8; BM02 10 (8 same,2 add); BM05 23 (4 changed,4 original keys absent,19 new); BM07 16 (8 same,8 new). No missing key means deletion. BM02/07 common 10 identical, union16, no competing event values; BM02/05 common4 all different, union29; BM05/07 common4 all different, union35. For known 3 providers: 4 competing selector values, 4 original keys absent from PBD, 27 non-Base distinct keys. Base/BM02/BM07 gather selectors vs BM05:
| region | Base / BM02 / BM07 event_id | BM05 event_id |
| --- | --- | --- |
| cove | upgrade_tag_free_weapon | nomad_wagon_trinket_discount |
| crypts | free_abbey | idle_stress_heal_buff_strong |
| warrens | provision_supply_free | provision_supply_discount |
| weald | free_sanitarium | free_disease |
Base/BM02/BM07 inventory_activate for these four regions link respective embark_party_buff_{region}_buff. PBD original four inventory_activate selectors absent and adds 12 distinct inventory_activate suffix selectors (cove11/12/13, crypts2/3/4, warrens8/9/10, weald5/6/7) linking respective same event IDs; plus crypts/tut_explore→provision_supply_free_tutorial, weald/old_road_explore→provision_supply_free_oldroad and five kill_boss selectors crypts/weald/warrens/cove/town→discount_all_activities. Do not infer aliases or blindly restore obsolete selectors. BM02 adds ship/inventory_activate_ship_quest→embark_party_buff_ship_resist and ship/gather_ship_quest→talisman_harvest. BM07 retains these plus vmt_mine/vmt_gather→vmt_thwarted_plan, vmt_sewer/explore→vmt_seized_provision, farm/gather_farm_quest→provision_supply_discount, farm/activate_sigil→shard_harvest, mountain/gather_mountain_quest→free_sanitarium, mountain/inventory_activate_mountain_quest→embark_party_buff_mountain_buff.
BM02/05 target package registration rows size_match for both files; BM07 event registered size2538 matches. Neither confirms loader. json_duplicate_keys target hits0 in three archives (not complete engine validation). Existing 08_Data_Relations lexical evidence: BM02 30/30 field targets Referenced (plus 2 path-derived rows); BM05 68/69 Referenced, 1 Unknown town dungeon; 46 multi-candidate field references (22 dungeon+15 event+9 quest); BM07 33/48 Referenced, 15 Unknown (ship6, farm4, mountain5), one multi candidate event. These are lexical, not effective references. BM08 independent 30/31 evidence: two mountain quest selectors and local mountain generated_dungeons target, event embark_party_buff_mountain_buff→mountain buff declarations; cross-source effective profile still unverified. No assumption that BM07 requires/contains actual donor dependency; confirm registration and active provider. PBD and Vermintide farm/gather event ID overlap needs event definition/action verification separately from same selector. Reuse MC-11-02 and typed graph; no orphan dummy records.
### Research prototype and actual test
Local research archive DD1_Mod_Compatibility_Quest_Event_Research_20261211_r2.zip 12701 bytes SHA256 3a49bf5d9d0a9187bd2c408bf760a5b1d38b4cf4d32cb24921c57ad335346dca. ZIP CRC and internal artifact manifest SHA verified. Includes Python in-memory preview, source field projections with source hashes, actual comparison + relation evidence, 21 tests and README; no game assets/patch. Local output only; Drive upload not verified this turn. Research-only, not product code or game validation.
Algorithm: array_preview validates historical baseline, equal nonempty array lengths, nonnegative strict integer (bool rejected); zero changes UNCHANGED, one distinct changed whole array SINGLE_POLICY_PREVIEW, multiple POLICY_REQUIRED; no output file. event_preview validates exactly three fields nonempty strings, rejects duplicate selector (preserve original), uses composite key for candidate comparison; tracks per-provider supplied event, changed Base, absent Base and additional keys. Distinct event values conflict; missing Base and edits review; pure additive or identical observations candidate only. export_allowed=false, runtime NOT_RUN. No priority/order or automatic deletion. Cases executed 21/21 PASS (9 arrays: actual 02/05/06 conflict, 08 base blocked, one changed, identical changed, disjoint still policy, length, bool, negative, unchanged; 12 events: actual 02/07 additive, eight added, actual 02/05/07 four conflicts, four absent, 27 additions, review, export false, duplicate, unknown field, missing field, unknown base, source first8 equality). Actual input projections and synthetic fixtures, not product AC/TV, no game output.
### Next / gates
BM01 exact two raw JSON or hash-pinned scalar projections via existing Codex evidence extraction, without full ZIP transfer. Resolve BM05 town and BM07 ship/farm/mountain declarations in effective profile via typed dungeon→quest type→event→action/buff/loot relations, then compare quest generation/type/plot and unlock chain. Confirm A05 loader rules for these exact families, A06 new/existing Save and RIGHTS under approved isolated test. Only candidate rules can be DA-03/06/07 reusable; not product adopted. V3/4/5 approved placement unchanged. DLL evidence unchanged; no DLL needed for these observed JSON fields proven. Main/product code/approved REQ/AC/TV/original files/Save unchanged. 

## 2026-12-11 09:29 KST 이후 — r3 지역·퀘스트·이벤트·효과·보상 연쇄 관계 및 통합 규칙
### 재사용 및 자료 보존
사용자 요청: 산출물은 생성 시 지정 Drive https://drive.google.com/drive/folders/1z1y9MVktClWiUaJQytnP1RGAwDsIN3zY 자동 저장, 크기/SHA256/parent 확인, GitHub/Notion 근거 연결. 실패 시 로컬·해시·미저장 사유 기록. 별도 예약/무인 실행 요청 아님. r2 기존 미저장 보완: [Drive r2](https://drive.google.com/file/d/1b6oyu2EwfyrIWzIYtnpsjvxd9lpmdhTu/view), 12701 bytes, SHA256 3a49bf5d9d0a9187bd2c408bf760a5b1d38b4cf4d32cb24921c57ad335346dca 일치 및 parent 확인.
[Drive r3](https://drive.google.com/file/d/1778tv7LwlcW_vi8lKz5R2O7j2foa10T4/view), DD1_Mod_Compatibility_Campaign_Chain_Research_20261211_r3.zip 51665 bytes SHA256 21d50a12fb44ad1575a65f6ee2b15b364acf72a88efa45d41bd2c6382d999142. 실제 로컬 ZIP CRC 및 artifact manifest15/15, Drive metadata 크기/해시/parent 일치. 업로드 후 ZIP 전체 재다운로드는 미실시. 원본 게임 리소스 제외.
DA-03/06/07, GR-03/04/09/10/11 relationship_guide, 기존 MOD-SPEC 및 r2 활용. BM02/05/07/08 Full, GR, r2 실제 archive SHA 재확인(위 r2 기록과 동일); 신규 BM10 Full SHA256 43aee641233acac262c602dfbf0ee8739aca8386c1c901165ed8946e31e08f0f, Drive [원본 연구 산출물](https://drive.google.com/file/d/1eOim3mhKHoJA2_TCVWMQth9zn-DJCym2/view), [BM10 고정 기록](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/908af65b12ed08eb0964fa7621dc1b724df85215/docs/architecture/BM10-Farmstead-Plus-20261211-Evidence_Integration.md). BM09 partial 및 BM04/11/12 별도 유지. BM01 Full 용량 제한 잔여.
### 실제 범위와 후보 판정
BM02/07/08/10 전체 해당 plot 투영 36(5/16/7/8), 명시 선행18(스코프 내 cycle0), 일반 생성 해금5, 생성 quest type 관측424(49/58/57/260), 비기본 지역 event guarantee19(2/8/2/7), 관련 event 정의18(BM05 비교 포함), 고정 보상 아이템 선언97. GR 역사 Base 후보 및 BM05 비교는 다른 출처/Revision으로 유지. 391개 선택 relation 관측: LOCAL_CANDIDATE254, LOCAL_MULTIPLE14, CROSS_SOURCE_CANDIDATE99, HISTORICAL_CANDIDATE23, UNRESOLVED_IN_SCOPE1. 상태는 local 우선 분류이며 모든 후보 목록 별도 보존; 실효 winner/지원 아님. 원본 파일 hash/pointer 증거 391/391. 파일 인벤토리에서 지역 파일 stem 보완(기존 parser family 차이), 동일 ID의 reward occurrence를 정의로 오판하지 않도록 최상위 namespace/path 제한. item type·지역·난이도·순서·DLC 문맥의 최종 검증 잔여. 동일 kill_boss의 local multiple14는 실제 충돌 확정 아님. BM02 ship.quest.types.json /types/1/goal_lists/0/goals/0/0 kill_lions 미확인; plot_lions의 명시 goal kill_mushfloor 별도 관측. 자동 alias/수리 금지. 전체 게임/전체 모드 참조 해결률 아님.
### 기능 연쇄 사례
- Ship: ship_initiation minimum_week6/base_chance0 -> plot_tutorial_ship -> plot_catfish1(정확한 일반 생성 gate) -> plot_lions -> plot_samurai -> plot_bozu1, 명시 선행4. catfish1 완료 event talisman_harvest 및 gather_ship_quest 보장 동일 event, bonus_currency koban25, estate/inventory 로컬 후보. 두 경로 존재가 실제 중복 발동 증거 아님. inventory_activate_ship_quest -> embark_party_buff_ship_resist -> town_event_ship_bleed/burn. 목표/지도/골동품·재화·이벤트 보상 각각 보존. 
- Vermintide: minimum_week8/base_chance0 plot_quest_tutorial_vmt_mine -> tutorial -> mine generation gate; sewer required plot_vmt_town_corruption_2(선행1). 16 plot 중 명시 선행6, 번호 접미사로 임의 연결 금지. town != vmt_town. vmt_gather -> vmt_thwarted_plan -> vmt_town_event_vsrat_ACC_B/DMGH_B/DMGL_B 로컬 Buff 후보; sewer explore -> vmt_seized_provision -> free_activity treatment/disease_treatment. plot_vmt_town_corruption_4 고정 보상 estate warpstone_cure3, inventory/vermintide.estate.inventory.items.darkest line2, loot/vermintide_overrides.loot.json /loot_tables/35 WARPSTONECUREONLY, loot/vmt_enemy_overrides.loot.json /loot_tables/5 vmt_monk_vmark item amount1, raw chances1 및 19/1. quirk use_item_changes의 item_id 관측, effects/vermintide.effects.darkest line54 동명 Effect -> DISEASERESIST40 독립 선언. 아이템 실제 Effect 연결/발동/확률 미확인. 고정 보상과 Loot 추첨 구분.
- Mountain: mountain_adventure minimum_week5/base_chance20/additional5 -> plot_tutorial_mountain -> generation gate; Wendigo/tribal chief 1/3/5 난이도 교대 명시6 선행, 마지막 두 퀘스트 gold15000+crest8+서로 다른 전용 trinket1. inventory_activate_mountain_quest -> embark_party_buff_mountain_buff -> town_event_mountain_resolve_xp/damage_low/damage_high; gather -> free_sanitarium 후보. 별도 prefix mountain_town_events.quest_type_event_guarantees.json과 BM07 공용 경로의 실제 로더 결합 미확인.
- Farmstead Plus: farm generation required plot_color_of_madness_0, 역사 DLC 경로 후보(경로 alias 포함)만; 활성 CoM DLC와 실제 gate 확인 필요. 8 plot 중 difficulty6 Thing/Pumpkin Mimic은 각 Miller3/Pumpkin3 명시 prerequisite; 그 외 ID 번호만으로 순서 단정 금지. 260 generation occurrences, /generation/number/number_of_quests_per_town_visit_table_modifier [999]*8은 r2 원래 수량 배열과 다른 필드. 합산·곱셈·상한 의미 미확정.
- 추가 실질 충돌 후보: BM07 vs BM10 비기본 지역 selector 공통7, 동일6, 경쟁1(farm|gather_farm_quest: provision_supply_discount vs free_sanitarium), BM10에 vmt_sewer|explore 미등장1(삭제 아님). GR 원본 실제 event data: provision_supply_discount supply/provision cost_change -0.5 각각, free_sanitarium free_activity treatment/disease_treatment. 같은 Farm quest 결과가 경제/치료 정책으로 갈라짐. 실제 event 발생은 미검증. BM07 6/8 외부 생성 선언 후보, BM10 5/7; 19개 보장 전부 4개 표본 어딘가에 region/type 생성 선언 존재(실제 활성 profile 검증 아님). BM10/07 공통으로 Ship·Mine·Mountain 외부 연결 보유, 강제 의존성/제작 의도 단정 금지.
### 후보 통합 규칙·시험
단일 선형 체인이 아니라 region/gate/plot/type/goal/event/action/Buff/고정 reward/Loot의 분기 그래프. 기능 보존 정책과 선택 provider 집합을 관리; 원본/Source/Revision/path/hash/region/difficulty/typed identity 유지. 동일 선언 반복·순서·확률/가중치·조건·수량 단위를 보존; 검증된 의미 없이 자동 제거/병합/수치 계산 금지. 필수 참조 불명/경쟁/선택되지 않은 제공 모드/미확인 DLC/선행 손실은 검토·출력 차단 후보. 명시 사용자 제외만 기능 포기 가능. 기존 MA/AMM/DRE/THM/Creator/Validation/Workspace/Export 소비, 자체 엔진/DB 추가 없음. 
22/22 연구용 actual projection 및 합성 guard 시험 통과: plot 선행/cycle 실제/합성, Ship gate, DLC gate, farm conflict, missing selector 유지, cross-source 선택 여부, 보상/빈 currency ID, 기능 branch 손실, 미확인 목표, local multiple, source hash 및 runtime/export 차단. Python 연구용 코드/데이터/시험 로그 ZIP 포함. 제품 AC/TV/CI/실게임 시험과 구분. 실제 엔진/Save/권리 A05/A06/RIGHTS, DLL 관련 별도 G14 OPEN 유지. 
### 다음 인계
r3 연구 최신판, 제품 채택 미완. BM01 두 파일/관련 plot/goal 투영을 기존 Codex 작업에서 수집(중복 분석 금지), BM02 kill_lions vs kill_mushfloor 원문/활성 provider 및 실제 goal/curio/monster 검증, BM07/BM10 Farm event 선택·기능 보존 및 DLC 경로/로드 확인, A05 동일/다른 prefix 등록과 list 처리, A06 새/기존 Save 별도 승인. 현행 BM 개별 연구 독립, 기존 REQ/AC/TV/main/제품 코드/원본/Save 불변. 기존 r2/3 자료는 Drive 저장 확인, 이후 연구도 동일 저장 절차 적용.

## 2026-12-11 — r4 게임 시스템 및 밸런스 통합 규칙 연구
DA-03/06/07, GR-08/09/10/11/12, MOD-SPEC, BM05/06/08/10/11 및 r3 재사용. 실제 7개 입력 ZIP SHA256/CRC 확인, input_manifest.json에 고정. GR 역사 원본과 BM05 estate/roster·BM05/06 quest.generation의 해당 파일 Base SHA 일치. 현재 설치/활성 DLC/난이도/로더 인증 아님. BM01 Full 용량 제한, BM04 보류, BM09 부분, BM12 별도.
### 실제 근거
- 기존 BM05 balance_selected_examples 11행: crusader armour0 hp33→26, weapon0 dmg6~12→7~14, prot0→.10 원시값, shared cutoffAlwaysHit .95→.90(실제 명중률 아님), gold stack1750→2500, torch purchase75→125, stack8→10. 기존 선정 근거 중 빈 ID 5행은 통합 identity 추가 확인 필요. 기존 BM05 summary 81,959행(Modified5705/Added50959/Unknown25295), numeric_eligible3490은 역사 집계, 이번 전수 재실행 아님.
- GR/BM05 추가 대조 23 수치 슬롯=13 changed/10 unchanged. quest_fail_keep_rates 9개 type 일치: gold1→.5, heirloom1→.4, provision.25→0, jewellery1→0, supply.25→0, 나머지 4 동일. resolve_level_thresholds [0,2,8,14,24,36,48]→[0,2,8,18,28,42,58]. hero_activity_cost_multiplier_table [1,1,1,1.4,1.4,1.8,1.8]→[1,1,1,1.5,1.5,2,2]. GR 모드 비교 NG+ 변경 슬롯3~6 PBD와 동일, Radiant 1.375/1.375/1.75/1.75로 상이. 모드 선택·실제 적용 우선권 미확인. 동일 변화 중복 가산 금지. 슬롯 위치 및 타입 보존; 실제 치료비·경험치·손실 계산 미검증.
- quest.generation difficulty 투영 38 scalar. 동일 역사 Base SHA f9fb3b7ff0ec90680093331c9de578d4b6a0a76b2548feb647df534ab86cbd29. Base d1:[0,1,2],d3:[2,3,4],d5:[4,5,6]; PBD d1:[0,1,2],d3:[3,4],d5:[5,6]; Nightmare Base 그룹 유지+ d7:[6,7,8]. PBD/Base 해당 파일 기존 duplicate JSON key 기록으로 전체 안전 병합 금지; 난이도7 성장/입장/출현/보상/Save·엔진 지원 별도 검증. 생성 선언≠실제 진입 허용.
- BM08/10/11 수량/보정 24 scalar: Mountain number [5,9,11,12,14,15,17,20]; FarmPlus modifier [999]*8; Courtyard modifier [1,1,2,2,2,3,3,3]. count vs modifier, 서로 다른 지역/DLC/파일 및 연산 의미 미확인. 합산/곱셈/상한 자동 추정 금지. r3 Farm 이벤트 보급 할인 vs 무료 치료는 다른 Action/경제 정책이므로 수치 비교로 해결 불가.
### 통합 정책과 검증
기존 BA/CS/MA/AMM/DRE/THM/SYS/ECO/Creator/Validation 소비. 동일 source/build/DLC/mode/typed owner/variant/field/unit/baseline 증거 확인 후 수치 비교, 빈 ID·복수 후보·단위/문맥·배열 의미/형상·활성 모드 불명은 검토. 단일 값 변경도 관련 전투/경제/성장 기능의 종속이 있으면 SYSTEM_REVIEW; 동일 변경 후보 중복 누적 금지; 경쟁 값은 POLICY_REQUIRED. 절대 차이, 양수 baseline 상대 변화, 비율의 percentage-point 구분. 원본은 공통 비교 기준, 강제 목표 아님. 전체 모드 점수/DPS/실제 확률/성장·경제 시뮬레이션 추정 금지. 연구 prototype 26/26 PASS(실제 투영 기반 사례8, 합성 guard14, 산술4), 일부 실제 사례 리터럴 사용. export_allowed=false, runtime NOT_RUN. Python startup의 스프레드시트 warmup 경고가 있었으나 표준 라이브러리 테스트 exit0 확인, 스프레드시트 미사용. 제품 AC/TV/CI/실게임 시험 아님.
### 저장/인계
[Drive r4](https://drive.google.com/file/d/1p_zuPkMTkHQNfG5KIOXAqzMrDDLJN9U7/view) DD1_Mod_Compatibility_Balance_Research_20261211_r4.zip 11877 bytes SHA256 22225566699385b7eea4ababd3871310a6ed0079305dce974457236859ccc9db. 로컬 CRC 및 manifest11/11 검증, Drive metadata 크기/해시/parent 일치; 업로드 후 전체 재다운로드 미실시. 비교 CSV, 기존 선정 근거, mode 차이, r3 이벤트, 코드/시험, input/artifact manifest. 다음: 모드 기능/목표별 통합 밸런스 정책·관련 수치 의존성 맵 보완 및 문서·세계관·테마/Localization 일관성 연구. 전체 모드/전투·성장·경제 수치 전수 통합 또는 실제 게임 검증 완료 아님. A05/A06/RIGHTS 및 G14 기존 게이트 유지. 별도 REQ/AC/TV/제품 DB/코드/main/원본/Save 변경 없음.

## 2026-12-11 — r5 문서·세계관·테마·Localization 일관성 연구
DA-03/06/07, THM R002, MOD-SPEC 및 r1~r4 재사용. BM02/03/05/06/07/08/10/11/12 Full 및 r1 ZIP 10개 실제 SHA/CRC 확인(01_Input_Manifest.json). BM01은 BM02 내부의 역사 LLE 투영만 별도 사용, 현재 Full 동일성 미검증 및 용량 제한 유지. BM08/10/11은 기존 집계/중복 투영, BM12 별도 key index. 해시 생성 동등성 미확인으로 서로 다른 형식의 전수 교차 비교 금지. 
### Localization 및 보호 토큰
- BM02/03/05/06/07 각 자기 출처 정상 XML 투영만 사용. 10쌍 language/id 교집합 617 관측, 해시 multiset 동일100/상이517, 양쪽 단일 선언 상이468, 한쪽 이상 복수 선언52(분류 중첩). BM01 역사 LLE 포함 5쌍8330 별도. 같은 ID/해시가 엔진 실효 유일성·같은 의미·동일 동작 증거 아님. 출처·파일·언어·위치·원본 signature·multiplicity 보존, 순서 및 consumer 검증 전 중복 제거 금지.
- 정상 XML EN/다른 언어 양쪽 단일 선언 68200 token counter 비교, 차이3640(02=0,03=15,05=3582,06=0,07=43), LLE 역사148 별도. 예 BM07 str_curio_content_vmt_warp_portal 및 str_curio_content_vermintide_warp_architecture [QUEST]→[원정]; 표시 label 가능, 보호 placeholder로 단정 금지. BM03 buff_stat_tooltip_upgrade_discount_kcc_event_acc_tt 색상 시작/종료 태그 각각2→1, balanced/의미 검증 전 오류 판정 금지. 토큰 유형/순서/구문/소비자 검증 별도. BM02 정상 XML238 entries, 실패 XML2 및 진단9471 격리. BM03 실패 XML2·진단12989 격리. BM05/06 정상 XML 범위 Korean A/B 부재, LOC2/제외 자료까지 언어 미지원 확정 금지. 실제 compiler/fallback/display A04/A05 NOT_RUN.
- BM08/10/11/12 coverage52행 및 BM08/10/11 duplicate key groups180 별도 증거. Korean A unique / EN identical hash group: BM02 15/0, BM03 432/46, BM07 1039/14, BM08 398/398, BM10 401/23, BM11 314/4, BM12 278/208. BM07/BM12 한국어 추가 키1, 영어 전용0(정상 투영). 고유명/수치/공용문구 포함 동일 텍스트를 오역/미번역 확정 금지. BM12 EN str_vo_Humor_31 ordinal103/104 두 다른 signature, _32 EN 미등장/다른12 언어 존재. 자동 rename/삭제 금지.
### 문서·서사 및 테마 리소스 관계
- BM03 journal_page_localization_candidates.jsonl 실제 16행 page_index102~117; 각 loot pointer→title/text ID 이름 후보28(14언어×2). 실제 획득·표시·page 번호 변환·서사 본문 미검증. BM12 06_Profile_Video_Mapping.csv 29행, default/cheat/lore 선택 구성 gallery29/29/23; lore Guillotine plot reference True/gallery False, epilog 역사 후보. 34 plot 동일 IDs 및 GR 1626/1627 pointer 일치·1 누락·29 post_raid_video 추가는 기존 BM12 보고서 근거, 이번 전수 비교 재실행 아님. 정상/cheat/lore는 수동 대안, 동시 활성 모드 아님. 영상29 OGV/자막13 SUB 사용자 제외, 의미/코덱/타임코드/음성 동기화/해금·재감상/Save 미검증. 자동 복구 금지. BM12 고정 원문 https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/b043c74c327add70b9b9ad6e18904e8eddf3d249/docs/architecture/BM12-Lore-Video-HD-20261211-Evidence_Integration.md.
- Audio BM02/07/10/11 GUID override 투영 256/931/142/83=1412행, 6쌍 event_id 교집합0. 범위 내 직접 ID 경쟁 없음, 같은 bank/bus/전역 호출/등록/재생 충돌 부재 확정 아님. BM02 hyakume_hyak_explode 2 동일 GUID; BM07 unclean_hybrid_whip_of_domination 및 _miss 각2 상이 GUID. 순서/실효 로더 검증 전 제거/승자 선택 금지. r1 quest_select.background.png 5 provider/5 상이 SHA/10 pair 관측, 전역 슬롯 후보. 이미지 자동 합성·무권리 복사 금지.
### 통합 규칙 및 실제 연구 시험
문서 주장/선언/사용자 의도/실측 분리. Source/revision/language/key/consumer/variant/order/token/typed target/path/hash 추적. 명시 제외 승인과 미등장·미지원·권리·실효 provider 상태 분리. 문헌 본문·대사·자막 원문이 없는 범위에서 의미/문체/세계관 정합 판정 불가. 자동화는 증거·ID·참조·토큰 차이·리소스 경쟁·누락 후보 분류/미리보기까지, 정성적 설정 통합은 사용자 또는 선택적 외부 MCP. 기존 THM/STY/AL/MA/AMM/DRE/Localization/Resource/Validation/Creator 재사용. 새 기능 엔진/DB/REQ/AC/TV/원본/Save/main 변경 없음. 연구용 Python 25/25 PASS(실제 투영 검수·판정9, 합성 guard16), exit0; startup spreadsheet warmup 경고 발생, spreadsheet 미사용 및 unittest 성공 독립. 실제 엔진/제품/번역 생성/패치/Export 시험 아님; export=false. A04/A05/A06/RIGHTS/G14 유지.
### 저장 및 인계
[Drive r5](https://drive.google.com/file/d/1kcvmdqrMwfxs09zktKIEIIHCih8VMoMj/view) DD1_Mod_Compatibility_Theme_Localization_Research_20261211_r5.zip 1195279 bytes SHA256 c964cc774a0bf73973d924d0294501eb8b92f7cfaf01382e6b535a3d21b8c1b8. 로컬 CRC/manifest17/17 및 Drive metadata size/hash/parent 일치. 업로드 후 전체 ZIP 재다운로드 미실시. 입력 manifest, 8947 legacy pair observations(역사 BM01 분리), 3788 token differences(역사148 포함), language coverage, media/journal/audio/slot 근거, Python 코드/시험. 원문 게임 텍스트 및 바이너리/리소스 없음. 다음: r1~r5 공통 규칙·증거·미해결 범위 통합 검수, 기능 보존 정책 및 호환 패치 미리보기와 검증 시나리오 연구. BM01 상세·BM04 보류/BM09 부분 및 A04/A05/A06/RIGHTS 미완 유지. 제품 채택 아님.

## 2026-12-11 — r5 연구 자산 분류 및 갤러리 보존 정책 (사용자 결정)
사용자 요청: 번역 토큰 및 문장 구조 분석을 다국어/번역 자료로 생각하며 원본 영어와 게임사 각국 언어 번역 대응 자료로 활용하고, Lore Video HD의 갤러리 제외 항목은 의도 가능성이 있다고 판단하며 통합 구성에서 갤러리 기능을 사용하고 싶음.
### 번역 자료 분류
기존 Localization/번역 자산의 소비 책임으로 토큰/문장 구조/언어별 키·해시/용어·문체·번역 후보·검증 근거를 연결한다. 원본 게임 공식 번역과 모드 제공/변경 번역 및 출처 미확인 번역을 Source/Revision/언어/키/파일/위치별 구분한다. 영어는 비교 기준 후보이지 모든 모드의 저작 원문/공식 번역 출처 확정 아님. 게임사 번역이라는 사용자 추정은 원본·동일 빌드/출처 확인 전 모드 전체에 적용하지 않는다. 원문이 없는 해시/토큰 차이(기존 3640, 역사148 별도)는 구조·검토 증거일 뿐 번역 사전 원문·오역/미번역·의미 정확성 확정 아님. 원본 언어별 공식 대조가 가능한 경우에만 용어·표현 참고 자산으로 소비. UI 번역과 게임 데이터 Localization 분리(CFG-03/SDD-LOC 기존 계약), A04/A05 및 RIGHTS 유지. 호환성 연구는 모드 간 ID/해시/consumer·load 경쟁 및 기능·테마 영향에 번역 검증 결과 참조만 사용; 새 DB/폴더/복제 자료·번역 엔진 없음. 기존 r5 ZIP 및 시험 이력 그대로 유지.
### Lore Video HD 갤러리 기능 보존
BM12 고정 근거 b043c74c327add70b9b9ad6e18904e8eddf3d249 문서 재조회: default/cheat/lore gallery29/29/23, normal/lore access_only_if_previously_viewed=true 및 plot gate 선언, cheat false 및 gate 없음, all show_only_if_previously_viewed=false. Lore는 Beginning/Turn/Fright/Humor/Scooby 5개 plot video 참조 제외, 갤러리는 이 5개와 Guillotine까지 제외(Guillotine은 plot_kill_swine_prince_3 참조 유지); 갤러리 자체 제거 아님. 구성별 차이 의도 가능성은 사용자 해석, 모드 저작자 의도/실행 버그 확정 아님. 
사용자 통합 정책: 갤러리(회고록/영상 재감상) 기능을 포함하고 유지한다. 기본/정상 해금 방식 우선 검토 후보로 하되 실제 선택 영상 목록(23/29 및 개별 제외/추가), 특정 Guillotine 복원, cheat 즉시 해금 여부는 별도 승인 없이 확정하지 않는다. 의도적 제외/누락/미확인 분리, 원본 프로필을 그대로 보존, 기존 THM/STY-002/005 및 CR-V4-CM-001 R002/CT01~07/CM-E2E01~06 기존 계약으로 전달. 원본 갤러리5 categories/3 video 및 Vermintide1/1 등 타 모드 보존 필요 후보, 실제 로드 확인 전 합산/덮어쓰기 금지. 퀘스트→영상→갤러리 등록→해금/재감상→Save/Localization/리소스의 관계 및 권리 검증 필요. OGV29/SUB13 원본 미제공, 실게임/Save/재생/해금 상태 NOT_RUN. 별도 영상/갤러리 엔진이나 요구사항 ID 추가 없음. 본 변경은 사용자 정책/분류 인계이며 정식 REQ/AC/TV 개정이나 구현 완료 아님.
### 저장/재사용
기존 Drive r5 (https://drive.google.com/file/d/1kcvmdqrMwfxs09zktKIEIIHCih8VMoMj/view) 해시·내용 불변. 새 바이너리 산출물 없음, 본 결정은 기존 Notion 연구/개발 자산·Localization 참조 및 전용 연구 기록에 연결. 연구 최신판/제품 채택판 구분, main/원본/Save/제품 코드 불변.

## 2026-12-11 — 갤러리 기능의 참조 사례 사용자 정정
사용자 설명: SFM Video에서 게임 내 마을의 선조의 회고록 건물을 상호작용하면 나타나는 창에서 갤러리처럼 지난 영상을 선택·재감상할 수 있으며, 사용자가 말한 갤러리/영상 재감상 기능은 이 방식이다. 사용자 관측/선택 정책으로 기록한다. SFM Video는 LLE 및 BM12 Lore Video HD와 별개 독립 표본이며, 이전 문단의 Lore Video HD 중심 표현을 정정한다. BM12의 29/29/23 구성 및 Guillotine 관측은 별도 기술 비교 근거로 보존하며 SFM Video에 전용하지 않는다. 목표는 게임 내 기존 선조의 회고록 건물 상호작용 → 회고록 목록/갤러리 창 → 이미 감상한 영상 선택 → 다시 재생. 별도 외부 플레이어나 프로그램 내부 갤러리 생성이 아님. 기존 STY-002/005 R002 및 CR-V4-CM-001/CT01~07/CM-E2E01~06 계약으로 연구·검증. SFM Video 실제 파일/정확한 버전/등록·해금·저장·재생 조건 미확보, 독립 실게임 검증 NOT_RUN. 기존 statue_media_info.json은 BM12/CM 비교 대상이며 SFM Video가 동일 경로/필드를 사용하는지 미확인. 신규 영상 목록/치트/별도 엔진/Save 필드/요구사항 ID 승인 아님. 기존 번역 자산 분류 및 Drive r5 보존, 제품 코드/main/원본/Save 변경 없음.

## 2026-12-11 — SFM Video 보류 및 후속 연구 순서
사용자 결정: SFM Video 자료는 추후 전달, 현행 독립 연구에서는 BLOCKED_INPUT으로 보류. 회고록 갤러리·재감상 보존 목표 유지, SFM 구현/해금/Save 검증만 대기. 다른 연구를 차단하지 않는다. 다음 r6 후보: r1~r5 입력·규칙·시험·근거 통합 검수, 기능 보존 정책 및 읽기 전용 호환 패치 미리보기, 충돌/누락/권리/로드 조건별 판정 및 검증 시나리오. 이후 검증된 범위의 패치 생성 연구와 실제 게임 시험을 분리. A04/A05/A06/RIGHTS/G14 유지, 실제 제품 구현/Export 승인 아님. 기존 Drive 산출물 보존, 신규 산출물 없음.

## 2026-12-11 — r6 통합 검수 및 계층형 Hive Mind 협업 적용
사용자 지정 역할: 본 대화는 모드호환성, 원본 게임 분석은 사전 및 규칙작업-2, 개별 모드는 SDD V4-2, 자산 통합은 DA 담당. 가이드/WORK-AREA-001/DA-06 및 GR·MOD-SPEC 현행 확인. WORK-AREA-001 관련 W39/W40 행 및 DA 현행 기록에서 본 연구에 대한 별도 신규 수신 REQUEST/RESPONSE를 발견하지 못함(전체 대화나 상대 실행 상태 조회 아님). 기존 SFM Video BLOCKED_INPUT 및 BM04/BM09-2/BM01 제한, A04/A05/A06/RIGHTS/G14 유지. 최신 제품 채택 상태는 미확정. 이전 V3 선택 DLL·V4 심화 정적·V5 런타임 배치 유지.
### 실제 보존 자료 재검증 및 재사용
r1~r5 Drive 5 ZIP 실제 재다운로드, 크기/SHA256 모두 기존 고정값 일치, CRC 5/5, 내부 manifest 54/54(5+6+15+11+17). r3/4/5 기존 스크립트 원문 검토 후 격리 temp에 복사해 재실행 22+26+25=73/73, subprocess exit0. r2 기존 21/21 기록 확인 및 배열 경쟁/BM08 baseline 차단/이벤트 4경쟁/02+07 additive 네 직접 spot-check 4/4, 원래 21개 전수 재실행 아님. r1 기존 705개 행 파일 읽기, 새 전수 비교 아님. r2~5 기존 연구 함수 및 구조화 근거만 재사용(원본 게임/모드 재분석 안 함). 일부 subprocess 시작 시 spreadsheet warmup 경고, 연구 표준 라이브러리 스크립트 종료와 시험 성공 독립. 
### 통합 검수에서 재현된 단위 함수 제한 및 공통 guard
1) r2 빈 provider가 UNCHANGED. malformed base는 BLOCK_SHAPE 정상. 2) r3 같은 archive/id 중복이 dict에서 이전 plot edge를 가림. 3) r3 set 기반 branch 비교가 동일 이름 반복 횟수 손실을 누락. 4) r4 int1/float1.0이 UNCHANGED(원시 타입 구분 필요 시 부적합). 5) r5 예상 외 token_status가 PREVIEW_ONLY. 이는 연구용 함수의 한계, 제품 버그 확정 아님. 기존 코드/ZIP은 불변. 명시형 공통 guard에서 provider 빈/중복, 중복 identity, 타입 불일치, 미정 token, 필수 branch multiplicity를 차단 후보로 보존. 실제 parser/identity/token 및 그래프 완결 판단 자체를 구현한 것은 아니며 해당 입력 플래그의 근거가 선행 필요.
통합 단계: 동일 build/활성 DLC/난이도/profile/revision 고정 → 원본 대비 차이와 각 제공자 후보(r1) → domain별 후보(r2~5) → 관계/기능 및 시스템/테마 정책 → 공통 안전·권리·loader·freshness 검토 → 읽기 전용 preview. 원본 물리 덮어쓰기와 게임 실효 override 구분. 전체 파일 교체와 필드 병합 각각 적용 범위 검증 필수; 독립 필드라도 실제 loader에서 필드 결합 가능 확인 전 자동 패치 금지. 명시 승인 제외만 현재 revision 범위에 적용. 최초 blocker만 아니라 모든 차단 조건 기록. 동일 값/단일 후보/도메인 PASS ≠ 실효 winner나 게임 호환. write_allowed/export_allowed=false, effective_winner=null, runtime NOT_RUN. 연구 시나리오 30 합성 및 8 기존 근거 입력 재생(7 자료 기반+SFM 사용자 보류 사례1), 38/38 PASS. 실제 근거 8개 모두 REVIEW_REQUIRED. 원본/DLC/mode의 현행 활성 loader·권리·전체 보존 검증 잔여. 제품 코드, serializer, patch 파일 생성 및 실게임 검증 미착수.
### 산출물
[Drive r6](https://drive.google.com/file/d/16OGGnhxqlsLk0Y8Qsau3mlWplMqkTbqb/view), DD1_Mod_Compatibility_Integration_Review_20261211_r6.zip 9563 bytes SHA256 719868f8aebf4652d23b9e46d7379042147e8d5c051ec0124629d2deac3b2c8f. 로컬 CRC/manifest10/10 및 Drive size/hash/parent 일치, r6 업로드 후 전체 재다운로드 미실시. 기존 ZIP 참조, 감사·probe·guard 코드·시험 벡터·실제 근거 기반 입력/preview 결과·시험 로그. 원문 자원/실제 게임 패치 없음. 기존 r1~5 그대로 보존.
### 협업 메시지 — 기존 W39/W40 조정 영역에 연결
| 유형 / 발신 → 수신 | 관련 근거 | 요청/영향 및 차단 | 상태 / 다음 조치 |
| --- | --- | --- | --- |
| REQUEST 모드호환성 → 원본 게임 분석 | GR-10/11/12, MOD-SPEC, r2/r4 | count/modifier 배열 연산·인덱스·난이도7·event composite selector 및 반복/순서의 검증된 근거 또는 미확인 목록 연결. 자동 수치/배열/selector 병합 차단 | 요청, 기존 검증 자료만 회신, 신규 실게임 시험은 담당 승인 조건 |
| REQUEST 모드호환성 → 개별 모드 분석 | BM01/02/09-2, r2/r3 | BM01 두 JSON 해시 고정 scalar(Full 413 우회 최소 자료), BM02 kill_lions 목표/kill_mushfloor 관계, BM09-2 최신 통합 산출물의 경로·해시·Revision. 해당 표본 의존 범위만 대기 | 요청, 기존 분석 결과 우선, 중복 재분석 금지 |
| DEPENDENCY 모드호환성 → 기술 검증 | A04/A05/A06/RIGHTS/G14 | 기존 loader/LOC2/Save/엔진·권리 조건 재사용. 실제 순서/등록/출력 승인 전 패치 적용 금지 | 보류(실제 기술 의존), 기존 시험 담당과 연계 |
| HANDOFF 모드호환성 → 개발 자산 통합 | DA-03/06/07, r6 | 5개 ZIP 54 내부 파일 검증, 기존73+spot4, 신규38. 단위 함수 제한5 및 공통 guard 연구 결과 참조. 연구 최신판과 제품 채택판 분리 | 요청(인계 기록), DA 담당 확인/실제 채택 미확인 |
SFM은 사용자 자료 전달 시에만 재개; 별도 요청 반복 없음. 요청 등록이 상대 처리 완료를 의미하지 않는다. 원문 연구/승인 계약/main/원본/Save 불변. 다음 r7: 읽기 전용 후보의 명시 정책→격리 합성 패치 형식·재현성·역변경·경로/manifest/의존 검증 연구, 실제 게임용 출력은 별도 승인 및 A05/A06/RIGHTS 충족 필요. r6은 범위 내 정적/합성 통합 검수, 전체 호환성/제품 채택 종료 아님.
