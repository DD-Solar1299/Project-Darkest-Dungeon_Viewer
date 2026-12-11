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

### G14-L09 후속 — DDModLoader 대체 표본 확보 (2026-12-11 KST)

사용자 지시 "이 자료로 대체"에 따라 [3837597206.zip](http://3837597206.zip)을 기존 [DDModLoader.zip](http://DDModLoader.zip)(바로가기/상위 라이선스만 포함)의 대체 분석 표본으로 지정. 기존 자료는 출처·라이선스 증거로 유지하며 물리 삭제/덮어쓰기하지 않음. G14-SCOPE-01 적용.

| 항목 | 확인 결과 |
| --- | --- |
| ZIP SHA-256 | 79898d4a8b45d986b75d88fea100010c4cad8f7f92a856c4b094ae11638ade5f |
| ZIP 구성 | 7개 항목(파일6, 폴더1), 압축 해제 크기 합계2988816 bytes, CRC 오류 없음 |
| 설치 파일 | DDModLoader\_Setup.exe, 2813228 bytes |
| 설치 파일 SHA-256 | f6187e628196a1bbc96397777aa94750f5d171581ca5f00dddef4e99544401bb |
| 설치 파일 형식 | PE32 i386 GUI, Inno Setup Setup Data 6.7.0 문자열. 설치 프로그램 아키텍처이며 내부 로더 아키텍처를 의미하지 않음 |
| 모드 메타데이터 | DD Mod Loader, PublishedFileId 3837597206, VersionMajor 1/Minor 0, TargetBuild 0. 실제 게임 빌드 호환성 주장 아님 |
| 공식 배포 대조 | GitHub releases API의 tag 0.24, DDModLoader\_Setup.exe size 2813228/digest sha256 일치. [Release 0.24](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/releases/tag/0.24) |
| 공개 출처 | [Steam Workshop 3837597206](https://steamcommunity.com/sharedfiles/filedetails/?id=3837597206), 제작자 설명의 GitHub 저장소 동일. 조회 페이지 삭제 안내 표시. |

기존 0.26fix3 표본과 구별. GAP-02는 설치 패키지 확보 및 공식 release 지문 일치까지 부분 해소(PACKAGE\_IDENTIFIED), 내부 DLL 추출/해시/ABI/설치 흐름/실제 로더 공존은 미확인. 현재 환경에 Inno Setup 전용 추출 도구가 없어 설치 파일 내부 미추출. 설치 프로그램 실행·설치·빌드·패치·사용자 파일 변경 없음. 공개 0.24 배포본과 파일 일치는 확인했으나 안전성/라이선스 전체/실제 호환성 및 HeroSkinViewer가 0.24를 요구하는지 미검증. TownRules 설정 및 TV17 자료를 대체하는 파일은 아님. GAP-04/08, RIGHTS 및 G14/D06/D18 OPEN, 실제 TV NOT\_RUN 유지. 다음 정적 작업은 설치 패키지 내부 로더 파일을 확보하고 기존 0.26 및 Shared Loader와 구분해 분석하는 것. 원본 바이너리/개인 경로는 Notion/GitHub에 복제하지 않음.

### G14-L09 후속 — 0.24 고정 소스 및 로딩 경로 대조 (2026-12-11 KST)

사용자 요청에 따라 프로젝트 가이드, WORK-AREA-001 W39/W40 및 DA-06 A/공용 원본·산출물 선택 조회, G14 최신 기록과 기존 호환성 연구를 선별 조회. 원본 재요청/중복 저장 금지. L09의 0.24 패키지 지문을 현재 첨부로 재현: [3837597206.zip](http://3837597206.zip) 2423047 B SHA256 79898d4a8b45d986b75d88fea100010c4cad8f7f92a856c4b094ae11638ade5f, CRC 정상, 파일6/폴더1. installer 2813228 B SHA256 f6187e628196a1bbc96397777aa94750f5d171581ca5f00dddef4e99544401bb, PE32 i386 GUI 및 Inno Setup 6.7.0. [공식 0.24 release](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/releases/tag/0.24) 기존 size/digest 일치. modfiles.txt의 5개 경로 및 크기와 실제 ZIP 일치(자기 자신 제외); LOC2 4163 B, XML 196 B, icon 170458 B, project.xml 614 B, modfiles.txt 157 B. 설치 EXE 내부 추출 미실시: innoextract/innounp/7z 등 부재, 외부 패키지 저장소 DNS 실패. 설치 프로그램 및 게임 실행, DLL 로딩, 빌드/패치 없음. 0.24 tag는 commit ea788bfb0ad18a24313b595e1247a95beb77d4d8, recursive tree 661 entries, truncated=false; .iss 파일 확인 안 됨. README의 배포 구성은 설명이며 installer 내부 manifest 실측 아님. 실제 포함 DLL의 해시/PE/버전/설치·백업·제거 스크립트와 source-binary 동치 미확인.

TownRules.dll 및 TownRules(1)/(2).dll 세 사본 모두 2178048 B, SHA256 f2754718bcb0f42bc83c15b6a4c4ea054016e0221625992c29bd54e060cb1157. L06 동일 표본, 신규 버전 아님. 새 소스 분석은 기존 다른 버전과 구별. Darkest.exe 19428352 B SHA256 f9d914ca1d7d9ad3ff4f151a46e4853e532ce1f5f109f700b0c1381a3f7e0d12; objdump -p 직접 재조회에서 dbghelp.dll MiniDumpWriteDump 1개와 WINMM.dll timeBeginPeriod/timeEndPeriod/timeGetTime 3개 확인. DA-06의 다른 host(19357184 B)와 혼동 금지.

| 관점 | 0.24 고정 소스 근거 및 관찰 | 경계 |
| --- | --- | --- |
| Proxy | loader/proxy.def, loader/xmake.lua, loader/dllmain.cpp 62\~95: dbghelp.dll로 배포, MiniDumpWriteDump 한 함수 시스템 DLL 중계, 실패 FALSE | 첨부 installer 내부 실제 DLL 미추출, Windows별 동작 미검증 |
| Attach | loader/dllmain.cpp 400\~425: 로그/설정 초기화, early hook 설치 시도, worker 생성, detach 로그 종료, TRUE 반환 | DllMain 성공과 hook/worker/플러그인 성공 구별 |
| Core | loader/early\_hook.h 63\~145/156\~228: CreateAppSystems 고유 signature/입구 검사, 실패 시 기존 경로 유지; main thread에서 DDCore.dll 및 Boot/After export 호출 | signature를 현재 host에 이번 재계산하지 않음, 실행 안전·완전 복구 미검증 |
| Boot ABI | common/boot\_abi.h: internal version1, Disabled=-1/Dormant=0/Running=1, gameRoot/binDir/함수 정보 | Native SDK ABI와 별도 |
| Legacy | loader/dllmain.cpp 337\~395: worker, Sleep(1500), DD Mod Lib 우선 → local mods → Workshop262060 → extra\_mods.cfg | DD1 게임 공식 모드 load order와 동일하지 않음, 폴더 내부 열거 순서 보장 없음 |
| 설정 | loader/dllmain.cpp 177\~210: cfg path별 1/0, 소문자/구분자 정규화. cfg 없음/미등록 DLL은 true | 후속 b0e1864의 일반 DLL 기본 OFF와 다름. 권한/안전 보장 아님 |
| 제외 | loader/dllmain.cpp 144\~164: 13개 이름 제외, force 성공 basename 중복 억제, DDCore 및 신 프로토콜은 legacy 경로에서 별도 처리 | winmm.dll/TownRules.dll 제외 목록에 없음. 모든 모드 basename 전역 중복 제거 아님 |
| 신규 프로토콜 | common/pe\_exports.h 19\~20/127\~163: DDPlugin\_Query와 DDPlugin\_Load 둘 다 PE export 존재 시 분류, read-only mapping; 실패 false로 legacy 흐름 | 잘못된 PE/접근 실패가 안전 거부와 동일하지 않음 |
| DDCore | core/src/main.cpp 10\~23, core/src/core.cpp 1800\~1962/2031\~2186: 후보 LoadLibraryExW 후 Query, ABI/정보 검사, 의존성 해결, Load; 실패 콜백/hook rollback 경로, crash 후 일부 module 유지 | DllMain은 ABI 검사보다 먼저 실행될 수 있음. arbitrary write 원복/격리 보장 아님 |
| ABI | core/src/logic/abi.cpp 47\~106: 동일 major, plugin minor\<=core minor, 이름 및 deps 최대64 검사. SDK의 Query/Load/Unload 선언 | ADR0018 P7 전 신구 조합 보장 없음; 해당 배포판 바이너리 ABI 미측정 |
| UI/config | README 및 GUI 소스 SaveConfig 경로, DDModLoader.cfg, extra\_mods.cfg, log, gui.ini. README의 내장 6개 DLL: buff\_icon/FmodCrashFix/DarkestCrashFix/DeathBlowCapMod/ProtectionCapMod/MinHook.x64 | README 설명에 한정, DDCore/DDLua 포함 여부 및 실제 payload 목록/설치 상태 미확인 |
| 공존 | host 두 import 확인; Shared Loader는 winmm proxy, DDModLoader는 dbghelp proxy. Hero는 Query/Load 없는 legacy 후보. TownRules/Shared Loader도 legacy scan 후보, TownRulesStart 직접 호출은 이 legacy 흐름에 없음 | actual loader 선택·순서·중복 경로·Hook 충돌/강제 활성 미확인. 동일 폴더 존재≠활성. 설치/실행 권고하지 않음 |

고정 근거: [0.24 tree](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/tree/ea788bfb0ad18a24313b595e1247a95beb77d4d8), loader/dllmain.cpp blob c073ee2a97f9fb638682e5fc8ea6e31ebbd77e50, early\_hook.h 8bfc0f84117bf01df6113cdd831d7195b403c3ec, boot\_abi.h a9a2c06256e0c254289a84ed4e5a3d2a3e73f12e, pe\_exports.h 287a5b42e767550ae3a61f8edeca83a0f9e1784b, discovery.cpp d2ce2097fbd060ad6a36cf372403ad25f8e454d4, core.cpp bae55a66853e00ae707edbfa36b616034b012859, abi.cpp 5e24cee2010574b806156ffb131ddaea0674cf00, README 00d7fcd82388d48b3151006ed5efc816368dbcde, SDK c2bae54951fd6a200b6eb28d997194e2a057d1c7. 후속 비교 [b0e1864 loader/dllmain.cpp](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/blob/b0e186403feb958312b5ba68ea70385a7afb4e3b/loader/dllmain.cpp) blob 2d443aa3e8594745196bde39cf65dba34359b232. 기존 MIT 고지 재사용; 전체 SBOM/각 payload 권리 미확인.

GAP-02 PACKAGE\_IDENTIFIED/SOURCE\_STATIC\_PARTIAL, INNER\_PAYLOAD\_BLOCKED\_TOOL. 0.24의 기본 ON은 해당 태그 소스에서 직접 확인한 버전 차이로 기록. 실제 설치본 내부 동일성 및 호환성 미검증. 기존 G14-05 STATIC\_PARTIAL, TV17 BLOCKED\_INPUT, 실제 TV31/31 NOT\_RUN, G01\~07 0/7, G14/D06/D18 및 RIGHTS/위험 OPEN 유지. L04 모딩 사례 보존, 제품 선정/설계/코드/기준선 변경 및 새 작업 ID 없음. DA-06 관련 기존 자산 참조와 WORK-AREA 협업 통보만 갱신; 원본 바이너리 외부 재업로드 없음.
