# 오버홀 모드 비교: 영웅 기상·붕괴, 특수 디버프, 몬스터 스킬 (2026-12-19)

정적 분석만 했다(게임·실행 파일 NOT_RUN). 기준선은 현재 설치된 DD1(buildid 27064903)과 DLC(Crimson Court, Color of Madness, Shieldbreaker) 데이터다. Arena(멀티) 데이터는 뺐다.

## 입력 자료

|표본|읽은 자료|
|---|---|
|DD1|설치본 텍스트·JSON 원본|
|BM01 LLE|LLE v1.8.7 텍스트 데이터 1,105개(.darkest/.json 등, ZIP으로 수집)|
|BM04 BR|BR 설치본 텍스트·JSON 원본(내장 영웅 모드 br_hexer/philo/thrall/veiled 포함)|
|BM02·03·05·06·07|기존 분석 산출물의 전체 선언 파일(*_dsl_declarations.jsonl, *_json_objects.jsonl)|

몬스터 스킬은 `monsters/` 아래 `.info.darkest`의 `skill:`·`combat_move_skill:`·`riposte_skill:` 선언을 셌다. 변형(A/B/C)·레벨별 선언을 모두 센 값이 "선언 수", (몬스터 폴더, 스킬 id) 쌍이 "고유 스킬"이다. 스킬이 거는 효과의 종류는 스킬의 `.effect` 이름을 Effect 정의에 연결해 그 Effect의 필드로 분류했다. 모드에 정의가 없는 Effect는 DD1 원본에서 찾았다.

## 1. 한눈에 보기

|표본|Effect 정의|몬스터 폴더|몬스터 스킬 선언|고유 스킬|DD1에 없는 스킬|Buff|기벽(질병)|기상·붕괴 정의|actor DOT 상태|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|DD1 원본(+CC·CoM·SB DLC)|2,035|126|947|382|-|2,706|213(29)|15|1|
|BM01 LLE|729|114|1,390|422|1201|285|224(47)|1|3|
|BM04 Black Reliquary|7,075|132|2,116|632|2053|9,288|408(171)|17|26|
|BM02 Sunward Isles|321|19|212|81|212|364|70(18)|0|8|
|BM03 KCC|334|20|319|106|319|260|15(8)|0|6|
|BM05 Pitch Black Dungeon|2,678|106|3,405|426|768|3,265|191(32)|13|0|
|BM06 The Nightmare|839|81|229|219|0|2,132|0(0)|0|0|
|BM07 Vermintide|665|38|2,462|191|2462|395|48(11)|0|7|

- BM06 Nightmare는 새 몬스터 폴더 없이 DD1 몬스터 219개 스킬을 덮어쓴다(DD1에 없는 스킬 0).
- BM05 PBD는 DD1 전체를 다시 싣는 구조라 기벽·기상·붕괴·rules까지 포함한다.
- BM04 BR은 독립 실행형 게임이라 DD1 몬스터 대부분이 없고 새 몬스터 122개 폴더가 있다.

## 2. 영웅 기상·붕괴

DD1 원본: 붕괴 7종(fearful, paranoid, selfish, masochistic, abusive, depressed, irrational)+기상 5종(stalwart, courageous, focused, powerful, vigorous)+시험용 test 1개. DLC가 붕괴 2종(Crimson Court Flagellant 전용 `berserk`, Color of Madness의 `color_madness`)을 더한다.

|표본|기본 13종|새 정의|바뀐 점|
|---|---|---|---|
|BM01 LLE|그대로|붕괴 1종 `estrus`(hentai_dungeon.trait_library.json)|저항 -15~-75, 최대 HP -10%, 피해 -25%, 방어 +10, 속도 +2(버프 id 이름 기준 해석). 행동은 기본 붕괴와 같은 act-out 목록 사용|
|BM04 BR|13종 모두 같음(CoM color_madness는 없음)|붕괴 3종: hexer `cannibalistic`, thrall `thrallferocious`, philomath `consumed`|모두 내장 영웅 모드 전용. consumed는 마을 행동 고정(도박·사창가·명상·기도·채찍질) 버프까지 붙인다|
|BM05 PBD|7종 변경|없음|붕괴 5종의 "아무것도 안 함" 확률을 낮춰 이상행동이 더 잦다(예: fearful 26→18). masochistic·depressed에 `buff_random_party_member` 추가. 기상 stalwart·courageous의 두 번째 버프 제거|
|BM02·03·06·07|정의 없음(DD1 그대로)|없음|-|

### 기상·붕괴 판정 규칙(rules.json)

|키|DD1|BR|PBD|LLE|
|---|---:|---:|---:|---:|
|`affliction_base_onset_chance`|0.75|0.85|=|=|
|`affliction_critical_success_chance`|0.25|0.15|=|=|
|`affliction_max_chance`|0.99|1.0|=|=|
|`affliction_min_chance`|0.05|0.0|0.0|=|
|`disease_after_quest_min_chance`|0.05|0.01|0|0.02|
|`disease_after_quest_min_resolve_level`|2|3|=|=|
|`disease_hero_disease_resist_weight`|0.33|=|0|=|
|`disease_max_chance`|0.32|0.28|0|0.1|
|`negStress0Failure`|0.4|=|0.08|=|
|`negStress0Success`|0.3|=|0.05|=|
|`negStress100Failure`|0.7|=|0.132|=|
|`negStress100Success`|0.5|0.4|0.1|=|
|`player_crit/companion_stress_relief`|3|=|4|=|
|`player_crit/stress_relief`|3|=|4|=|
|`posStress0Failure`|0.4|=|0.07|=|
|`posStress0Success`|0.5|=|0.09|=|
|`posStress100Failure`|0.25|=|0.04|=|
|`posStress100Success`|0.4|=|0.09|=|
|`quirk_negative_locked_after_turn_count`|2|=|4|=|
|`quirks_fated_miss2hitconvertchance`|0.1|0.25|0.2|=|
|`quirks_max_locked_negative`|3|5|=|=|
|`quirks_max_locked_positive`|3|0|=|=|
|`quirks_max_positive`|5|7|=|=|
|`stall_round_stress_effect_threshold`|3|2|=|=|
|`stress_affliction_critically_resisted`|45.0|15.0|=|=|
|`stress_affliction_resisted`|45.0|15.0|=|=|
|`stress_dmg_buff_min`|0.2|-0.0|0|=|

BR은 붕괴 발생 기본 확률을 0.75→0.85로 올리고, 붕괴를 버텼을 때 스트레스 감소를 45→15로 줄였다. PBD는 붕괴·기상 판정 곡선(neg/posStress) 값을 크게 낮췄다. 이 값들의 실제 체감은 게임을 돌려 봐야 확인된다(RUNTIME_NOT_RUN).

## 3. 특수 디버프

"DD1 데이터에 없는 값"은 DD1 원본 buff·effect 파일에서 한 번도 쓰이지 않은 값이다. 후속 확인(2026-12-19, 원본 게임 분석): 7종이 새로 쓴 buff stat_type·rule_type은 모두 DD1 Darkest.exe 문자열에 있다(BR 38/38·rule 8/8, Vermintide 17/17, Sunward 8/8, LLE 7/7, KCC 6/6, Nightmare 4/4, PBD 1/1). 즉 "엔진은 알지만 원본 데이터가 쓰지 않던 값"(모드 종류 3)이다. 문자열 존재까지만 확인했고 실제 동작은 미검증이다.

|표본|DD1에 없는 buff stat_type|DD1에 없는 rule_type|DD1에 없는 Effect 필드|고유 상태(actor DOT)|
|---|---|---|---|---|
|BM01 LLE|7개: ambush_chance, hp_dot_bleed_duration_received_percent, hp_dot_poison_duration_received_percent, quirk_tag_evolution_duration, random_target_friendly_chance, stress_dot_amount_percent, torch_increase_percent|-|cure_disease|cursemarked, spectre_adotpassive_0, spectre_adotpassive_1|
|BM04 Black Reliquary|38개: ambush_chance, buff_duration_percent, cure_bleed_chance, cure_bleed_received_chance, cure_poison_chance, cure_poison_received_chance, deathblow_chance, guard_duration_received_percent 외|activated_first, activated_last, has_item_type, in_room, target_hpabove, target_hpbelow, target_is_stealthed, torch_setting|.on_hit, bleed, crit_doet_apply_to_roll, cure_disease, daze, individual_target_actor_rolls, is_knowledgeable, max_hp_multiply, self_target_valid|amberblight, amberblight_friendly, cactonid_kill, enemy_amberblight, enemy_expiated, enemy_friendly_amberblight, enraged, expiated, frantic, ghoul_kill 외|
|BM02 Sunward Isles|8개: guard_duration_received_percent, hp_dot_bleed_amount_percent, hp_dot_bleed_amount_received_percent, hp_dot_poison_amount_percent, hp_dot_poison_amount_received_percent, hp_heal_amount, stress_dot_duration_received_percent, torchlight_burn_percent|target_hpabove, target_hpbelow|cure_disease|bloodied1, bloodied2, bloodied3, eyestick, fog, spiders1, spiders2, spiders3|
|BM03 KCC|6개: hp_dot_bleed_amount_received_percent, hp_dot_bleed_duration_received_percent, hp_dot_poison_amount_received_percent, hp_dot_poison_duration_received_percent, quirk_tag_evolution_duration, stress_dot_amount_received_percent|-|individual_target_actor_rolls|kcc_dazzled_1, kcc_dazzled_3, kcc_dazzled_5, kcc_shriek_gib, kcc_sting_3, kcc_sting_5|
|BM05 Pitch Black Dungeon|1개: hp_heal_amount|activated_last|-|-|
|BM06 The Nightmare|4개: hp_dot_bleed_amount_percent, hp_dot_bleed_duration_percent, hp_dot_poison_amount_percent, transfer_buff_from_attacker_chance|-|individual_target_actor_rolls|-|
|BM07 Vermintide|17개: ambush_chance, cure_bleed_received_chance, cure_poison_received_chance, deathblow_chance, heartattack_stress_heal_percent, hp_dot_bleed_amount_received_percent, hp_dot_bleed_duration_percent, hp_dot_poison 외|in_room, target_hpbelow|buff_sub_type, daze|DM_beyond_time_attack, DM_beyond_time_friendly, DM_beyond_time_kill, censer_last_will, poetid_scar, priest_plague_curse, quirk_vmt_self_AD|

주요 관찰:
- BR은 고유 상태가 가장 많다(26개). 호박역병(amberblight), 광분(frantic), 흡혈(leeching), 역병(plagued), 속죄(expiated), 사냥감(prey), 격노(enraged) 등은 actor DOT로 매 턴 효과를 쌓는다. 처치 시 발동(after_turn_attack_kill) 같은 DD1에 없는 갱신 시점도 쓴다. Effect 필드 `daze`, `max_hp_multiply`, `is_knowledgeable`, `individual_target_actor_rolls`는 DD1 데이터에 없다.
- LLE는 포획(capture) 계열 스킬과 `cursemarked`, `spectre` 상태, 질병 47개(임신 계열 기벽 라이브러리 포함)로 특수 상태를 만든다. 새 rule_type은 없다.
- Vermintide는 `daze` 필드와 몬스터 모드별 효과(dw_*_effects)를 쓰고, 워프스톤 질병·DM_beyond_time 상태가 있다.
- Sunward는 출혈 단계(bloodied1~3)·거미(spiders1~3)·안개(fog) 상태, KCC는 현혹(kcc_dazzled)·독침(kcc_sting) 상태를 actor DOT로 만든다.
- PBD와 Nightmare는 새 상태 없이 기존 수치를 바꾸는 쪽이다.

## 4. 몬스터 스킬

스킬 선언 수 기준으로 각 효과 종류가 몇 번 나오는지 셌다(한 스킬이 여러 종류에 들어갈 수 있다).

|표본|디버프(버프 부여)|스트레스|기절|출혈|역병|지속 스트레스|질병|밀기·당기기|소환|포획|조종(아군화)|즉사·처치|버프 훔치기|표식|보호|회복|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|DD1 원본(+CC·CoM·SB DLC)|304|263|100|108|86|30|77|77|76|6|3|33|39|66|29|59|
|BM01 LLE|496|296|106|137|95|85|160|83|79|107|10|128|22|42|10|30|
|BM04 Black Reliquary|1805|277|93|253|192|47|75|81|164|2|0|132|111|26|36|109|
|BM02 Sunward Isles|68|25|22|26|16|8|7|8|0|0|0|5|0|0|4|6|
|BM03 KCC|130|52|7|34|3|8|58|13|21|0|0|13|27|21|11|22|
|BM05 Pitch Black Dungeon|1399|612|399|394|337|12|246|392|193|33|24|57|24|271|63|132|
|BM06 The Nightmare|76|55|27|24|21|5|19|24|19|3|1|1|8|19|8|9|
|BM07 Vermintide|469|68|24|110|121|139|20|22|89|3|0|141|35|96|8|59|

|표본|DD1에 없는 스킬 필드|특징|
|---|---|---|
|BM01 LLE|can_crit_heal, can_display_selection, can_display_skill_name, ignore_guard|포획(capture)이 107회로 DD1(6)보다 훨씬 많다. 포획·구속형 스킬(grab, swallow, chains)이 핵심 메커니즘|
|BM04 Black Reliquary|beast1_effects, beast3_effects, beast3_mode1_effects, beast5_effects, can, human1_mode2_effects, human1_mode3_effects, human3_mode2_effects, human3_mode3_effects, human5_mode1_effects, human5_mode2_effects, human5_mode3_effects, ignore_deathsdoor, ignore_guard|디버프 부여가 1,805회로 압도적. 몬스터 형태·모드별 효과 필드(beast*/human*_effects)로 변신형 적을 만든다. `ignore_deathsdoor`는 DD1 데이터에 없다|
|BM02 Sunward Isles|can_crit_heal, per_battle_limit|전투당 사용 제한(per_battle_limit), 회복 치명타 허용(can_crit_heal)|
|BM03 KCC|can_crit_heal, ignore_guard, is_continue_turn, is_monster_rerank_valid_on_attack, is_user_selected_targets, per_turn_limit|턴 계속(is_continue_turn), 대상 직접 선택(is_user_selected_targets), 턴당 제한(per_turn_limit)|
|BM05 Pitch Black Dungeon|is_user_selected_targets|DD1 몬스터 기반 대량 재조정. 기절·밀기·표식 횟수가 DD1의 3~4배|
|BM06 The Nightmare|-|새 필드 없음. 기존 스킬의 수치·효과 교체|
|BM07 Vermintide|dw_eager_eager_effects, dw_eager_shaken_effects, dw_eager_steady_effects, dw_shaken_eager_effects, dw_shaken_shaken_effects, dw_shaken_steady_effects, dw_steady_eager_effects, dw_steady_shaken_effects, dw_steady_steady_effects, ignore_guard, is_continue_turn, large_e_effects, large_n_effects, per_battle_limit|처치(kill)·지속 스트레스가 많고, 모드별 효과 필드(dw_*, large_*)와 턴 계속을 쓴다|

스킬별 효과 연결 전체는 `per_skill.jsonl`(표본, 몬스터, 스킬 id, Effect 이름, 분류)에 있다.

## 5. 한계

- 정적 비교라 실제 발동 확률·체감 난이도는 확인하지 않았다.
- 분류는 Effect 필드 이름 기준이다. 같은 필드라도 수치가 다르면 같은 종류로 센다.
- 연결 못 한 Effect 이름: LLE 18건, BR 15건(오타·미사용 이름 후보).
- BM02·03·05·06·07은 원본 파일이 아니라 기존 분석의 선언 파일을 읽었다. 그 파일에서 빠진 선언은 이 비교에도 없다.
- BM08~12(지도·마을·영상 계열)는 몬스터·기상 데이터가 없어 대상에서 뺐다.
