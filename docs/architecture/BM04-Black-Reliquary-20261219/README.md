# BM04 — Black Reliquary 정적 분석 (2026-12-19)

- 대상: Black Reliquary (Steam app 2119270, buildid 14272027), 비교 기준 DD1 (app 262060, buildid 27064903). 사용자 PC 설치본을 읽기 전용으로 분석.
- 상태: STATIC_ANALYSIS_COMPLETE_WITH_LIMITATIONS / RUNTIME_NOT_RUN / RIGHTS_REVIEW_REQUIRED. 게임·실행 파일 실행 없음, 원본 재해시 drift 없음.
- 먼저 읽을 문서: `00_Analysis_Summary.md`, `23_Quality_Comparison.md`.
- 품질 비교 주의: `23_Quality_Comparison.md`의 38/38은 산출물 파일 존재 기준이다. 문서 깊이(예: 06 콘텐츠 분석 2KB, BM01 LLE는 25KB)는 기존 BM01·BM07보다 얕아 후속 보강 대상이다.
- 여기에는 문서와 작은 인덱스, 리뷰 ZIP만 둔다. 대용량 파생 결과(05_Record_Diff.jsonl 약 310MB, 08_Data_Relations.jsonl 약 324MB 등)는 사용자 PC 분석 폴더에 보존되어 있다.
- GR v1.0 사전 연계: `28_GR_Reference_Compatibility.md` (2026-12-19 추가).
- 보강: `06_Content_Analysis_Rev2.md`(영웅·몬스터 세력·지역 편성·장신구·기벽·잔존 데이터, 2026-12-19). 오버홀 비교(기상·붕괴, 특수 디버프, 몬스터 스킬)는 `../Overhaul-Mechanics-Comparison-20261219/`.
- 미완: 요구사항(V1~V6, SDD-API-001) 정식 연결, 07·11·12번 문서 보강.
