# Hero Skin Viewer 1.5 — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 지도·편의·UI, 형태 혼합, 모드 종류 추가 + 4, 설치 위치 mods, 파일 2개 0.3 MB(카드 자동 판정, 확인).
- 영웅 정보창 확대·모션 미리보기 DLL 모드다(모드 종류 4). 데이터는 오디오 연결 json 1개뿐이고, C 소스와 .inc 파일이 함께 들어 있다(확인).
- README 기준 대상은 DD1 빌드 28385 Windows 64비트, DDModLoader 필요, DD Mod Lib 개별 DLL에는 의존하지 않는다(확인: 동봉 문서).
- 충돌(설치 표본 간): 설치 표본 중 겹침 없음.

## 7. 리소스

DLL 1개와 오디오 연결 json 1개가 전부다(확인).
- 필수 수치(확인): 이미지 추가 0·덮어쓰기 0(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 0(같은 사본 0), 오디오 뱅크 0·오디오 연결 json 1, 영상 0, DLL 1, darkest 데이터 추가 0·덮어쓰기 0(같은 사본 0), json 데이터 추가 0·덮어쓰기 0, 현지화 0. 파일별 목록: `other_mod_metrics.json`의 OM_hero_skin_viewer.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 0개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 0개), 원본에 없는 새 경로 2개(확인).
- `audio/hero_skin_viewer.town.load_order.json`은 마을에서 영웅 사운드 뱅크를 읽게 한다(README 설명, 추정). 원본 파일은 덮어쓰지 않는다.
- 실제 DLL은 `mods/Hero Skin Viewer 1.5/mods/Hero_Skin_Viewer_1_5/` 안에 있다. README는 게임의 `mods/` 바로 아래에 `Hero_Skin_Viewer_1_5` 폴더를 복사하라고 안내하므로, 지금 위치는 배포 ZIP 구조째 한 단계 더 들어가 있다(확인: 경로). 게임 데이터 모드는 `mods/<모드>/` 바로 아래만 인식한다(mod-load-rules, 사용자 확인).

## 8. 확인 필요

- 지금 위치에서 DDModLoader가 DLL을 찾는지, 게임이 오디오 연결 json을 읽는지(실행 필요). 안 되면 안쪽 폴더를 mods/ 바로 아래로 옮기는 안내가 필요하다.
