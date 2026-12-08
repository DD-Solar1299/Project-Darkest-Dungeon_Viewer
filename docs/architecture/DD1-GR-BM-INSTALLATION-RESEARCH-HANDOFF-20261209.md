# GR/BM 설치본 자료 통합 분석 — SDD V4-2 인계

2026-12-09 KST. 사용자 요청에 따라 02 잔여 자료 확보, 03 설치본 자료 분석 및 04 신규 모딩 사례의 후속 분석을 SDD V4-2 요구사항 진행 대화에서 통합 진행하도록 인계한다. 현재 대화의 연구 결과와 실제 보존 파일을 재사용한다. 대화 자체 이동/Project 소스 자동 추가는 수행하지 못하며 새 대화에서 이 인계서와 Master를 열어 재개한다.

## 현재 입력 확인
공용 Project source 7개(영웅 인터페이스/백엔드 md 2개, DDTools/SkinPacker md 2개, DD1 Mod Manager Desktop.exe, DD_FolderTree.txt, heroes.zip)를 Files 목록에서 확인. 현재 대화 원본 ZIP 18개(heroes, buffs, effects, trinkets, upgrades, campaign, raid, shared, modes, inventory, loot, curios, dungeons, monsters, maps, localization, mods, 262060) 내부 멤버명을 실제 검사. 7z shaders는 이번 ZIP 검사 범위 외. 폴더 트리 실제 읽기. 폴더 존재만으로 파일 확보 판정 금지.

| 대상 | 현행 확보 범위 |
| --- | --- |
| dlc/ | 폴더 트리만, 전체 설정 실제 파일 미확보 |
| scripts/ | modes.zip new_game_plus/scripts/starting_save/persist.map.json 1개, Workshop scripts 3개; root scripts 전체 미확보 |
| props/ | dungeons.zip의 지역 props.darkest 6개, Workshop Fiend Festival props/ 114 파일 및 지역 props.darkest 7개; Base root props 미확보 |
| _windows/ | 폴더 트리만, 도구 파일목록 미확보 |
| _windowsnosteam/ | 목록 및 원본 ZIP에서 미발견, 실제 설치 존재 여부 미확인 |
| svn_revision.txt / sample_project.xml / app.log | 원본 ZIP에서 미발견 |
| colours/ | Workshop 10파일, Base 및 DLC 색상 정의 미확보 |
| tools/ | 폴더 트리만, 실제 파일 미확보 |

공식 매니저 EXE는 이미 공용 소스에 존재하며 P05 정적 버전 관측 0.9.22.0, 실제 설정/API/공식 가이드 본문 미확보. 재전송 불필요. 개발 스크립트/도구는 실행하지 않는다. 설치본의 DLC 설정(자산 전체 불필요), root scripts/props/colours, 도구 디렉터리 파일 목록, 버전 파일, 예제 프로젝트, 현지화 배치 및 비식별 app.log만 우선 요청. 개인 Save/게임 EXE는 불필요. 02 MR-04 본문 및 Discord 선별 근거 병행.

## 공통 기준 자료
- [GR v1.0](https://app.notion.com/p/42fc68f5db4c81ec9a5fc73288685fb1)
- [생성 규격 v0.3](https://app.notion.com/p/430c68f5db4c814daceec23df4348b12)
- [공식 자료 v0.4](https://app.notion.com/p/430c68f5db4c81c39322ea88209e460a)
- [BM Master](https://app.notion.com/p/42ec68f5db4c818a8a6fc1bd58ad316c)
- [실제 연구 파일 Library](https://chatgpt.com/library/d/6b1844a7ba9c8191b32b9674c9c60c08): GR 통합 archive, TQ Lab, Feature List DOCX, Ode delta CSV87행, Workshop Review ZIP15파일. 원본 262060.zip 및 다른 대화 첨부 파일은 자동 이전되지 않음. 필요한 실제 원본이 해당 대화에서 열리지 않으면 기존 제공 파일 재첨부 또는 로컬 Codex 경로로 검토.
- [Workshop 고정 분석](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/blob/63d2549d5d20ede26eeef2a4f663ffdca914ec05/docs/architecture/DD1-WORKSHOP-262060-STATIC-REVIEW_v0.1.md)

## 인계할 연구 결과 및 다음 순서
01 Feature List 문헌 상세 대조 완료(87행). 02 부분 완료(공식 가이드/Discord 등 잔여). 03 설치본 자료 필요. 04 Workshop7개 3134파일 정적 분석 완료 범위, 전체 단계 부분 완료. 05 규격 보완 후보, 06 TQ 기준2/생략30/정적43/실제39 NOT_RUN.
Workshop 발견: 장신구92개 중 price 생략/shard5개, 특수 질병 slot_size3/치료 제한 및 아이템 Effect, Daze Dependency와 Soulbinder Effect 참조28개, Fiend Festival .daze / requires_status dazed 선언, Ode 10개 연구행43발생, Vermintide 희귀도 award_category 상이, manifest3097행/3 self-size mismatch/37 미등록/누락0. 기존 프레임워크가 내장 Daze 문법도 사용하는 관측이 있으므로 순수 구버전 우회 구현 또는 실제 효과로 단정하지 않는다. 신규 내장 Daze와 기존 framework의 적용 빌드·필드·의존성·실행 조건을 분리. 원본/활성 모드/DLC를 실제 provider별로 분리하고 미해결 관계50 및 GR 예외는 자료 확보 후 재검토. 기존 BM04 보류/BM07 진행, V4-2에서 중복 분석 방지. 신규 게임 실행0, SDD 승인/REQ/AC/TV/코드/기술 게이트 변경 없음. V4-2 통합 분석 후 GR 및 생성 규격·모딩 기법·모드 관리 Master로 결과 반환. 이 인계는 분석 담당 대화 이동이며 V1/V2/V3 개발 순서 변경이나 V4 요구사항 자동 추가가 아니다.
