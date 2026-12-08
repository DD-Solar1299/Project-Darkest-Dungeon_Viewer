# G14-L09 — Host evidence and material sourcing

Notion: https://app.notion.com/p/42ec68f5db4c81cf9021f3b407ac131d

## G14-L09 — 실행 파일 확보 및 잔여 자료 확보 경로 (2026-12-09 KST)

사용자 첨부 두 파일 직접 읽기 및 기존 Hero Skin Viewer ZIP 소스 재확인. 원본 실행/변경/설치 없음. 제품 설계 제외.

| 자료 | 확인 결과 |
| --- | --- |
| Darkest.exe | 19428352 bytes, SHA-256 f9d914ca1d7d9ad3ff4f151a46e4853e532ce1f5f109f700b0c1381a3f7e0d12. L01 일치, PE AMD64/PE32+ |
| [DDModLoader.zip](http://DDModLoader.zip) | 1044 bytes, SHA-256 82ca73db1ed2348c7a7902161a5907bf31225094acac4a02b4d1707553705502, CRC 정상 |
| ZIP 구성 | Official Releases.url 93 bytes, Upstream\_LICENSE.txt 1065 bytes. 실제 로더 바이너리/소스/버전 없음 |
| 상위 권리 | MIT License, Copyright (c) 2026 InuiDame. 해당 상위 고지 확인이며 Hero/TownRules/Shared Loader 자체 라이선스 또는 전체 SBOM 확정 아님 |
| 배포처 | ZIP 바로가기 [공식 Releases](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/releases). Hero에 대응하는 정확한 버전은 미확인 |

### HeroSkinViewer 필수 호스트 검사 선행 대조

첨부 EXE의 PE section raw-file mapping을 사용하여 source/viewer.c의 필수 byte 비교 7개와 source/[verified.inc](http://verified.inc) motion\_signatures의 FNV-1a32 50개 영역을 직접 재계산. 각 영역 전체 raw-backed 경계 확인, 메모리 내 relocation/기타 패치 미적용 상태의 파일 비교임. SizeOfImage 50073600, 소스 최소 크기 조건 충족. 7/7 byte 비교 일치, 50/50 영역 해시 일치(예외 정규화 불필요). 소스의 필수 정적 조건에 대해 직접 긍정 근거 확보. 실행 중 메모리 상태/선택 기능별 검사/설치·실행·복구 및 다른 DLL profile 호환은 미검증. L08 GAP-01은 HOST\_BINARY\_ACQUIRED / HERO\_REQUIRED\_SIGNATURES\_MATCH\_ON\_DISK, 부분 해소; 실제 검증 통과 아님.

### 잔여 자료 확보 안내

TownRules 원본에서 UTF16 문자열 names.json, recruit\_costs.json, state/keys\_quests, 99\_ZC 확인. [누더기팩 V3 공개 목록](https://kone.gg/s/somisoft/acWjA6XuB7Tg9ZV1dtvkeb?p=25)의 검색 인덱스에 99\_ZC\_HeroRecruitCost (DLL) 표기 확인; 페이지 직접 조회는 실패. 동일 제작물/버전 및 정확한 파일 위치는 미확정. 로컬 mods 하위 파일명과 99\_Z\* 폴더 검색 우선, 설정 JSON만 확보. 실제 캠페인 기록/Save 요청하지 않음.

V5-DUN-004 및 TV17 고정 기준선 a7f92fff58cab4aa1d06dd2661123f4dc49c6f9b 재조회. 목표는 기존 단계 조정과 신규 단계 정의/등록 구분, 기존 형식으로 가능한 경우 V4로 분류. 반드시 DLL일 필요 없음. [The Nightmare](https://steamcommunity.com/workshop/filedetails/?id=953578540) 페이지 삭제 안내 표시, 기존 권한 있는 보유본만 후보. [Exaelus' Arduous Edition](https://steamcommunity.com/sharedfiles/filedetails/?id=1443535842) 제작자 설명 v26.1e, 2/4/6 던전 난이도와 DLC 의존성 표기, 기존 미사용 ID 활성화와 실제 신규 단계 등록 구분 필요. [The Nightmare - Sunward Isles](https://steamcommunity.com/workshop/filedetails/?id=2121246993) 추가 비교 후보, 실제 파일/권리/호환 및 DLL 사용 여부 미검증. 먼저 기존 Workshop/로컬 보유 여부 확인, 없으면 공식 배포처에서 권한 확인 후 원본 자료만 확보. 설치/실행/삭제/교체 금지.

GAP-02 실제 DDModLoader 패키지 여전히 BLOCKED\_INPUT, GAP-04 설정 미확보, GAP-06 권리 OPEN, GAP-08 TV17 자료 후보만 식별. L05\~08 보존, G14-05 STATIC\_PARTIAL, G14/D06/D18 OPEN, TV 31/31 NOT\_RUN, 7게이트 완전 충족 0/7, 기준선/코드/REQ/AC/TV/CR 변경 없음.
