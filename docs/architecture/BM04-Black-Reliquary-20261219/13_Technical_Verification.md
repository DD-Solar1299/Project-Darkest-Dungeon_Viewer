# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

상태 분리:

- 원본 무결성: 분석 후 전체 재해시 PASS_NO_DRIFT (BR 15,091 / Base 18,770 파일).
- 독립 교차검증: 별도 스크립트(BM04_BR_inventory_20261219)의 해시와 불일치 0.
- 정적 데이터 검사: final_validation.json.
- 엔진·제품: NOT_RUN. 게임·exe·dll·vbs·js·bat·셰이더를 실행하지 않았다.

실행한 것은 신뢰된 Python 정적 reader(BM01 계보 parser, Spine/FMOD 정적 reader)와 이번 작업에서 작성한 스크립트뿐이다. 추가 기술 검증(로드 우선순위, 내장 모드 활성화 순서, 감염 진행 주차, 전염 확률, Actor DoT 지속, FMOD 재생, Spine 렌더)은 격리 프로필·일회용 Save·정확 build 고정 환경에서 별도로 진행해야 한다.
