# DD Mod Lib (DDModLoader 기능 모음) — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 기능 라이브러리/DLL, 형태 DLL, 모드 종류 추가 + 4, 설치 위치 mods, 파일 14개 7.5 MB(카드 자동 판정, 확인).
- DDModLoader용 DLL 14개 묶음이다. 데이터 파일이 없고 모두 DLL이다(모드 종류 4, 확인).
- 데이터 모드가 DDModLoader 확장 필드(buff_icon, <type>_type_additional_effect_ids, immune_*, level_cap:, level_up_buff:)를 쓰면 이 라이브러리가 필요하다(추정: 파일 이름과 DDModLoader 기능 문서 대응). DLL 내부 분석은 DLL 분석 쪽 담당이다.
- 충돌(설치 표본 간): 설치 표본 중 겹침 없음.

## 7. 리소스

리소스·데이터는 없고 DLL만 있다(확인).
- 필수 수치(확인): 이미지 추가 0·덮어쓰기 0(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 0(같은 사본 0), 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 14, darkest 데이터 추가 0·덮어쓰기 0(같은 사본 0), json 데이터 추가 0·덮어쓰기 0, 현지화 0. 파일별 목록: `other_mod_metrics.json`의 OM_dd_mod_lib.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 0개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 0개), 원본에 없는 새 경로 14개(확인).
- DLL: buff_icon, custom_type_effects, dd_immune, hero_level_cap, level_up_buff, hero_aura, scroll_wheel, DeathBlowCapMod, ProtectionCapMod, DarkestCrashFix, FmodCrashFix, SpineFix, DDCore, MinHook.x64(후킹 라이브러리)(확인: 파일 목록). 원본 게임 파일은 덮어쓰지 않는다.

## 8. 확인 필요

- 각 DLL이 요구하는 게임 빌드(DLL 분석 쪽 확인).
