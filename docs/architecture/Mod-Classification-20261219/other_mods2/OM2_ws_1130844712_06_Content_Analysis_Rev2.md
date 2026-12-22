# Amphitheater District Mod [ws_1130844712] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 지역·콘텐츠 추가 / 마을 건물 추가, 형태 데이터, 모드 종류 추가, 출처 Workshop 1130844712, 파일 22개 0.2 MB(카드 자동 판정, 확인).
- 1차 자동 판정은 '지도·편의·UI'였고 규칙 보정 2(세부 유형·의존 판정)로 바뀌었다(확인: `mod_cards_v3.json`의 보정 신호).
- 충돌(설치 표본 간): Amphitheater 추가 건물 모드 [nm_045] 낮음(같은 경로 7).

## 6. 마을

마을 건물(구역)·이벤트를 더하거나 바꾼다(확인).
- 필수 수치(확인): 새 구역 건물 1개(amphitheater: 비용 gold 3500, portrait 35, blueprint 1), 원본 건물 파일 변경 0개, 마을 이벤트 0개, 건물 비용 변경 0건. 파일: `campaign/town/districts/temptress.districts_districts.json`
- DD1 원본 대비: 구역(district) 건물은 원본 마을 건물을 바꾸지 않고 빈 자리에 더한다(확인: 파일 이름 *.districts_districts.json, 원본 4개 구역과 같은 방식).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 1·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 1·덮어쓰기 0, 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 0·덮어쓰기 0(같은 사본 0), json 데이터 추가 3·덮어쓰기 0, 현지화 14. 목록: `other_metrics_v2.json`의 OM2_ws_1130844712.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 0개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 0개), 원본에 없는 새 경로 22개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
