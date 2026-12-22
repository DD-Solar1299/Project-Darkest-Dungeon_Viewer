# 오버홀 모드 비교 (2026-12-19)

영웅 기상·붕괴, 특수 디버프, 몬스터 스킬을 DD1 원본과 오버홀 7종(BM01 LLE, BM02 Sunward Isles, BM03 KCC, BM04 Black Reliquary, BM05 Pitch Black Dungeon, BM06 The Nightmare, BM07 Vermintide)에서 비교한 정적 분석 결과입니다. 게임과 실행 파일은 실행하지 않았습니다.

|파일|내용|
|---|---|
|30_Overhaul_Mechanics_Comparison.md|비교 보고서(한국어)|
|overhaul_profiles.json|표본별 집계: Effect 필드, 몬스터 스킬 분류, Buff stat/rule 종류, 기상·붕괴 정의, actor DOT|
|overhaul_deltas_vs_DD1.json|DD1 대비 차이: 새 필드·값, 기상·붕괴 변경, rules.json 변경|
|per_skill.jsonl|몬스터 스킬별 Effect 연결과 분류|
|overhaul_compare.py|분석 스크립트 (`python3 -I overhaul_compare.py config.json out/`)|
|config_example.json|입력 설정 예시(개인 경로 제거)|

## ID 재정의 집계 (2026-12-19 추가)
- `id_redefine.py`: buff·effect·quirk·trait id를 DD1과 대조해 모드별로 신규 / 같은 이름 파일 덮어쓰기 / 추가형 파일 안 재정의(모드 종류 2)를 센다. `overhaul_compare.py`와 같은 설정 파일을 쓴다.
- `id_redefine_counts.json`: 7종 결과와 덮어쓴 원본 파일 목록.
- 실행: `python3 -I id_redefine.py config.json id_redefine_counts.json`
