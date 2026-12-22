# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

전체 폴더는 `folder_index.json`, 파일별 형식·역할·SHA·파싱 상태는 `03_File_Inventory.csv`.

|BR 최상위|파일 수|
|---|---:|
|monsters|5,832|
|heroes|3,951|
|panels|1,012|
|mods|985|
|fx|535|
|campaign|470|
|dungeons|462|
|props|331|
|shared|318|
|fonts|186|
|raid|154|
|overlays|152|
|activity_log|137|
|audio|69|
|scripts|60|
|fe_flow|44|
|shaders_psv|41|
|shaders_ps4|34|
|loading_screen|31|
|localization|29|
|upgrades|29|
|_windows|27|
|colours|26|
|scrolls|26|
|_windowsnosteam|24|
|shaders|19|
|trinkets|19|
|effects|17|
|_linuxnosteam|14|
|raid_results|12|
|inventory|10|
|loot|10|
|maps|7|
|video|6|
|<root>|3|
|game_over|3|
|modes|3|
|video_ps4|3|
|video_psv|3|
|curios|2|
|cursors|1|
|user_information|1|

- `mods/`는 BR 제품에 포함된 7개 내장 모드다(18 참조). DD1 분석에서 루트 mods/를 제외한 정책과 달리, BR에서는 제품 구성요소이므로 포함했다.
- `_windows`, `_windowsnosteam`, `_linuxnosteam`, `shaders*`, `video_ps4/psv`는 플랫폼·엔진 자원으로 해시만 기록했다(exe/dll/셰이더 미실행).
- `scripts/starting_save/persist.*` 7개는 시작 템플릿으로 내용 비열람·해시만(template_hash_intake.json).
- 부재·새 파일명을 삭제/대체로 확정하지 않는다.
