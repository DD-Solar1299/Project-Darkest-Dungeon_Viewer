# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본·Save 변경 없음, 게임 실행 NOT_RUN.

BR 레코드 중 다른 오버홀 분석의 고정 projection과 **같은 kind+명시 ID**를 가진 행을 셌다(`05_Record_Diff.jsonl`의 `<BM>->br` 행). 비교 전용이며 BR이 그 모드를 포함하거나 의존한다는 뜻이 아니다. 대부분은 DD1 공용 ID 계보(같은 base 레코드를 둘 다 유지하거나 수정)에서 생긴다.

|비교 BM|같은 signature|signature 다름|상위 kind|
|---|---:|---:|---|
|BM01 LLE|5,126|10,522|loc:english, dsl:combat_skill, json:combat_start_turn_act_outs, dsl:colour|
|BM02 Sunward|1,238|604|dsl:colour, json:combat_start_turn_act_outs, dsl:enemy_type, json:entries|
|BM03 KCC|915|609|json:combat_start_turn_act_outs, dsl:enemy_type, dsl:monster_brain, loc:english|
|BM05 PBD|15,778|5,262|loc:english, json:buffs, dsl:combat_skill, json:combat_start_turn_act_outs|
|BM06 Nightmare|795|342|dsl:enemy_type, json:entries, dsl:colour, dsl:skill|
|BM07 Vermintide|830|537|dsl:enemy_type, json:combat_start_turn_act_outs, json:entries, dsl:monster_brain|

해석:

- LLE·PBD와의 겹침이 가장 크다. 둘 다 DD1 영웅 스킬·문자열을 대량으로 다시 정의하는 오버홀이라 같은 ID를 다른 값으로 갖는 행(Modified)이 많다.
- Sunward·KCC·Nightmare·Vermintide와는 enemy_type·monster_brain·colour 등 DD1 공용 정의를 같은 값으로 유지한 행이 주를 이룬다.
- 같은 signature 행은 "같은 DD1 원본을 수정하지 않음"의 후보이며, 복제·권리·호환을 확정하지 않는다.
- DD1용 오버홀을 BR에 그대로 적용할 수 있는지는 이 표로 판단할 수 없다(BR은 별도 app이고 대부분 경로가 바뀌었음, 04 참조).
