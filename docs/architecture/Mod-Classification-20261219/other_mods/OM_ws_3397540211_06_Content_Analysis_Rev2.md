# Immersive Weald Backgrounds (Workshop 3397540211) — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 외형·리소스, 형태 데이터, 모드 종류 추가 + 1, 설치 위치 mods, 파일 122개 75.2 MB(카드 자동 판정, 확인).
- 숲(weald) 지역 배경 교체 모드다. 배경 이미지 54개를 덮어쓰고 68개를 더하며, 통로 배경 움직임 설정 `dungeons/weald/dungeon_animations.darkest`를 새로 넣는다(확인).
- 충돌(설치 표본 간): Pitch Black Dungeon 낮음(같은 경로 1); Lustiest Lair: Expanded UI Overhaul 낮음(같은 경로 6); Lustiest Lair Expanded v1.8.7 낮음(같은 경로 1); BR 내장: Visual Intensity 낮음(같은 경로 6).

## 7. 리소스

숲 배경 이미지와 배경 움직임 설정만 바꾸는 외형 모드다(확인).
- 필수 수치(확인): 이미지 추가 68·덮어쓰기 54(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 0(같은 사본 0), 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 1·덮어쓰기 0(같은 사본 0), json 데이터 추가 0·덮어쓰기 0, 현지화 0. 파일별 목록: `other_mod_metrics.json`의 OM_ws_3397540211.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 53개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 53개), 원본에 없는 새 경로 69개(확인).
- dungeon_animations.darkest는 DD1 원본에 없는 파일 이름이다(`corridor_animation_data_N` 블록, 배경·중경·전경 이동 값). 엔진이 읽는 이름인지는 Darkest.exe 대조가 필요하다(미확인).

## 8. 확인 필요

- dungeon_animations.darkest가 실제로 적용되는지(실행 필요).
