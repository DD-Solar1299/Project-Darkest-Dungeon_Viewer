# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본·Save 변경 없음, 게임 실행 NOT_RUN.

DD1과 BR에서 **같은 경로·같은 kind+ID가 정확히 1개씩** 있는 DSL 레코드만 필드 단위로 비교했다(`field_change_values.jsonl`, 영웅 5,057행 / 전체 6,890행). 후보가 0개 또는 여러 개인 19,371건은 `field_comparison_ambiguities.jsonl`로 따로 두었다. 수치 공식·DPS 등 계산은 단위 검증 전이라 하지 않았다.

## 클래스별 변경 행

|클래스|행|
|---|---:|
|crusader|1,434|
|vestal|411|
|abomination|333|
|houndmaster|329|
|highwayman|320|
|arbalest|305|
|plague_doctor|283|
|antiquarian|248|
|hellion|233|
|bounty_hunter|232|
|grave_robber|213|
|occultist|198|
|jester|180|
|leper|171|
|man_at_arms|167|

## 종류·상태

{('dsl:combat_skill', 'Unknown'): 2694, ('dsl:combat_skill', 'Added'): 1151, ('dsl:combat_skill', 'Modified'): 943, ('dsl:weapon', 'Modified'): 160, ('dsl:armour', 'Modified'): 80, ('dsl:resistances', 'Modified'): 15, ('dsl:riposte_skill', 'Modified'): 9, ('dsl:riposte_skill', 'Added'): 3, ('dsl:crit', 'Modified'): 1, ('dsl:combat_move_skill', 'Added'): 1}

- Added: BR에서 새로 생긴 필드, Unknown: BR 레코드에 해당 필드가 없음(삭제 확정 아님).
- crusader가 가장 많은 것은 BR에서 스킬 레벨 행 구성이 크게 바뀐 결과 후보다.

## 많이 바뀐 필드

{'effect': 682, 'valid_modes': 593, 'dmg': 375, 'crit': 330, 'atk': 263, 'type': 240, 'target': 230, 'anim': 229, 'icon': 229, 'launch': 210, 'fx': 205, 'is_crit_valid': 190, 'targchestfx': 175, 'effects': 149, 'condensed_tooltip_effects': 80}

## 예시(Modified, 클래스당 1건)

- dmg
  - `arbalest` `bola|level=0` dmg: ['-50%'] → ['0%']
  - `bounty_hunter` `come_hither|level=0` dmg: ['-80%'] → ['-40%']
  - `crusader` `zealous_accusation|level=0` dmg: ['-40%'] → ['-50%']
  - `grave_robber` `pick|level=0` dmg: ['-15%'] → ['0%']
- atk
  - `abomination` `slam|level=0` atk: ['80%'] → ['85%']
  - `arbalest` `bola|level=0` atk: ['95%'] → ['90%']
  - `bounty_hunter` `come_hither|level=0` atk: ['90%'] → ['95%']
  - `crusader` `zealous_accusation|level=0` atk: ['85%'] → ['90%']
- crit
  - `abomination` `rake|level=0` crit: ['-3%'] → ['5%']
  - `arbalest` `suppressing_fire|level=0` crit: ['-10%'] → ['0%']
  - `bounty_hunter` `come_hither|level=0` crit: ['0%'] → ['3%']
  - `crusader` `smite|level=0` crit: ['0%'] → ['2%']
- launch
  - `abomination` `slam|level=0` launch: ['321'] → ['4321']
  - `bounty_hunter` `hook_and_slice|level=0` launch: ['234'] → ['43']
  - `houndmaster` `hounds_harry|level=0` launch: ['4321'] → ['432']
  - `jester` `slice_off|level=0` launch: ['32'] → ['321']

weapon 160행·armour 80행·resistances 15행도 변경 후보로 기록했다.
