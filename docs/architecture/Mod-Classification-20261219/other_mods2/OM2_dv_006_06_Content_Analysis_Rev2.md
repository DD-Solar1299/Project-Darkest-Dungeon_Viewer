# Astralaria Beta Component: Main Page [dv_006] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 외형·리소스 / 마을 화면, 형태 데이터, 모드 종류 1, 출처 로컬 모음(데오볼렌테): Astralaria Beta Component_ Main Page 1.0, 파일 150개 70.6 MB(카드 자동 판정, 확인).
- Eos 계열 영웅 모드의 '메인 페이지' 구성 요소로, 마을 건물·마을 이벤트 이미지를 바꾸는 마을 이미지 모드다(확인: fx/town_* 폴더). 동봉 Readme는 Eos_MainPage를 일반 설치하고 다른 구성 요소는 그 폴더에 덮어쓰라고 안내한다(확인).
- NSFWContent/ 선택 구성 요소는 분석에서 뺐다(확인: 폴더 이름). 이전에 요청한 '마을 이미지 수정 모드' 표본으로 쓸 수 있다(추정).
- 충돌(설치 표본 간): Black Reliquary 타운 모드 [nm_043] 중간(같은 경로 150); Lustiest Lair: Expanded UI Overhaul 중간(같은 경로 45); Pitch Black Dungeon 낮음(같은 경로 13); 자매 (영웅 모드) [nm_104] 낮음(같은 경로 1) 외 7개.

## 7. 리소스

마을 화면 이미지(fx/town_*)와 레이아웃 1개가 대부분이다(확인).
- 필수 수치(확인): 이미지 추가 0·덮어쓰기 79(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 35, 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 0·덮어쓰기 1(같은 사본 0), json 데이터 추가 0·덮어쓰기 1, 현지화 0. 목록: `other_metrics_v2.json`의 OM2_dv_006.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 150개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 150개), 원본에 없는 새 경로 0개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
