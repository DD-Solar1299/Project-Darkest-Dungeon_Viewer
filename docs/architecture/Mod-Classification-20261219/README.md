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
