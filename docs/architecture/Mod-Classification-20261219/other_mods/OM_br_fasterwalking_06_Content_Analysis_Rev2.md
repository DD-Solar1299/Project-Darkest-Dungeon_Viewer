# BR 내장: Faster Walking — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 지도·편의·UI, 형태 데이터, 모드 종류 추가, 설치 위치 mods, 파일 1개 0.0 MB(카드 자동 판정, 확인).
- 이동 속도 편의 모드다. `shared/fasterwalking.rules.json` 추가형 파일 1개로 원정 이동 속도를 바꾼다(확인).
- 충돌(설치 표본 간): 설치 표본 중 겹침 없음.

## 7. 리소스

규칙 추가 파일 1개뿐이다(확인).
- 필수 수치(확인): 이미지 추가 0·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 0(같은 사본 0), 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 0·덮어쓰기 0(같은 사본 0), json 데이터 추가 1·덮어쓰기 0, 현지화 0. 파일별 목록: `other_mod_metrics.json`의 OM_br_fasterwalking.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 0개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 0개), 원본에 없는 새 경로 1개(확인).
- DD1 rules.json 대비: m_MaxForwardSpeed 400→600, m_MaxReverseSpeed 200→400(확인). `<이름>.rules.json` 접미사 추가형은 DLC의 crimson_court.rules.json·com.rules.json과 같은 형식이다(확인: 파일 이름, 추정: 병합 방식).

## 8. 확인 필요

- rules 추가형 파일이 키 단위로 병합되는지(실행 필요).
