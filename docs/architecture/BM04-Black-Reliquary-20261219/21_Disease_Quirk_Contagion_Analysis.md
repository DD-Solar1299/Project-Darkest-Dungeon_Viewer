# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

- 기벽 408: 긍정 125, 질병 171, 기타 부정 112. 파일: {'mods/br_hexer/shared/quirk/BR_hexer_disease.quirk_library.json': 3, 'shared/quirk/BR_affiliations.quirk_library.json': 3, 'shared/quirk/BR_disease.quirk_library.json': 168, 'shared/quirk/BR_quirk_clear.quirk_library.json': 1, 'shared/quirk/BR_quirks.quirk_library.json': 233}.
- 태그: {'cant_lock': 233, 'Quirk_Untreated': 112, 'Quirk_Treated': 56, 'rictus': 1, 'rictus_mortis': 1, 'ghoul_fever': 1}. 질병은 Quirk_Untreated/Quirk_Treated 단계를 갖고 evolution_class_id로 전이한다(전이 112개, 대상 미정의 0, 단위 미검증).
- 소속 기벽: 1_faithless, 1_religious, 1_pagan — 세력 소속을 기벽 형식으로 표현한 후보.
- 로스터 전염: idle base 0.0, 감염 영웅당 0.0, min/max 0.0/0.0, 상한 0.7; building base 0.15, 감염 영웅당 0.1, min/max 0.05/0.5, 상한 0.75; activity base 0.25, 감염 영웅당 0.2, min/max 0.1/0.6, 상한 0.75. 대상 태그 vampire 기벽 0건 → 비활성 잔존 후보.

`quirk_disease_index.jsonl`, `disease_state_edges.jsonl`, `roster_contagion_index.jsonl`.
