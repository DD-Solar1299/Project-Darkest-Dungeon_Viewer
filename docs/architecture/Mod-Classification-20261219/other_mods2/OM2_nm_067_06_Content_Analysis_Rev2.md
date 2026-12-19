# 흑위병 (영웅모드) [nm_067] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 영웅 추가, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(노말 모드모음): 05_blackguard, 파일 287개 44.1 MB(카드 자동 판정, 확인).
- 충돌(설치 표본 간): 영웅 스킨 모드 [nm_035] 중간(같은 경로 22); 파수꾼 (영웅 모드) [nm_087] 낮음(같은 경로 4); 방랑자 (영웅 모드) [nm_113] 낮음(같은 경로 4); 돌격대 (영웅 모드) [nm_066] 낮음(같은 경로 4) 외 63개.

## 1. 영웅

새 영웅을 heroes/<id>/ 폴더와 추가형 파일로 넣는다(확인).
- blackguard: 전투 스킬 수 7(bg_blearing, bg_deathgrip, bg_gravecall, bg_inexorable, bg_lifesteal, bg_relinquish, bg_sunder), DD1에 없는 새 id이라 DD1과 같은 id 0, mode 0개(확인, `other_metrics_v2.json`의 heroes).
- DD1 원본 영웅 info를 덮어쓰는 것: 없음, 원본 영웅 폴더에 파일만 더하는 것: 0개(확인).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 0, 효과 125개, 버프 258개, DD1에 없는 buff stat 1(hp_dot_bleed_amount_percent)·rule 0(없음)·Effect 필드 2(combat_stat_buff_1, individual_target_actor_rolls). 목록: `other_metrics_v2.json`의 OM2_nm_067.new_fields.
- Darkest.exe 목록에 없는 값(오타·무효 후보, 종류 3에서 뺌): combat_stat_buff_1(확인).
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 129·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 38·덮어쓰기 0, 오디오 뱅크 1·오디오 연결 json 3, 영상 0, DLL 0, darkest 데이터 추가 32·덮어쓰기 0(같은 사본 0), json 데이터 추가 14·덮어쓰기 3, 현지화 14. 목록: `other_metrics_v2.json`의 OM2_nm_067.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 3개(그중 원본과 바이트까지 같은 사본 3개, 실제로 바뀌는 것 0개), 원본에 없는 새 경로 284개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
