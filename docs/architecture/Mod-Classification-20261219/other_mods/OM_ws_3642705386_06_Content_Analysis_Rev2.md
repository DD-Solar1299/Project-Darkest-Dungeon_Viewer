# Little bandits (Workshop 3642705386) — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 외형·리소스, 형태 리소스 전용, 모드 종류 1, 설치 위치 mods, 파일 93개 21.5 MB(카드 자동 판정, 확인).
- 도적(brigand_blood·cutthroat·fusilier A~C) 외형 교체 모드다. info·art darkest 18개는 DD1 원본과 바이트까지 같은 사본이라, 실제로 바뀌는 것은 Spine·이미지뿐이다(확인).
- 충돌(설치 표본 간): Pitch Black Dungeon 중간(같은 경로 27); Elite bandit change 낮음(같은 경로 9).

## 7. 리소스

도적 3계열 9개 변형의 Spine과 이미지만 실제로 바뀐다(확인).
- 필수 수치(확인): 이미지 추가 0·덮어쓰기 32(그중 원본과 같은 사본 10), Spine 추가 0·덮어쓰기 22(같은 사본 8), 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 0·덮어쓰기 18(같은 사본 18), json 데이터 추가 0·덮어쓰기 0, 현지화 0. 파일별 목록: `other_mod_metrics.json`의 OM_ws_3642705386.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 93개(그중 원본과 바이트까지 같은 사본 44개, 실제로 바뀌는 것 49개), 원본에 없는 새 경로 0개(확인).
- 같은 사본 darkest 18개는 효과가 없지만, 다른 모드가 같은 몬스터 info를 바꾸면 모드 목록 순서에 따라 그 변경을 되돌린다(PBD와 같은 경로 27개, 확인: 경로, 추정: 영향).

## 8. 확인 필요

- PBD 위에 두면 PBD의 도적 수치 변경이 원본으로 돌아가는지(실행 필요).
