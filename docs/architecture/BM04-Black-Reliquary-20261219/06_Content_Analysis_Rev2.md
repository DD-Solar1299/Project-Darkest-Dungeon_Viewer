# BM04 — 콘텐츠 분석 Rev.2 (보강판, 2026-12-19)

`06_Content_Analysis.md`(초판, 약 2KB)를 보강한 문서다. 초판은 그대로 둔다. 정적 분석이고 게임은 실행하지 않았다(NOT_RUN). 기준선은 DD1 buildid 27064903(+CC·CoM·SB DLC), BR buildid 14272027.

## 1. 요약

- BR은 DD1 엔진 위에 만든 독립 실행형 오버홀이다. 영웅 24명 중 20명은 DD1 이름을 쓰고, 4명(hexer, philomath, thrall, veiled)은 `mods/` 아래 내장 모드로 들어 있다. dredge·judicator는 본편(core) 신규 영웅이다.
- 몬스터 폴더 160개 중 150개가 DD1에 없는 폴더이고, DD1 몬스터는 10개만 남았다(거미·뱀·carrion_eater·ghoul·maggot 등 야생 계열).
- 지역 폴더 이름(cove, crypts, warrens, weald)은 DD1과 같지만 편성(mash)은 BR 세력으로 바뀌었다. 퀘스트 유형도 이 4개 지역만 쓴다.
- courtyard·farm·darkestdungeon 편성은 DD1 몬스터 id(steward, cultist 등)를 참조하지만 BR에는 해당 몬스터 폴더가 없다. 쓰이지 않는 잔존 데이터 후보다(실제 로드 여부 미확인).

## 2. 영웅

영웅 24명 중 신규는 6명(본편 dredge·judicator, 내장 모드 hexer·philomath·thrall·veiled)이고, 나머지 18명은 DD1 이름을 쓰되 6명은 스킬 1~3개를 교체했다(확인).

|클래스|위치|전투 스킬|DD1과 같은 스킬|교체·신규 스킬|모드(mode) 수|
|---|---|---:|---:|---|---:|
|abomination|본편|7|7|-|5|
|antiquarian|본편|7|6|cower→scavenge|3|
|arbalest|본편|7|7|-|3|
|bounty_hunter|본편|7|7|-|2|
|crusader|본편|7|7|-|18|
|dredge|본편 신규|10|0|신규 dredge_amber_laser, dredge_drill, dredge_flamethrower, dredge_laser, dredge_mark, dredge_melee, dredge_ranged, dredge_smoke, dredge_taser, dredge_transform|56|
|flagellant|본편|7|7|-|4|
|grave_robber|본편|7|6|toxin_trickery→bash|2|
|hellion|본편|7|6|adrenaline_rush→reckless_rage|3|
|hexer|내장 모드|7|0|신규 hexer_eroded_mind, hexer_excruciating_pain, hexer_ichor_incantation, hexer_malform, hexer_malicious, hexer_melt, hexer_putrefied_flesh|22|
|highwayman|본편|7|7|-|3|
|houndmaster|본편|7|7|-|4|
|jester|본편|7|6|harvest→prelude|3|
|judicator|본편 신규|7|0|신규 judi_amb_killer, judi_amber, judi_condemn, judi_exp_killer, judi_expiate, judi_guard, judi_melee|2|
|leper|본편|7|7|-|2|
|man_at_arms|본편|7|7|-|2|
|musketeer|본편|7|4|call_the_shot→ammo_swap, sidearm→bombard, skeet_shot→stock_strike|22|
|occultist|본편|7|6|weakening_curse→amber_curse|2|
|philomath|내장 모드|7|0|신규 absorbent_mind, breakdown, eldritch_safeguard, head_trauma, malevolent_pact, page_cutter, sunder|4|
|plague_doctor|본편|7|7|-|2|
|shieldbreaker|본편|7|7|-|3|
|thrall|내장 모드|7|0|신규 gore, indomitable_will, maim, savagery, torment, trample, tremors|6|
|veiled|내장 모드|7|0|신규 veil_dd_dmg, veil_dd_heal, veil_grave_grasp, veil_heal, veil_hex, veil_lifesteal, veil_unnamed_melee|24|
|vestal|본편|7|7|-|2|

- 스킬 id가 같아도 수치는 대부분 바뀌었다. 레벨별 필드 변화는 `field_change_values.jsonl`, GR 사전 대비 차이는 `27_GR_Dictionary_Linkage.jsonl`에 있다.
- musketeer는 스킬 3개가 교체됐다(call_the_shot, sidearm, skeet_shot → ammo_swap, bombard, stock_strike). 탄약 교체용 mode가 많다.
- dredge는 열기(mech_heat_0~20, amber_mech_heat_0~20) mode 42개로 과열 단계를 표현한다. 스킬 10개로 다른 영웅(7개)보다 많고, 변신 스킬(dredge_transform)이 있다.
- veiled는 HP 구간 mode(tenhp, fourtyhp, seventyhp, fullhp)로 체력에 따라 스킬이 달라진다.
- 모든 영웅에 `token_trinketjes` mode가 있다. 장신구와 연결된 공통 장치로 보인다(추정).
- 필수 수치 보강(클래스 전투 스킬 수/DD1과 같은 id 수/mode 수, 확인): abomination 7/7/5, antiquarian 7/6/3, arbalest 7/7/3, bounty_hunter 7/7/2, crusader 7/7/18, dredge 10/0/56, flagellant 7/7/4, grave_robber 7/6/2, hellion 7/6/3, hexer 7/0/22, highwayman 7/7/3, houndmaster 7/7/4, jester 7/6/3, judicator 7/0/2, leper 7/7/2, man_at_arms 7/7/2, musketeer 7/4/22, occultist 7/6/2, philomath 7/0/4, plague_doctor 7/7/2, shieldbreaker 7/7/3, thrall 7/0/6, veiled 7/0/24, vestal 7/7/2. 전체 목록: `content_metrics.json`의 heroes.

## 3. 몬스터

몬스터 폴더 160개 중 150개가 DD1에 없는 새 폴더이고, 세력은 trog·cact·wildlander·kvarotz·levantine 순으로 크다(확인).

|세력(폴더 접두사)|신규 폴더 수|주 등장 지역(편성 기준)|
|---|---:|---|
|trog|29|warrens|
|cact|20|weald(선인장 세력)|
|wildlander|18|cove|
|kvarotz|15|cove·crypts·warrens·weald|
|levantine|14|crypts|
|lost|8|4개 지역 공통|
|ghoul|6|4개 지역 공통|
|sand|4|-|
|BR|3|-|
|wildbox|3|-|
|yngolian|3|4개 지역 소량|
|ae|2|-|
|anti|2|-|
|carrion|2|-|
|prep|2|-|
|기타(1개씩)|19|전투 시작 효과·더미·전리품용 보조 몬스터 포함|

- `aa/ab/ac_battle_start_effect`, `prep_round_*`, `attack_dummy`, `crate_check`, `anti_loot*` 같은 폴더는 실제 적이 아니라 전투 규칙을 거는 보조 개체로 보인다(추정).
- 몬스터 스킬 선언 2,116개, 고유 632개. 디버프 부여가 1805회로 가장 많고, 출혈 253·역병 192·소환 164·처치 132회 순이다(30번 문서와 같은 기준).
- 몬스터 형태·모드별 효과 필드(beast1_effects, human5_mode2_effects 등)로 변신하는 적을 만든다(levantine_rak_beast/human 등).
- 필수 수치 보강: 몬스터 스킬 선언 2116개, 고유 스킬(폴더+id) 632개, DD1에 없는 스킬 필드 beast1_effects, beast3_effects, beast3_mode1_effects, beast5_effects, can, human1_mode2_effects, human1_mode3_effects, human3_mode2_effects, human3_mode3_effects, human5_mode1_effects, human5_mode2_effects, human5_mode3_effects, ignore_deathsdoor, ignore_guard(확인). 스킬별 분류는 `../Overhaul-Mechanics-Comparison-20261219/per_skill.jsonl`, 계열 목록은 `content_metrics.json`의 monster_families.

## 4. 지역·편성

새 지역 폴더는 없고, 기존 4개 지역 편성을 BR 세력으로 거의 전부 교체했다(참조의 86~98%가 DD1에 없는 계열, 확인).

|지역 폴더|BR 편성의 주요 세력(등장 횟수 상위)|
|---|---|
|cove|wildlander 12,079 · lost 6,588 · kvarotz 3,056 · ghoul 2,104|
|crypts|levantine 6,193 · lost 5,692 · kvarotz 4,237 · ghoul 1,562|
|warrens|trog 7,347 · lost 5,688 · kvarotz 4,501 · ghoul 1,562|
|weald|lost 5,688 · kvarotz 3,525 · ghoul 1,562 · cact(선인장) · 거미·carrion·뱀 등 야생|
|courtyard·farm·darkestdungeon|DD1 몬스터 id만 참조(BR에 폴더 없음) → 잔존 데이터 후보|

각 지역에 `BR.<지역>.additional.*.mash`와 `<지역>.conditional.*.mash`가 추가돼 조건부 편성을 쓴다. `_shared/BR_summon.conditional.*`은 소환 전용 편성이다.
- 필수 수치 보강: 편성(mash)에서 참조하지만 이 모드와 DD1 어디에도 정의가 없는 몬스터 id 2개: countess_A, countess_B. 잔존 데이터·오타 후보다(미확인: 게임이 무시하는지 오류를 내는지). 퀘스트 유형 15개, 플롯 퀘스트 22개. 전체 목록: `content_metrics.json`의 regions·orphan_mash_refs.
- DD1 대비 편성 변화(편성 참조 중 DD1에 없는 몬스터 계열 비율, 괄호는 참조 수, 확인): warrens 98%(19185), weald 86%(13577), darkestdungeon 0%(125), town 100%(7), cove 97%(24463), crypts 98%(17774), farm 0%(7), _shared 60%(20), courtyard 0%(1478).

## 5. 장신구

- 항목 수 BR 462 / DD1 615(재집계 기준. DD1은 kickstarter 294개 포함, BR은 65개. 앞선 집계 464와 2개 차이, 원인 미확인).
- BR에만 있는 등급: common_breakfast, fight_pit, gambling, ghoul_mother, nomad, perfumer1, perfumer2, perfumer3, perfumer4, rare_breakfast, spoils, tutorial, uncommon_breakfast, very_rare_breakfast, yngolian1, yngolian2, yngolian3, yngolian4, yngolian5. 상인(perfumer1~4, yngolian1~5), 식사(breakfast 4종), 도박·투기장(gambling, fight_pit), 전리품(spoils) 등 획득 경로별 등급을 나눴다.
- 파일: BR.sets(세트), BR_contraband(밀수품), BR_memento(기념품), BR_secret_room(비밀 방), crew 계열(동료).
- 필수 수치 보강: 장신구 462개, 등급 28종, 세트 37개(cc_abom, cc_anti, cc_arb, cc_bh, cc_cru, cc_dredge …), 기벽 긍정 125/부정 112/질병 171, 신규 소모품·마을 아이템 80개(CurioStresshealPagans, adrenaline, life_fruit, order_of_honor, supply_faithless, supply_pagan …)(확인). 전체 목록: `content_metrics.json`의 trinkets·quirks·new_inventory_items.

## 6. 기벽·질병

BR은 quirk_library를 쓰지 않고 4개 파일로 나눴으며, 질병이 171개로 DD1(29)보다 크게 늘었다(확인).

|구분|DD1|BR|
|---|---:|---:|
|긍정|91|125|
|부정|93|112|
|질병|29|171|

- BR은 DD1 quirk_library를 쓰지 않고 BR_quirks, BR_disease, BR_affiliations(소속), BR_quirk_clear 네 파일로 나눴다. 질병이 171개로 DD1(29)의 약 6배다. hexer 전용 질병 파일(BR_hexer_disease)도 있다.
- rules.json에서 긍정 기벽 최대 5→7, 잠금 가능한 부정 기벽 3→5, 잠금 가능한 긍정 기벽 3→0으로 바꿨다.

## 7. 마을

- 건물 정의는 DD1 11종과 같고 `com.stage_coach.building.json` 하나가 더 있다. 건물 구성보다는 수치·이벤트·장신구 상점 쪽을 바꿨다. 건물별 값 비교는 아래 보강 줄에 있다(확인).
- 필수 수치 보강: 마을 이벤트 36개, 건물 정의 차이(DD1 같은 파일 대비 값 단위): circus 변경 1·추가 0·제거 0, abbey 변경 56·추가 20·제거 169, guild 변경 2·추가 0·제거 0, camping_trainer 변경 5·추가 0·제거 6, blacksmith 변경 2·추가 0·제거 0, stage_coach 변경 25·추가 0·제거 1, sanitarium 변경 18·추가 0·제거 20, statue 변경 1·추가 0·제거 0, nomad_wagon 변경 16·추가 2·제거 0, tavern 변경 77·추가 71·제거 126(확인; 값이 비용인지 효과인지는 미분류). 전체 목록: `content_metrics.json`의 building_diff.
- 건물 값 변경 분류(경로 이름 기준, 추정): 비용·수량 관련 109개, 효과(스트레스·버프·확률 등) 관련 458개, 기타 51개.

## 8. 영웅 기상·붕괴와 특수 상태

- 기본 기상·붕괴 13종은 DD1과 같고, 내장 영웅 전용 붕괴 3종(cannibalistic, thrallferocious, consumed)이 추가됐다. 판정 규칙(붕괴 확률 0.85 등)과 특수 상태 26개는 `../Overhaul-Mechanics-Comparison-20261219/30_Overhaul_Mechanics_Comparison.md` 참고.
- 필수 수치 보강: 기상·붕괴 신규 3/변경 0/같음 14, rules.json 바뀐 키 33개, 고유 상태 26개, DD1에 없는 buff stat 38·rule 8·Effect 필드 .on_hit, bleed, crit_doet_apply_to_roll, cure_disease, daze, individual_target_actor_rolls, is_knowledgeable, max_hp_multiply, self_target_valid(확인). 전체 목록: `../Overhaul-Mechanics-Comparison-20261219/overhaul_deltas_vs_DD1.json`.
- 오타 후보: `crit_doet_apply_to_roll`(34회)은 Darkest.exe 목록에 없고, DD1이 쓰는 `crit_doesnt_apply_to_roll`의 오타로 보인다. 게임이 이 필드를 무시하면 해당 효과는 치명타 때 판정에 그대로 영향을 받는다(확인: exe 목록 대조, 미확인: 실제 동작).

## 9. 남은 확인 사항

- `crit_doet_apply_to_roll` 오타 후보 34곳이 실제로 무시되는지(런타임 필요).

- courtyard·farm·darkestdungeon 잔존 편성이 실제로 쓰이는지(런타임 필요).
- cact(선인장) 계열의 weald 외 등장 경로(퀘스트 plot·전리품에서도 참조됨).
- 건물 값 변경의 비용·효과 분류는 경로 이름 기준 추정이라 항목별 검토가 필요. 퀘스트 생성 규칙(quest.generation.json) 비교.
- 영웅별 스킬 수치를 GR-02 기준 표로 정리(27번 연계 결과 활용).
