# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

기준: 기존 BM02~07의 요구사항 검토 방식(인계서가 허용한 family만 인용, 새 REQ/AC/TV ID·승인 링크 생성 없음).

- V3 MA/DRE/GSE/MTL/AMM 후보: 독립 제품 소스를 base와 별개 namespace로 다루는 source-qualified identity, 내장 모드(mods/)의 owner 구분, 같은 상대경로 덮어쓰기 후보와 실제 로드 우선순위 분리, DSON 바이너리를 .json 확장자로 가진 파일의 진단 보존.
- V4 DUN/SYS/STY/THM/COM 후보: 감염 진행 시퀀스, 로스터 전염, Treated/Untreated 질병 단계, 소속 기벽, Actor DoT, 시체 크기 변형, hall/room Mash 확장, 전용 통화.
- 프로그램 요구사항 1~7과의 정식 연결: 요구사항 원문(1~7) 사본이 이 작업 폴더에 없어 정식 매핑을 만들지 않았다. 원문을 받으면 23의 기준표와 함께 연결한다.

T01~T10 게이트 자동 PASS 없음. A06 실제 사용자 Save 미접근. 기존 risks/rights OPEN 유지.
