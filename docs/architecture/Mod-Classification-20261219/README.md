# DD1 오버홀 7종 자동 분류 (2026-12-19)

DD1 모드 분류 기준(7축)을 분석한 오버홀 7종(BM01~BM07)에 스크립트로 적용한 결과다. 정적 분석이며 게임·모드를 실행하지 않았다.

- `31_Mod_Cards.md`: 요약표, 모드별 카드, 모드 간 충돌표, 한계
- `mod_cards.json`, `conflict_matrix.json`: 판정 원자료
- `mod_classify.py`: 판정 스크립트. `../Overhaul-Mechanics-Comparison-20261219/overhaul_compare.py`와 그 출력(overhaul_profiles, overhaul_deltas_vs_DD1, id_redefine_counts)을 함께 쓴다.
- `cards_md.py`: JSON → Markdown
- `classify_config_example.json`: 입력 설정 예(개인 경로 제거)

입력: 각 BM 분석 폴더의 `03_File_Inventory.csv`(BM01은 상위 폴더), BR·DD1은 BM04 인벤토리(`inventory_BR.csv`, `inventory_DD1.csv`), 데이터 텍스트(raw 또는 *_dsl_declarations.jsonl / *_json_objects.jsonl).

실행: `python3 -I mod_classify.py classify_config.json out/` → `python3 -I cards_md.py out/mod_cards.json out/conflict_matrix.json 31_Mod_Cards.md`

## 콘텐츠 분석 Rev.2 (2026-12-19 추가)
- `content_rev2/BM01·02·03·05·06·07_06_Content_Analysis_Rev2.md`: DD1 모드 콘텐츠 분석 기준(공통 절 0~8)으로 새로 쓴 문서. BM04는 `../BM04-Black-Reliquary-20261219/06_Content_Analysis_Rev2.md`.
- `content_stats.py`: 영웅 스킬·모드, 몬스터 계열·변형, 지역 편성, 퀘스트 유형, 장신구 등급, 기벽, 마을 이벤트를 DD1과 비교해 세는 스크립트(`overhaul_compare.py` 설정 파일 사용).

## 점수 매기기와 다른 모드 16종 (2026-12-19 추가)
- `33_Content_Quality_Scores.md`: 콘텐츠 분석 기준 점수표로 채점한 결과. 오버홀 7종 보강 전 31~42% → 보강 후 모두 통과(100%), 다른 모드 16종 모두 통과. 자동 채점 + 작성자 검토(독립 검토 아님).
- `content_rev2/`: 보강판(필수 수치 줄, 표 앞 답 문장, DD1 대비 줄). BM04 보강판은 `../BM04-Black-Reliquary-20261219/06_Content_Analysis_Rev2.md`. `content_rev2/content_metrics.json` = 문서가 가리키는 전체 목록(모드별 키).
- `32_Other_Mods_Classification.md`, `other_mods/OM_*_06_Content_Analysis_Rev2.md`: SFM Video, LLE UI, Workshop 3종, DD Mod Lib, Hero Skin Viewer, dlc 폴더 영웅(seidoreiseijyo_kr), Fire's Edge(공식 비교 기준), BR 내장 7종.
- `31_Mod_Cards_All.md`, `mod_cards_all.json`, `conflict_matrix_all.json`: 23종 카드·충돌표. 기존 7종 파일(`31_Mod_Cards.md` 등)은 그대로 둔다.
- 판정 규칙 추가: 원본과 같은 사본 구분, 외형·리소스 판정 보강, 모드 종류 3의 exe 목록 대조(`<이름>_effects`는 일반 필드로 인정, 목록에 없는 값은 오타·무효 후보), 비공식 dlc 폴더 설치 = 5.
- 스크립트: `score_rev2.py`(채점), `recount_check.py`(재집계 대조), `other_mod_metrics.py`(리소스·영웅 수치), `write_other_docs.py`+`other_docs_content.py`(작은 모드 문서), `scores_md.py`(점수 문서). 설정 예: `classify_config_all_example.json`.

## 2026-12-20 — 다른 모드 2차 138종 (새 폴더 (5))
- `34_Other_Mods_Batch2_Classification.md`: 요약, 유형별 개수, 분류 규칙 보정 2(세부 유형·다른 모드 의존 판정·스킨 판정), 주요 발견, 138종 목록.
- `mod_cards_v3.json`(161종 카드), `conflict_matrix_v2.json`(12,880쌍), `other_mods2/`(문서 138개, 측정값, 작성자 메모·판정), `scores/scores_om2.json`.
- 스크립트: `build_om2_config.py`, `reclassify.py`, `gen_auto_docs.py`. 설정 예: `classify_config_v2_example.json`(경로 가림).
