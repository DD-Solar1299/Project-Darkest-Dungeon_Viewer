# 오버홀 호환성 검사 (2026-12-20)

오버홀·대형 지역 모드 11종의 55쌍을 정적으로 검사했다. 결과는 프로그램 '도구 > 모드 관리(모드 매니저)'의 호환성 검사 데이터로 쓴다. 게임은 실행하지 않았다. 승자 규칙은 GR-LAB 실측(나중에 읽힌 정의가 이김: 모드 목록 위 모드 > 아래 모드 > DLC > 원본, 같은 모드 안은 파일 이름 순서상 뒤 파일)이다.

대상: LLE(BM01_LLE), PBD(BM05_PBD), Nightmare(BM06_Nightmare), Sunward(BM02_Sunward), KCC(BM03_KCC), Vermintide(BM07_Vermintide), 검은 성물(모드판)(OM2_nm_054), 서커스(OM2_nm_058), 핏빛 궁정+(OM2_nm_059), 농장+(OM2_nm_060), 저택(OM2_nm_061). 독립 실행형 BR(BM04)은 DD1 모드 목록에 함께 올릴 수 없어 뺐다. 같은 모드의 다른 판(nm_062=Sunward, nm_055=Vermintide)도 중복이라 뺐다.

## 1. 결과 한눈에

✖ 함께 쓰기 어려움(목록 파일 통째 겹침 + 같은 id 정의가 달라 자동 병합 불가) · ▲ 병합 패치로 함께 쓰기 가능(목록 파일 겹침, 자동 병합 가능) · ● 모드 목록 순서 지정 필요(정의·편성 파일이나 id가 겹침, 위 모드가 이김) · ○ 외형·현지화만 겹침 · · 겹침 없음

| | LLE | PBD | Nightmare | Sunward | KCC | Vermintide | 검은 성물(모드판) | 서커스 | 핏빛 궁정+ | 농장+ | 저택 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LLE | — | ✖ | ● | ▲ | ● | ▲ | ● | ● | ● | ▲ | ● |
| PBD | ✖ | — | ● | ▲ | ● | ▲ | ● | ● | ▲ | ▲ | ● |
| Nightmare | ● | ● | — | ● | · | · | ● | · | ○ | · | · |
| Sunward | ▲ | ▲ | ● | — | ○ | ▲ | ● | ● | ● | ▲ | ● |
| KCC | ● | ● | · | ○ | — | ○ | ○ | ○ | · | · | · |
| Vermintide | ▲ | ▲ | · | ▲ | ○ | — | ○ | ○ | ● | ▲ | · |
| 검은 성물(모드판) | ● | ● | ● | ● | ○ | ○ | — | ○ | ● | ● | ○ |
| 서커스 | ● | ● | · | ● | ○ | ○ | ○ | — | ○ | · | ○ |
| 핏빛 궁정+ | ● | ▲ | ○ | ● | · | ● | ● | ○ | — | ● | ○ |
| 농장+ | ▲ | ▲ | · | ▲ | · | ▲ | ● | · | ● | — | · |
| 저택 | ● | ● | · | ● | · | · | ○ | ○ | ○ | · | — |

- 55쌍: 모드 목록 순서 지정 필요 21, 함께 써도 됨(외형·현지화만 겹침) 12, 겹침 없음 11, 병합 패치로 함께 쓰기 가능 10, 함께 쓰기 어려움(병합 패치 필수) 1(확인).

## 2. 여러 오버홀이 함께 건드리는 파일(병합 지점)

병합 패치를 만들 때 먼저 볼 파일이다. 같은 경로 파일을 통째로 바꾸므로 모드 목록 순서로는 한쪽 변경만 남는다(확인: 경로·해시 비교).

| 파일 | 겹치는 모드 수 | 모드 |
|---|---|---|
| `colours/base.colours.darkest` | 7 | LLE, PBD, Sunward, 검은 성물(모드판), 서커스, 핏빛 궁정+, 저택 |
| `campaign/town_events/town_events.quest_type_event_guarantees.json` | 5 | LLE, PBD, Sunward, Vermintide, 농장+ |
| `campaign/quest/number.quest.generation.json` | 5 | LLE, PBD, Nightmare, Sunward, 검은 성물(모드판) |
| `scripts/raid_settings.json` | 5 | PBD, Sunward, 검은 성물(모드판), 핏빛 궁정+, 농장+ |
| `colours/crimson_court.colours.darkest` | 5 | PBD, 검은 성물(모드판), 서커스, 핏빛 궁정+, 저택 |
| `campaign/town/quest_select/crimson_court.quest_select.layout.darkest` | 3 | PBD, Vermintide, 핏빛 궁정+ |
| `campaign/quest/quest.plot_quests.json` | 2 | LLE, PBD |
| `campaign/town/buildings/abbey/abbey.building.json` | 2 | LLE, PBD |
| `campaign/town/buildings/tavern/tavern.building.json` | 2 | LLE, PBD |
| `campaign/town_events/base.town_events.events.json` | 2 | LLE, PBD |
| `raid/camping/default.camping_skills.json` | 2 | LLE, PBD |
| `shared/quirk/quirk_library.json` | 2 | LLE, PBD |
| `shared/rules.json` | 2 | LLE, PBD |
| `audio/narration.json` | 2 | LLE, PBD |
| `campaign/quest/quest.types.json` | 2 | LLE, PBD |

## 3. 심각한 쌍 상세

### LLE + PBD — 함께 쓰기 어려움(병합 패치 필수)

- 같은 경로 겹침: 목록 파일 8개, 정의·편성·기타 데이터 177개, 무해(같은 내용) 10개, 원본 사본이 상대 변경을 되돌리는 파일 26개(확인).
- 같은 id: camping_skill 41, quirk 91 / 같은 정의(무해) 103개(확인, 2026-12-20 정정: 처음 170은 해시만 남은 비교 자료를 원문과 다르다고 센 오류).
- 겹치는 영웅·몬스터 폴더 41개: heroes/abomination, heroes/antiquarian, heroes/arbalest, heroes/bounty_hunter, heroes/crusader, heroes/grave_robber, heroes/hellion, heroes/highwayman.
- 병합 판단 `raid/camping/default.camping_skills.json`: LLE만 5, PBD만 0, 공통 64(그중 정의 다름 41) → 수동 선택 필요(41개).
- 병합 판단 `shared/quirk/quirk_library.json`: LLE만 0, PBD만 21, 공통 170(그중 정의 다름 91) → 수동 선택 필요(91개).
- 목록 파일: `campaign/quest/quest.plot_quests.json`, `campaign/town/buildings/abbey/abbey.building.json`, `campaign/town/buildings/tavern/tavern.building.json`, `campaign/town_events/base.town_events.events.json`, `campaign/town_events/town_events.quest_type_event_guarantees.json`, `raid/camping/default.camping_skills.json`.

### PBD + 핏빛 궁정+ — 병합 패치로 함께 쓰기 가능

- 같은 경로 겹침: 목록 파일 1개, 정의·편성·기타 데이터 31개, 무해(같은 내용) 0개, 원본 사본이 상대 변경을 되돌리는 파일 2개(확인).
- 같은 id: 다른 정의 없음 / 같은 정의(무해) 0개(확인).
- 겹치는 영웅·몬스터 폴더 0개.
- 목록 파일: `campaign/town_events/crimson_court.town_events.events.json`.

### PBD + Sunward — 병합 패치로 함께 쓰기 가능

- 같은 경로 겹침: 목록 파일 1개, 정의·편성·기타 데이터 18개, 무해(같은 내용) 5개, 원본 사본이 상대 변경을 되돌리는 파일 8개(확인).
- 같은 id: buff 1 / 같은 정의(무해) 1개(확인).
- 겹치는 영웅·몬스터 폴더 5개: monsters/collector, monsters/maggot, monsters/shambler, monsters/skeleton_common, monsters/spider_spitter.
- 목록 파일: `campaign/town_events/town_events.quest_type_event_guarantees.json`.

### PBD + Vermintide — 병합 패치로 함께 쓰기 가능

- 같은 경로 겹침: 목록 파일 1개, 정의·편성·기타 데이터 8개, 무해(같은 내용) 0개, 원본 사본이 상대 변경을 되돌리는 파일 2개(확인).
- 같은 id: trinket 2 / 같은 정의(무해) 0개(확인).
- 겹치는 영웅·몬스터 폴더 16개: heroes/abomination, heroes/antiquarian, heroes/arbalest, heroes/bounty_hunter, heroes/crusader, heroes/grave_robber, heroes/hellion, heroes/highwayman.
- 목록 파일: `campaign/town_events/town_events.quest_type_event_guarantees.json`.

### LLE + Sunward — 병합 패치로 함께 쓰기 가능

- 같은 경로 겹침: 목록 파일 1개, 정의·편성·기타 데이터 2개, 무해(같은 내용) 1개, 원본 사본이 상대 변경을 되돌리는 파일 5개(확인).
- 같은 id: 다른 정의 없음 / 같은 정의(무해) 1개(확인).
- 겹치는 영웅·몬스터 폴더 3개: monsters/maggot, monsters/shambler, monsters/spider_spitter.
- 목록 파일: `campaign/town_events/town_events.quest_type_event_guarantees.json`.

### LLE + Vermintide — 병합 패치로 함께 쓰기 가능

- 같은 경로 겹침: 목록 파일 1개, 정의·편성·기타 데이터 1개, 무해(같은 내용) 6개, 원본 사본이 상대 변경을 되돌리는 파일 5개(확인).
- 같은 id: 다른 정의 없음 / 같은 정의(무해) 0개(확인).
- 겹치는 영웅·몬스터 폴더 18개: heroes/abomination, heroes/antiquarian, heroes/arbalest, heroes/bounty_hunter, heroes/crusader, heroes/flagellant, heroes/grave_robber, heroes/hellion.
- 목록 파일: `campaign/town_events/town_events.quest_type_event_guarantees.json`.

### Sunward + Vermintide — 병합 패치로 함께 쓰기 가능

- 같은 경로 겹침: 목록 파일 1개, 정의·편성·기타 데이터 0개, 무해(같은 내용) 0개, 원본 사본이 상대 변경을 되돌리는 파일 2개(확인).
- 같은 id: 다른 정의 없음 / 같은 정의(무해) 0개(확인).
- 겹치는 영웅·몬스터 폴더 0개.
- 목록 파일: `campaign/town_events/town_events.quest_type_event_guarantees.json`.

### Sunward + 농장+ — 병합 패치로 함께 쓰기 가능

- 같은 경로 겹침: 목록 파일 1개, 정의·편성·기타 데이터 1개, 무해(같은 내용) 0개, 원본 사본이 상대 변경을 되돌리는 파일 0개(확인).
- 같은 id: 다른 정의 없음 / 같은 정의(무해) 0개(확인).
- 겹치는 영웅·몬스터 폴더 0개.
- 목록 파일: `campaign/town_events/town_events.quest_type_event_guarantees.json`.

### PBD + 농장+ — 병합 패치로 함께 쓰기 가능

- 같은 경로 겹침: 목록 파일 1개, 정의·편성·기타 데이터 1개, 무해(같은 내용) 0개, 원본 사본이 상대 변경을 되돌리는 파일 1개(확인).
- 같은 id: 다른 정의 없음 / 같은 정의(무해) 0개(확인).
- 겹치는 영웅·몬스터 폴더 1개: monsters/corpse_large.
- 목록 파일: `campaign/town_events/town_events.quest_type_event_guarantees.json`.

### LLE + 농장+ — 병합 패치로 함께 쓰기 가능

- 같은 경로 겹침: 목록 파일 1개, 정의·편성·기타 데이터 0개, 무해(같은 내용) 0개, 원본 사본이 상대 변경을 되돌리는 파일 0개(확인).
- 같은 id: 다른 정의 없음 / 같은 정의(무해) 0개(확인).
- 겹치는 영웅·몬스터 폴더 0개.
- 목록 파일: `campaign/town_events/town_events.quest_type_event_guarantees.json`.

### Vermintide + 농장+ — 병합 패치로 함께 쓰기 가능

- 같은 경로 겹침: 목록 파일 1개, 정의·편성·기타 데이터 0개, 무해(같은 내용) 0개, 원본 사본이 상대 변경을 되돌리는 파일 0개(확인).
- 같은 id: 다른 정의 없음 / 같은 정의(무해) 0개(확인).
- 겹치는 영웅·몬스터 폴더 1개: monsters/corpse_large.
- 목록 파일: `campaign/town_events/town_events.quest_type_event_guarantees.json`.

### PBD + Nightmare — 모드 목록 순서 지정 필요

- 같은 경로 겹침: 목록 파일 0개, 정의·편성·기타 데이터 76개, 무해(같은 내용) 177개, 원본 사본이 상대 변경을 되돌리는 파일 5개(확인).
- 같은 id: buff 56, effect 6, trinket 79 / 같은 정의(무해) 1166개(확인).
- 겹치는 영웅·몬스터 폴더 78개: monsters/ancestor_heart, monsters/bloated_corpse, monsters/brigand_blood, monsters/brigand_cannon, monsters/brigand_cutthroat, monsters/brigand_fuseman, monsters/brigand_fusilier, monsters/brigand_hunter.

## 4. 기존 기록 정정

- PBD↔Nightmare buff id 1,221개 겹침(12-19 기록)은 1,165개가 같은 정의(같은 사본)라 무해하고, 실제로 정의가 다른 것은 buff 56·trinket 79·effect 6개다. 등급은 '높음'에서 '모드 목록 순서 지정 필요'로 낮춘다(확인).
- LLE↔PBD는 여전히 가장 심하다: 목록 파일 8개(quirk_library·camping_skills·rules·plot_quests·town_events 등)가 통째로 겹치고, quirk 91개·camping skill 41개가 서로 다르게 정의돼 자동 병합이 안 된다(확인).

## 5. 모드 매니저에 넣을 데이터

- `compat_overhaul.json`: 쌍마다 판정, 통계, 목록 파일 병합 가능성, 겹치는 폴더, 문제 목록(종류·파일 종류·경로·상태·심각도·해결법).
- `compat_rules.json`: 검사 규칙 9개(아래). 모드 매니저는 사용자가 켠 모드와 모드 목록 순서를 받아 이 규칙으로 경고하고, 이긴 쪽을 보여 준다.
- 화면 제안(도구 > 모드 관리): 켠 모드 목록 옆에 쌍별 기호(✖▲●○), 클릭하면 문제 목록과 '누가 이기는지', 목록 파일은 '병합 패치 만들기' 버튼(병합 가능할 때만)으로 이어진다. 병합 패치 생성 기능은 모드 제작(요구사항 2) 쪽에서 만든다.

## 6. 한계

- 정적 비교다. 같은 경로 파일은 해시로, 같은 id는 정의 내용 해시로 비교했다. darkest 정의 파일 안의 필드 단위 차이와 실제 게임 결과는 보지 않았다(미확인).
- BM02·03·05·06·07은 12-08~09 분석 당시의 선언 목록(jsonl)을 썼다. camping_skills 등 일부 목록은 그 목록에 없으면 병합 판단에서 빠진다.
