# 「神子」Divine Child [dv_007] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 영웅 추가, 형태 데이터, 모드 종류 추가 + 1 + 2 + 3, 출처 로컬 모음(데오볼렌테): EosHitomi, 파일 162개 33.7 MB(카드 자동 판정, 확인).
- 충돌(설치 표본 간): 핏빛 궁정 + (던전 모드) [nm_059] 낮음(같은 경로 2); 폭파광 (영웅 모드) [nm_069] 낮음(같은 경로 2); 통합 한글화 [nm_001] 낮음(같은 경로 2); 톱사냥꾼 (영웅 모드) [nm_102] 낮음(같은 경로 2) 외 43개.

## 1. 영웅

새 영웅을 heroes/<id>/ 폴더와 추가형 파일로 넣는다(확인).
- EosHitomi: 전투 스킬 수 8(EosHitomi_attackFinale, EosHitomi_attackOne, EosHitomi_attackThree, EosHitomi_attackTwo, EosHitomi_bloom, EosHitomi_heal, EosHitomi_hit, EosHitomi_poison), DD1에 없는 새 id이라 DD1과 같은 id 0, mode 3개 (EosHitomi_A, EosHitomi_B, EosHitomi_C)(확인, `other_metrics_v2.json`의 heroes).
- DD1 원본 영웅 info를 덮어쓰는 것: 없음, 원본 영웅 폴더에 파일만 더하는 것: 0개(확인).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 3개(신규·변경 3), rules 변경 0, 고유 상태(actor_dot) 0, 효과 137개, 버프 283개, DD1에 없는 buff stat 5(hp_dot_bleed_amount_percent, hp_dot_bleed_amount_received_percent, hp_dot_poison, hp_dot_poison_amount_percent, hp_dot_poison_amount_received_percent)·rule 0(없음)·Effect 필드 1(hp_dot_heal). 목록: `other_metrics_v2.json`의 OM2_dv_007.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): trait 1(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 84·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 24·덮어쓰기 0, 오디오 뱅크 1·오디오 연결 json 2, 영상 0, DLL 0, darkest 데이터 추가 6·덮어쓰기 2(같은 사본 1), json 데이터 추가 14·덮어쓰기 0, 현지화 3. 목록: `other_metrics_v2.json`의 OM2_dv_007.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 2개(그중 원본과 바이트까지 같은 사본 1개, 실제로 바뀌는 것 1개), 원본에 없는 새 경로 160개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
