# 유물수집상 리워크 [nm_023] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 밸런스·난이도 / 영웅 조정, 형태 데이터, 모드 종류 추가 + 1, 출처 로컬 모음(노말 모드모음): 01_3_antirework, 파일 2개 0.0 MB(카드 자동 판정, 확인).
- 1차 자동 판정은 '지도·편의·UI'였고 규칙 보정 2(세부 유형·의존 판정)로 바뀌었다(확인: `mod_cards_v3.json`의 보정 신호).
- 충돌(설치 표본 간): Pitch Black Dungeon 낮음(같은 경로 1); Lustiest Lair Expanded v1.8.7 낮음(같은 경로 1).

## 1. 영웅

원본 영웅을 바꾸거나 다른 모드 영웅을 고친다(확인).
- antiquarian: 전투 스킬 수 7(cower, festering_vapours, flashpowder, fortifying_vapours, invigorating_vapours, kris_stab, protect_me), 원본 영웅 id(덮어쓰기)이라 DD1과 같은 id 1, mode 0개(확인, `other_metrics_v2.json`의 heroes).
- DD1 원본 영웅 info를 덮어쓰는 것: antiquarian, 원본 영웅 폴더에 파일만 더하는 것: 0개(확인).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 0, 효과 24개, 버프 0개, DD1에 없는 buff stat 0(없음)·rule 0(없음)·Effect 필드 0(없음). 목록: `other_metrics_v2.json`의 OM2_nm_023.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 0·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 0, 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 1·덮어쓰기 1(같은 사본 0), json 데이터 추가 0·덮어쓰기 0, 현지화 0. 목록: `other_metrics_v2.json`의 OM2_nm_023.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 1개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 1개), 원본에 없는 새 경로 1개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
