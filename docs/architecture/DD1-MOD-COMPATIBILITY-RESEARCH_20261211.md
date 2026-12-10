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