# 속도 증가 모드 [nm_004] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 지도·편의·UI / 편의·규칙, 형태 데이터, 모드 종류 추가 + 1, 출처 로컬 모음(노말 모드모음): 01_0_FasterDungeon, 파일 11개 0.0 MB(카드 자동 판정, 확인).
- 추가형 `shared/combat_speed.rules.json`(time_scale_combat 1.8, DD1 1.0)과 fasterwalking.rules.json으로 전투·이동 속도를 올린다(확인). BR 내장 Faster Walking과 같은 계열이다(추정).
- 충돌(설치 표본 간): BR 내장: Faster Walking 높음(같은 경로 1, 통째 겹침 shared/fasterwalking.rules.json); BR 내장: Faster Scouting 낮음(같은 경로 1).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 0·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 0, 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 0·덮어쓰기 2(같은 사본 0), json 데이터 추가 6·덮어쓰기 0, 현지화 0. 목록: `other_metrics_v2.json`의 OM2_nm_004.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 5개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 5개), 원본에 없는 새 경로 6개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
