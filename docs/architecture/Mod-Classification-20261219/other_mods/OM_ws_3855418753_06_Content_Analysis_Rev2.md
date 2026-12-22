# Elite bandit change (Workshop 3855418753) — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 외형·리소스, 형태 리소스 전용, 모드 종류 1, 설치 위치 mods, 파일 115개 54.2 MB(카드 자동 판정, 확인).
- 도적 9계열(barrel, blood, cannon, cutthroat, fuseman, fusilier, hunter, raider, sapper)의 Spine과 이미지만 덮어쓰는 순수 외형 모드다(확인). 데이터 파일은 없다.
- 충돌(설치 표본 간): Little bandits 낮음(같은 경로 9).

## 7. 리소스

데이터 없이 리소스만 덮어쓴다(확인).
- 필수 수치(확인): 이미지 추가 0·덮어쓰기 42(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 37(같은 사본 0), 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 0·덮어쓰기 0(같은 사본 0), json 데이터 추가 0·덮어쓰기 0, 현지화 0. 파일별 목록: `other_mod_metrics.json`의 OM_ws_3855418753.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 115개(그중 원본과 바이트까지 같은 사본 1개, 실제로 바뀌는 것 114개), 원본에 없는 새 경로 0개(확인).
- Little bandits와 같은 경로 9개가 겹친다. 둘 다 쓰면 모드 목록 위 모드의 외형이 보인다(확인: 경로, 규칙은 GR-LAB 실측).

## 8. 확인 필요

- 없음(외형만).
