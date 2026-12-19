# Lustiest Lair: Expanded UI Overhaul (LLE UI) — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 지도·편의·UI, 형태 데이터, 모드 종류 추가 + 1, 설치 위치 mods, 파일 558개 55.1 MB(카드 자동 판정, 확인).
- LLE용 UI 교체 모드다. 화면 이미지 502개를 덮어쓰고 레이아웃 darkest 12개를 바꾼다(확인). 영웅·몬스터 데이터는 바꾸지 않는다.
- 충돌(설치 표본 간): Pitch Black Dungeon 중간(같은 경로 35); Lustiest Lair Expanded v1.8.7 중간(같은 경로 117); BR 내장: Visual Intensity 중간(같은 경로 27); Vermintide 낮음(같은 경로 14).

## 7. 리소스

UI 이미지 교체가 중심이고, 레이아웃 파일로 패널 배치를 함께 바꾼다(확인).
- 필수 수치(확인): 이미지 추가 35·덮어쓰기 502(그중 원본과 같은 사본 37), Spine 추가 0·덮어쓰기 5(같은 사본 5), 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 0·덮어쓰기 12(같은 사본 1), json 데이터 추가 0·덮어쓰기 0, 현지화 0. 파일별 목록: `other_mod_metrics.json`의 OM_lle_ui.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 523개(그중 원본과 바이트까지 같은 사본 48개, 실제로 바뀌는 것 475개), 원본에 없는 새 경로 35개(확인).
- 바뀐 레이아웃(DD1 대비 차이 줄 수): colours/base.colours 148, shared/character/character.layout 120, shared/hero/hero.layout 34, panel.monster 26, resistance.layout 24, town.layout 24, panel.hero 10, quirk.layout 8, raid_results.layout 4, raid.lighting 4, resolve_level_bar.anim 2, realm_inventory.layout 0(같은 내용)(확인).
- heroes/ 아래 16개 영웅 폴더와 dollmaid 폴더에 UI용 이미지만 넣는다. dollmaid는 LLE 영웅이라 LLE 의존 후보다(추정).

## 8. 확인 필요

- LLE 없이 dollmaid 이미지가 문제를 일으키는지(실행 필요).
- PBD·BR Visual Intensity와 같은 경로 이미지가 겹친다(모드 목록 위 모드가 이김).
