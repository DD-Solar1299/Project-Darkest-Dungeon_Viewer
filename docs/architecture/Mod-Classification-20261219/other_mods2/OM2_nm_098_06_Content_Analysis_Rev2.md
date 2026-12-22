# 단장 (영웅 모드) [nm_098] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 영웅 추가, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(노말 모드모음): 05_ringmaster, 파일 382개 37.9 MB(카드 자동 판정, 확인).
- 충돌(설치 표본 간): 영웅 스킨 모드 [nm_035] 중간(같은 경로 86); 톱사냥꾼 (영웅 모드) [nm_102] 낮음(같은 경로 6); 천문학자 (영웅 모드) [nm_107] 낮음(같은 경로 6); 영생자 (영웅 모드) [nm_078] 낮음(같은 경로 6) 외 69개.

## 1. 영웅

새 영웅을 heroes/<id>/ 폴더와 추가형 파일로 넣는다(확인).
- ringmaster: 전투 스킬 수 7(barry_leon, fan_favourite, flummox, grand_entrance, kneel, last_laugh, take_a_bow), DD1에 없는 새 id이라 DD1과 같은 id 0, mode 1개 (ringmaster_mode)(확인, `other_metrics_v2.json`의 heroes).
- DD1 원본 영웅 info를 덮어쓰는 것: 없음, 원본 영웅 폴더에 파일만 더하는 것: 0개(확인).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 2개(신규·변경 2), rules 변경 0, 고유 상태(actor_dot) 5 (ringmaster_fan_favourite_actordot_1, ringmaster_fan_favourite_actordot_2, ringmaster_fan_favourite_actordot_3, ringmaster_fan_favourite_actordot_4), 효과 155개, 버프 488개, DD1에 없는 buff stat 7(heartattack_stress_heal_percent, hp_dot_bleed_amount_percent, hp_dot_poison_amount_percent, hp_heal_amount, ignore_guard, quirk_tag_evolution_duration)·rule 3(activated_first, activated_last, target_hpbelow)·Effect 필드 1(individual_target_actor_rolls). 목록: `other_metrics_v2.json`의 OM2_nm_098.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 236·덮어쓰기 3(그중 원본과 같은 사본 0), Spine 추가 34·덮어쓰기 0, 오디오 뱅크 2·오디오 연결 json 5, 영상 0, DLL 0, darkest 데이터 추가 5·덮어쓰기 2(같은 사본 2), json 데이터 추가 17·덮어쓰기 2, 현지화 14. 목록: `other_metrics_v2.json`의 OM2_nm_098.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 6개(그중 원본과 바이트까지 같은 사본 4개, 실제로 바뀌는 것 2개), 원본에 없는 새 경로 376개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
