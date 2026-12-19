# BR 내장: Visual Intensity — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 외형·리소스, 형태 리소스 전용, 모드 종류 추가 + 1, 설치 위치 mods, 파일 29개 0.4 MB(카드 자동 판정, 확인).
- BR의 던전 이미지 밝기·강도 조정용 외형 모드로 보인다. 던전 이미지 24개 덮어쓰기와 2개 추가, 기타 리소스 3개 덮어쓰기다(확인: 경로, 추정: 목적).
- 충돌(설치 표본 간): Lustiest Lair: Expanded UI Overhaul 중간(같은 경로 27); Immersive Weald Backgrounds 낮음(같은 경로 6).

## 7. 리소스

이미지만 바꾼다(확인).
- 필수 수치(확인): 이미지 추가 2·덮어쓰기 28(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 0(같은 사본 0), 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 0·덮어쓰기 0(같은 사본 0), json 데이터 추가 0·덮어쓰기 0, 현지화 0. 파일별 목록: `other_mod_metrics.json`의 OM_br_visual_intensity.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 27개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 27개), 원본에 없는 새 경로 2개(확인).
- DD1 원본과 같은 경로를 덮어써서 DD1에 켜도 이미지가 바뀐다. LLE UI와 같은 경로 27개가 겹친다(확인).

## 8. 확인 필요

- 없음(외형만).
