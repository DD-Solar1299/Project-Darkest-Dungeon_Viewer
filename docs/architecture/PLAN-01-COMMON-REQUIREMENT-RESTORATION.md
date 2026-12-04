# Common requirement preservation
## 2026-12-04 — 기존 공통 확정 요구사항 보존 보완 (REM-01/02/08)
근거: [01.02 공통 요구사항](https://app.notion.com/p/40fc68f5db4c800bb5f7d7c5df8a50af), [REQ-COM-002](https://app.notion.com/p/418c68f5db4c81368988e0e6378cd8a8). 사용자 요청에 따라 기존 승인 기능을 현행 Master에 명시한다. 아래 CG-R 식별자는 이번 추적용이며 기존 ID 대체 아님.
| 추적 ID | 요구사항 | 수락 기준 (미검증) |
|---|---|---|
| CG-R01 | 내부 Program Guide / Help: 시작·Source 경로·Sidebar·검색/정렬/필터·Viewer·Workspace/Custom Mod·Import/복사·경로/오류·번역기·사용자 커스텀·단축키 | 해당 주제별 가이드 조회 가능 |
| CG-R02 | 화면/기능별 가이드 확장, 이미지/GIF/동영상/외부 링크 추가 가능 | 각 유형의 콘텐츠 추가 및 표시 지원 |
| CG-R03 | 사용자 프로그램 이미지 리소스 선택/교체, 사용자 UI 설정 저장 및 기본값 복원, 원본/사용자 리소스 분리 | 사용자 이미지 적용·저장·복원 후 배포 원본 불변 |
| CG-R04 | Settings에서 사용자 단축키 전체 ON/OFF | OFF에서 등록된 사용자 단축키 실행 안 됨; OS/기본 편집 키 유지(K16) |
| CG-R05 | 언어 파일 등록/불러오기/목록/선택 및 원문·번역 결과 확인 | UI 언어 파일은 최신 L01–12 JSON UTF-8 적용, 게임 번역은 L13–27 및 REQ-LOC-001 담당; TXT UI 형식은 이전 기록으로 보존 |
| CG-R06 | 즐겨찾기 메뉴/화면 및 개별 데이터, 전용 화면 전체/메뉴·화면/개별 데이터 탭, 재클릭 해제 | T09/10 및 DEC-UI-002 유지; FAV004 원문 미확보로 임의 의미 부여 금지 |
기존 K01–37, G01–14, H01, L01–27, T09/10 유지. Help 배치/콘텐츠 저장 형식/미디어 재생 기술, 이미지 교체 허용 범위, 단축키 ON/OFF 초기값·저장 세부 정책, UI 번역 결과 확인 화면의 상세 설계는 Plan에서 결정. TXT 호환 가져오기 별도 확정 없음. 신규 기능 범위 확장이나 구현/검증 완료 아님.

Master: https://app.notion.com/p/419c68f5db4c8102ad33cfa98ef1edc1
All AC NOT_RUN. FAV004 remains unresolved. No code/main/Figma changes.