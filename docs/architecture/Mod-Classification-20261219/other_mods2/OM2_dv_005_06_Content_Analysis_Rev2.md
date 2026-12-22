# 「花间诗剑」The Flowery Poet Class [dv_005] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 영웅 추가, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(데오볼렌테): 300 chiyofox 1.6, 파일 180개 40.1 MB(카드 자동 판정, 확인).
- 충돌(설치 표본 간): 「哈比」Habi Class [dv_016] 낮음(같은 경로 7); 「灾厄」Scourge Class [dv_004] 낮음(같은 경로 5); Marvin Seo Mods: Shared Assets [ws_1907321071] 낮음(같은 경로 5); 화약사냥꾼 (영웅 모드) [nm_096] 낮음(같은 경로 4) 외 57개.

## 1. 영웅

새 영웅을 heroes/<id>/ 폴더와 추가형 파일로 넣는다(확인).
- chiyofox: 전투 스킬 수 14(chiyofox_Skill_1, chiyofox_Skill_10, chiyofox_Skill_11, chiyofox_Skill_12, chiyofox_Skill_13, chiyofox_Skill_14, chiyofox_Skill_2, chiyofox_Skill_3, chiyofox_Skill_4 …), DD1에 없는 새 id이라 DD1과 같은 id 0, mode 11개 (chiyofox_A, chiyofox_A2, chiyofox_B, chiyofox_B1, chiyofox_B2, chiyofox_B3)(확인, `other_metrics_v2.json`의 heroes).
- DD1 원본 영웅 info를 덮어쓰는 것: 없음, 원본 영웅 폴더에 파일만 더하는 것: 0개(확인).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 2개(신규·변경 2), rules 변경 0, 고유 상태(actor_dot) 0, 효과 545개, 버프 787개, DD1에 없는 buff stat 5(ambush_chance, hp_dot_bleed_amount_percent, hp_dot_heal, quirk_tag_evolution_duration, riposte)·rule 1(activated_last)·Effect 필드 3(daze, dotPosion, uncontrol). 목록: `other_metrics_v2.json`의 OM2_dv_005.new_fields.
- Darkest.exe 목록에 없는 값(오타·무효 후보, 종류 3에서 뺌): dotPosion(확인).
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 96·덮어쓰기 3(그중 원본과 같은 사본 2), Spine 추가 26·덮어쓰기 0, 오디오 뱅크 1·오디오 연결 json 2, 영상 0, DLL 0, darkest 데이터 추가 6·덮어쓰기 0(같은 사본 0), json 데이터 추가 12·덮어쓰기 2, 현지화 2. 목록: `other_metrics_v2.json`의 OM2_dv_005.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 4개(그중 원본과 바이트까지 같은 사본 4개, 실제로 바뀌는 것 0개), 원본에 없는 새 경로 176개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
