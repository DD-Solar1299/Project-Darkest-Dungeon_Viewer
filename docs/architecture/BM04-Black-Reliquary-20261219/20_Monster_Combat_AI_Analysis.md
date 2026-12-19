# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

- 몬스터 info 582 / family 161 / DD1에 없는 경로 561.
- Brain 파일: {'raid/ai/BR.monster_brains.json': 3303, 'raid/ai/base.monster_brains.json': 893, 'raid/ai/color_of_madness.monster_brains.json': 170, 'raid/ai/crimson_court.monster_brains.json': 282, 'raid/ai/shieldbreaker.monster_brains.json': 26}.
- AI 규칙 그룹: {'skill_cooldowns': 516, 'skill_selection_desires': 2226, 'target_selection_desires': 1764, 'bonus_initiative_desires': 168}; 상위 유형: {'specific_skill': 1551, 'random_target': 564, None: 516, 'marked_target': 404, 'performing_turn_skill': 370, 'resistance_target': 273, 'ally_alive_skill': 126, 'stress_target': 108, 'health_target': 93, 'actor_dot_target': 87}.
- death_class 선언 actor 321개 — 시체(BR_corpse, _large, _larger)·변형 전이 후보. 실제 전이·HP 이월은 NOT_RUN.
- Actor DoT 26종: 처치 표지(levantine_kill 등 세력별), amberblight, leeching, expiated, frantic, prey, 장신구 AD 등.
- Mash 62개 파일 / 20,722 hall·room 선언. 확률 단위는 합성하지 않았다.

전체 행: monster_definition_index / monster_skill_index / monster_AI_rule_index / encounter_mash_index / actor_dot_index.
