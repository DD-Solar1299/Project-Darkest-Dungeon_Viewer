# BR 내장: Faster Scouting — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 지도·편의·UI, 형태 데이터, 모드 종류 1, 설치 위치 mods, 파일 1개 0.0 MB(카드 자동 판정, 확인).
- Black Reliquary에 들어 있는 편의 모드다. 지도 패널 `scripts/layout/panel.map.darkest` 1개를 덮어써 정찰 표시 속도를 올린다(확인).
- 충돌(설치 표본 간): 설치 표본 중 겹침 없음.

## 7. 리소스

설정 파일 1개만 바꾸는 편의 모드다(확인).
- 필수 수치(확인): 이미지 추가 0·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 0(같은 사본 0), 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 0·덮어쓰기 1(같은 사본 0), json 데이터 추가 0·덮어쓰기 0, 현지화 0. 파일별 목록: `other_mod_metrics.json`의 OM_br_fasterscouting.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 1개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 1개), 원본에 없는 새 경로 0개(확인).
- BR·DD1 원본 대비: fog_of_war `.maximum_total_reveal_time` 2.0→1.5, `.time_between_reveals` 0.4→0.1, `.tile_reveal_time` 0.4→0.1(확인). DD1에서도 같은 파일이라 그대로 쓸 수 있다(추정).

## 8. 확인 필요

- 없음.
