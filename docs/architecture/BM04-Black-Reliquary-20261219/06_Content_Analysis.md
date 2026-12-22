# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

## 영웅

24개 클래스(core 20, 내장 모드 4). DD1에 없는 클래스: hexer(br_hexer), philomath(br_philo), thrall(br_thrall), veiled(br_veiled), dredge(core), judicator(core). 기존 DD1 클래스도 경로는 같지만 내용이 대부분 바뀌었다(heroes 폴더 Modified 1,931 / Unchanged 356 / Added 1,664). 스킬 레벨별 필드 변화는 `field_change_values.jsonl`(heroes 5,057행). 스킬 행 전체는 `hero_skill_index.jsonl`.

## 몬스터

info 582개 / 161 family. 접두사 상위: {'trog': 72, 'kvarotz': 60, 'cact': 59, 'wildlander': 57, 'levantine': 50, 'ab': 26, 'attack': 24, 'lost': 24}. 스킬 1,933행, Brain 514, AI 규칙 4,674행. 조우 Mash 62개 파일 / 20,722 선언(hall/room 풀). 20 참조.

## 골동품

`curios/BR_curio_props.csv`, `BR_curio_type_library.csv`(CSV 행 구조, 의미 ID 미해석) 인덱스는 `curio_row_index.jsonl`. 감염(infestation) 진행의 activity level이 infestation_curio·curio 개수 범위를 지정한다(11 참조).

## 던전

DD1과 같은 폴더명(cove, crypts, warrens, weald, courtyard, farm, darkestdungeon, town)을 쓰지만 Mash 내용은 BR 전용 additional/conditional 파일로 확장했다. 던전별 선언 수는 `dungeon_declaration_counts.jsonl`. DM 7개는 불투명 자원으로 유지.

## 마을·캠페인

quest generation/plot quest/quest types, town events(이벤트·보장표·설정), BR_districts, 건물 JSON, estate·heirloom exchange·provision, roster 설정·전염, infestation 진행을 원시 스칼라로 보존했다(`region_campaign_evidence.jsonl`). 11 참조.

## 아이템·장신구·Buff

Buff 9,288, 장신구 객체 544(entries/rarities/sets; contraband·memento·secret_room·crew 계열), loot 객체 1,547, inventory 선언 168, Actor DoT 26. 수치 공식·획득 확률은 계산하지 않았다.
