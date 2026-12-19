# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

## 진행·생성

- quest.generation(2,679 스칼라), quest.plot_quests(883), quest.types(247), crimson_court/number quest generation, exit_penalty, restriction.
- 감염(infestation) 진행: activity_levels(id·infestation_curio·short/med/long curio 개수 범위·대상 던전)와 sequence_elements(plot_quest_dependency, town_event_dependency, minimum/maximum_duration_week, show_ui, clear_additional_mashes). 진행 순서·주차 판정은 NOT_RUN.
- town events: base.town_events.events.json(651 스칼라)·quest_type_event_guarantees·settings.

## 마을·경제

- BR_districts(503 스칼라), 건물 JSON(tavern·abbey·sanitarium·stage_coach·nomad_wagon·blacksmith·guild 등), estate, heirloom_exchange(+com 변형), provision.
- 통화: BR.currency / BR_shipdecks.currency / gem / estate / supply / quest_item inventory 선언과 extra_stack_limits·system_configs. 구매·판매·스택·획득은 다른 필드로 분리했다(`inventory_item_index.jsonl`).
- 로스터 전염(roster.contagion): idle/building/activity 3행 — base_contraction_chance 0.00/0.15/0.25, 감염 상한 0.70/0.75/0.75. 21 참조.

조건·우선순위·쿨다운·보상은 같은 실행 시점으로 합치지 않았다.
