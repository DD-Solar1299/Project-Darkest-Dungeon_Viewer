# V5-G14 L10 — 설치본 DDModLoader 신규 빌드·DDCore 및 기능 DLL 9종 정적 분석 (2026-12-19, v0.1)

범위: G14-SCOPE-01(DLL 자체·게임 엔진 접근·모딩 사례, 제품 설계 제외). 사용자 PC의 게임 설치본을 **읽기 전용**으로 열어 해시·PE 구조·문자열·제작자 설명서·사용자가 이미 남긴 실행 로그를 대조하고, 사용자 Darkest.exe에 대해 시그니처 탐색과 `.pdata` 함수 경계 대조를 했다. 게임 실행·DLL 로드·설치·패치·세이브 쓰기는 하지 않았다. 원본 바이너리는 이 저장소에 넣지 않으며 외부에 재업로드하지 않았다. 경로는 `<게임 루트>` 기준으로 적는다.

상태 변경 없음: G14-05 STATIC_PARTIAL, TV17 BLOCKED_INPUT, TV31/31 NOT_RUN, G01~07 0/7, G14/D06/D18/RIGHTS OPEN, 제품 채택 NONE. 기준선·REQ/AC/TV/CR·제품 코드/main 불변.

## 1. 표본 및 기존 연구 대조

Darkest.exe 19,428,352 B, SHA256 `f9d914ca1d7d9ad3ff4f151a46e4853e532ce1f5f109f700b0c1381a3f7e0d12` (L01과 동일), SHA1 `9db2d73b89aa034e2055df65a139403e18df641f`.

| 파일 | 위치 | 크기(B) | SHA256 | 기존 연구 |
| --- | --- | --- | --- | --- |
| DDModLoader.dll (= _windows/win64/dbghelp.dll) | DDModLoader, _windows/win64 | 274432 | 87774a786b12564df6d4c47effe4b58a1f1783dfe1fc3d731eaf983e34ba41f4 | 신규 (L09의 0.24는 62976 B) |
| DDCore.dll | mods/DD Mod Lib | 1119744 | fe391a8e5b548c510a4d9c2987a6c0b32efaa7f8b1aaa2dd89c093d4d8e53298 | 신규 |
| hero_aura.dll | mods/DD Mod Lib | 627712 | 2943b8617a8c62a4217308ec835e5353db3f015aaf5969473a8cb820bd3d0eb1 | 신규 |
| hero_level_cap.dll | mods/DD Mod Lib | 560640 | 91b957d0e8b4ea8e5a451d9ca1952433e939f5d5491ecd4d240cafabb99ecb39 | 신규 |
| level_up_buff.dll | mods/DD Mod Lib | 567296 | be03a80fa7111907ea0cbe04d0b111808bbd1b9f60ed41207d7f598e0d2913c4 | 신규 |
| SpineFix.dll | mods/DD Mod Lib | 555008 | 99f99d506667cb89ffa557bb3ae792dd1ab0f7ffc90f5df729663970a71fec20 | 신규 |
| scroll_wheel.dll | mods/DD Mod Lib | 671744 | 2984c73b509f74c4bf3adf608ae6f535c0b61a3af4e2e7b1e0e81f9445763450 | L09 일치, 미분석 → 본 문서 |
| DarkestCrashFix.dll | mods/DD Mod Lib | 779776 | 94abf5e305f9d6d18fca07ec75a56f5df1f736890ab79da2db120571afdf411f | L09 일치, 미분석 → 본 문서 |
| FmodCrashFix.dll | mods/DD Mod Lib | 549376 | 1647f6d4c0dd7c57ac2159c21a8f6b8b9593c6dea8145f0e216ea42add2c217f | L09 일치, 미분석 → 본 문서 |
| buff_icon / custom_type_effects / dd_immune / DeathBlowCapMod / ProtectionCapMod / MinHook.x64 | mods/DD Mod Lib | L09 표 | L09 표와 6/6 일치 | 기존 분석 재사용 |
| winmm.dll (Shared Loader 0.3.8) | _windows/win64, mods/_windows/win64 | 1126400 | cea1a447640f7a0710b811803dc1dc62badb29a850e8b713cf59c14ff114b503 | L05 일치 |
| TownRules.dll 0.4.9 | _windows/win64, mods/_windows/win64 | 2178048 | f2754718bcb0f42bc83c15b6a4c4ea054016e0221625992c29bd54e060cb1157 | L06 일치 |
| HeroSkinViewer_28385_1_5.dll | mods/Hero Skin Viewer 1.5 | 314368 | 0173d4d6c88ebdc2da058a9080b102b0dfe721893352351760ac62f199559dba | L03/L07 일치 |

공통: 9종 모두 AMD64 PE32+, certificate directory 없음, PDB `D:\workplace\DD.ModLoader\...` 또는 `D:\workplace\DD.Plugins\...`, 버전 정보 CompanyName `InuiDame`(로더는 템플릿 문자열 `YourName`). 라이선스 표기: SpineFix **GPL-3.0**, 나머지 MIT(버전 정보 기준, 권리 확정 아님).

## 2. 실제 활성 상태 (사용자 실행 로그, 2026-12-17 08:09)

- DDModLoader: 로그 `加载器版本 2026.12.5.17`. `DDModLoader.cfg` 없음 → 비내장 DLL 기본 미로드. DD Mod Lib 13개 강제 로드 성공 13/실패 0, 일반 모드 DLL 3개(HeroSkinViewer, mods/_windows/win64의 TownRules·winmm 사본) "GUI 미활성"으로 건너뜀. Workshop(262060)과 `extra_mods.cfg` 경로도 스캔 대상.
- DDCore 1.0.0: CreateAppSystems early hook에서 기동, 신프로토콜 플러그인 0개 → 휴면, hook 미설치.
- Shared Loader 0.3.8: 모듈 비트 전부 `Windows error 126` 또는 `Code contract changed or missing: 0x49be30`, `ACTIVE feature mask=0`.
- TownRules 0.4.9: 2026-12-09~12-17 매 실행 `REFUSED: Code contract changed or missing: 0x49be30`.
- 판정: 현재 환경에서 실효 로더는 DDModLoader 계열뿐. GAP-02(로더 공존)는 "공존하나 한쪽만 실효"로 관측 범위가 좁혀짐. 두 로더 모두 활성인 조합은 미검증.

## 3. DDModLoader 신규 빌드

- export `MiniDumpWriteDump` 1개(시스템 dbghelp 중계), import SHLWAPI 3/KERNEL32 99.
- 0.24 실제 배포본에 없던 DDCore 경로가 존재: `CreateAppSystems` 시그니처 유일 일치·함수 입구·입구 바이트 검사 → 실패 시 "早期 hook 不安装 / DDCore 不启动 / 旧式 DLL 照常加载"(구식 DLL은 계속 로드). Darkest.exe 근처 trampoline 할당 실패 시도 동일하게 물러남.
- 로더 버전 번호 hook: 게임 버전 표시 E8 call 대상 교체, 검사 실패 시 건너뜀.
- 같은 이름 규칙(설명서): DD Mod Lib 사본만 사용, 모드가 동봉한 같은 이름 DLL과 그 옆 cfg는 무효.
- LoadLibrary 실패 사유 문자열(파일 없음, 권한/백신, 동명 DLL 이미 로드, 의존성 없음, 64비트 아님, DllMain FALSE 등)로 진단 로그 작성.

## 4. DDCore 1.0.0

- export `DDCore_Boot`, `DDCore_AppSystemsCreated`. 신프로토콜 플러그인은 `DDPlugin_Query`/`DDPlugin_Load` export. ABI major 불일치 거부, 플러그인 minor > DDCore 거부. 제작자 설명서에 "개발 중, 정식 모드 의존 금지" 명시.
- 서비스 9개: log(1), task(1), lifecycle(1: EARLY/APP_READY/ASSETS_READY/CAMPAIGN_LOAD/TICK/CAMPAIGN_UNLOAD), hook(1: vtable 우선, inline은 입구 바이트 일치 시, priority 체인, `.text` 유일 패턴 scan), game_info(1: exe_sha1, steam/nosteam, svn_revision, 경로, run_id, manifest_sha256), events(1), game(2: 활성 모드, actor 핸들·파티·전투 몬스터 읽기), combat(1: buff/effect/skill 읽기·추가·정의, 사용자 rule), persist(1: `<게임 루트>/DDModLoader/save/<계정>/<기기>/<플러그인>/<key>.ddsave` + `.prev`, 로스터 내용 해시 검증).
- 이벤트 의미 주제 32개(바이너리 문자열): damage.pre/post/final, effect.pre/post, skill.pre/post, hit.pre/post, battle.start/end/round/round.start/round.end/turn/turn.start/turn.end, buff.add/remove/rule/tick, actor.affliction/death/deathsdoor/heartattack, raid.start/step/torch/finish, campaign.load/save/unload.
- 지원 빌드 표(바이너리 내장): steam SHA1 `9db2d73b89aa034e2055df65a139403e18df641f`, nosteam SHA1 `3f133c26312bb667f11105ddf41f92275398a8d3`. 사용자 exe = steam 항목 일치. scroll_wheel도 같은 steam SHA1을 검사.
- 시그니처: 이름 있는 주 시그니처 63개를 사용자 exe `.text`에서 탐색 → 61개 유일 일치. 다중 2개(첫 EffectApplyInternal 항목 4곳, EventTypeCount 69곳)는 함수 내부 피연산자 탐색용 보조 패턴으로 추정. 표 후반 약 110개는 같은 이름에 딸린 필드 오프셋 추출 패턴(전역 다중 일치는 범위 제한 탐색 전제로 추정).
- 플러그인 존재 시 inline hook 후보 17곳과 사용자 exe 주소(모두 함수 시작, 기대 입구 바이트 일치): CreateAppSystems 3E9320, CombatStartTurn 4A5470, ApplyHit 5BA3F0, ApplyMiss 5BAE30, ActorDoAttackSkill 5BE500, ActorDoSkillFriendly 5BF440, BattleAdvanceRound 5A64B0, EffectApplyInternal 4C5050, BuffGroupAdd 5C4F50, BuffGroupErase 5C4FF0, BuffDurationUpkeep 47AAD0, BuffRuleActive 479CD0, ConsumeHealthDamageBlock 480400, StorageQueueWrite 2487E0, StorageReadFile 248D60, SaveSlotBackup 2923A0, AppShutdown 3D1CC0.
- 그 밖에 찾는 대상: EventManager, ListenerAdd, QueryDispatcher, QueryListenerAdd, HeroVtable, MonsterVtable, RaidCurrent, CampaignCurrent, BuffLibrary(Index), GamePrng, PrngFloat, ParseEffectFile, EffectMap, StorageManager, BuildNumberCall/Format 등. 게임 자체 이벤트·쿼리 디스패처에 붙는 구조(native.<Class>, query.<Class>).

## 5. 기능 DLL (런타임 RVA는 사용자 로그와 바이너리 문자열 일치, 함수 경계는 사용자 exe `.pdata`)

| DLL | 기능 | 지점(RVA) / 함수 | 설치 조건·안전장치 |
| --- | --- | --- | --- |
| hero_aura | 영웅 info `battle_modifier:`의 .living_other_enemy_buffs/.living_hero_buff_instance_ids를 몬스터 오라 방식으로 적용, 트레이 아이콘 | apply 76C390(함수 시작), hostile 767FE0·friendly 768025(함수 765D40~76C390 내부), Raid::Current 118E2C8, CreateImage 385ED0, 아이콘 lookup 4DE3E0(.pdata 없음), call 지점 6FF7FB/6FF829(E8 대상 교체) | prologue/참조 불일치 시 NOT patching. 단 오라 파라미터 0개여도 core·tray hook 설치(관측) |
| hero_level_cap | 직업별 해결 레벨 상한 6→1~20, XP 클램프, 레벨7+ 던전 진입 크래시 우회 | GetResolveLevel(Hero vtable 0x168), loot select 4D6340(함수 시작 4D6340~4D6557), loot level-filter 4D642A(같은 함수 내 `77 05`), 아이콘·로스터 루프, 레벨 변경 점프 | 텍스트 패턴 없음, 고정 RVA+바이트 검사(V3~V12 검사 문자열). `level_cap:` ≥7 없으면 미설치(현재 미설치) |
| level_up_buff | 지정 레벨에서 영구 버프 보충 | 게임 AddBuffById 호출, Hero vtable 레벨 함수 | `level_up_buff:` 없으면 미설치(현재 미설치) |
| SpineFix | Spine 2.1 attachment·drawOrder 타임라인, slot additive 바이트 0~3(2 곱하기, 3 스크린), 프레임 루프 | Render 2585E0(함수 시작 2585E0~258650), GetAttachment 853330, SetAttachment 8559A0, OpenGL 블렌드 | **주소 불일치 시 경고만 남기고 hook 설치 유지**("hooks are still installed, structure offsets may differ"). SpineCompat와 같은 Render 지점 |
| scroll_wheel | 출정 보급·던전 가방·길드 스킬(실험) 휠 스크롤 | 입력 cave 371F0A(함수 371E26 내부), 패널 게이트 7E9F80/7EADE0, 셀 클리핑 7EBF70, 길드 66E9F0/7F5EDD, 16ms 틱 스레드 | exe SHA1·상수·패턴 28항목 사전 검증, 텍스트 패턴 15/15 사용자 exe 유일 일치 |
| DarkestCrashFix | 원본 크래시 지점 8곳(가보, 소유자 없음, part2, 텔레포트, 버프FX, 스킬 비트맵, 위젯 문자열 풀 100000, BuffFX 용량 256) | 2968BF, 258201, 259444, 49120D, 493250, 2745C9, 3601F7, 274C4B | 패턴 13개 중 유일 7/다중 4/불일치 2(로그상 8/8 적용 → 대체 패턴 추정). exe가 다른 패치 도구로 수정된 경우 미적용 |
| FmodCrashFix | FMOD Studio 2.3.14.0 크래시 패치 | fmodstudio.dll+E2FBF (Darkest.exe 아님) | 상시 |

## 6. 패치 지점 교차 대조

사용자 exe `.pdata` 기준으로 각 지점이 속한 함수를 묶었다. 현재 활성 DLL(hero_aura, SpineFix, scroll_wheel, DarkestCrashFix, DDModLoader) 사이에 같은 함수를 고치는 경우는 없다. 유일한 공유 함수는 CreateAppSystems(3E9320)으로, DDModLoader의 early hook이 DDCore를 부르는 의도된 연결이다. `.pdata`에 없는 3곳(4DE3E0, 493250, 2745C9)은 함수 단위 대조에서 제외. DDCore가 플러그인으로 활성화되면 전투·버프·저장 함수 17곳이 추가되므로 그 시점에 재대조 필요. 기존 L09의 DeathBlowCap/ProtectionCap 값 의존 충돌 후보는 그대로 유지.

## 7. 데이터 형식 확장(모딩 사례 기록)

영웅 `<모드>/heroes/<hero>/<hero>.info.darkest`에 원본에 없는 최상위 키가 추가된다: `level_cap:`(.max/.cap, 1~20), `level_up_buff:`(.id/.level/.source/.stack), 영웅용 `battle_modifier:`(.living_other_enemy_buffs/.living_hero_buff_instance_ids), `immune:`(dd_immune), `shield:`(DDShield, 설명서 언급). 게임은 이 키를 무시하고 DLL이 원문을 직접 읽는다. hero_level_cap은 `campaign/roster/roster.variables.json`의 `resolve_level_thresholds`(원본 7항목, 설치 프로그램이 60을 추가해 8항목)를 전제로 끝 간격 12로 외삽한다.

## 8. 한계와 후속

- 각 detour의 명령 단위 흐름, 스레드 동기화, 해제·복구 경로는 미확인(L09 수준 선별 역분석 필요).
- 새 DDModLoader의 공식 버전명과 대응 소스 태그 미확인(설치본 `Official Releases.url`의 저장소는 이번 세션 권한 밖).
- DDCore 다중 일치 패턴의 범위 제한 탐색 여부는 추정.
- 권리: SpineFix GPL-3.0 표기 확인, 나머지 MIT 표기. 상위 라이선스 파일·SBOM 미확인. 코드 재사용 없음.
