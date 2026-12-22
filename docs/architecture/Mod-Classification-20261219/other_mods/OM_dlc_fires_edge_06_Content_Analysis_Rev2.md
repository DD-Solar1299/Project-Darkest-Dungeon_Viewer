# Fire's Edge (공식 DLC, 비교 기준) — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 공식 DLC(참고), 형태 데이터, 모드 종류 추가 + 1 + 3, 설치 위치 dlc/4964110_fires_edge, 파일 580개 62.7 MB(카드 자동 판정, 확인).
- 공식 DLC다. 분류 대상이 아니라 공식 추가형 작성법의 기준으로 넣었다. features/duelist·runaway·fires_edge 구조를 쓰고, 원본 파일은 덮어쓰지 않는다(starting_roster.darkest·localization.bat·preview_icon.png는 DLC마다 두는 같은 이름 파일, 확인).
- 기존 기록의 450파일은 집계 기준 차이로 보이며, 이번 목록은 584개(메타 1 제외 583)다(확인).
- 충돌(설치 표본 간): Pitch Black Dungeon 낮음(같은 경로 1); Lustiest Lair Expanded v1.8.7 낮음(같은 경로 1).

## 1. 영웅

새 영웅 2명(duelist, runaway)을 추가형 파일로 넣는다(확인).
- duelist: 전투 스킬 수 7(anticipation, coup_de_grace, disengage, feint, fleche, the_boot, touche), DD1과 같은 id 0, mode 2개 (stance_aggressive, stance_defensive)(확인, `other_mod_metrics.json`의 heroes).
- runaway: 전투 스킬 수 7(backdraft, controlled_burn, firefly, hearthlight, ransack, run_and_hide, searing_strike), DD1과 같은 id 0, mode 0개(확인, `other_mod_metrics.json`의 heroes).
- 장신구 25개(uncommon 7, rare 6, very_rare 6, common 4, runaway 2), 마을 이벤트 9개(the_fires_edge, tangible_legacy 등)(확인).

## 4. 전투 체계

화상(burn)·발화 계열 규칙과 효과 필드를 추가한다(확인).
- 필수 수치(확인): 기상·붕괴 신규 0, rules 변경 0, 고유 상태(actor_dot) 0, 효과 121개, 버프 146개, DD1에 없는 buff stat 5(hp_dot_burn_decay_percent, hp_dot_heal, hp_heal_dot_duration_received_percent, stealth, wildfire_apply_adjacent_targets)·rule 5(any_is_burning, has_buff, negative_quirk_above, quest_uses_remaining_above, stress_below)·Effect 필드 16(bonus_action_next_turn, can_apply_on_corpse, controlled_burn_amount, controlled_burn_duration, cure_burn, destroy_trinket, gain_random_quirk_negative, gain_random_quirk_positive_percentage, gain_random_trinket, gain_trinket, guaranteed_town_event, is_in_inventory, is_trigger_effect, requires_kill_target, trigger_limit_maximum_increase, trigger_limit_minimum_increase). 목록: `other_mod_metrics.json`의 OM_dlc_fires_edge.new_fields.
- 위 값은 이번 기준선(Fire's Edge 제외) 대비 신규다. 실제 설치본에는 Fire's Edge가 있으므로, 다른 모드가 이 값을 써도 '원본 미사용'(종류 3)이 아니다(확인: 기준선 설정).

## 7. 리소스

이미지·Spine·현지화 추가가 대부분이다(확인).
- 필수 수치(확인): 이미지 추가 366·덮어쓰기 4(그중 원본과 같은 사본 1), Spine 추가 57·덮어쓰기 0(같은 사본 0), 오디오 뱅크 2·오디오 연결 json 2, 영상 0, DLL 0, darkest 데이터 추가 10·덮어쓰기 1(같은 사본 0), json 데이터 추가 43·덮어쓰기 0, 현지화 36. 파일별 목록: `other_mod_metrics.json`의 OM_dlc_fires_edge.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 4개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 4개), 원본에 없는 새 경로 576개(확인).

## 8. 확인 필요

- 없음(공식 기준).
