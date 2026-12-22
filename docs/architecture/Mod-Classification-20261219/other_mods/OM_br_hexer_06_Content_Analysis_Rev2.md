# BR 내장: Hexer — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 영웅 추가, 형태 데이터, 모드 종류 추가 + 3, 설치 위치 mods, 파일 223개 8.9 MB(카드 자동 판정, 확인).
- Black Reliquary 안 `mods/`에 든 영웅 추가 모드다. 원본 파일을 덮어쓰지 않는 추가형만 쓴다(확인). BR 본편 기준으로 만들어져 DD1 단독 동작은 미확인이다.
- 충돌(설치 표본 간): 설치 표본 중 겹침 없음.

## 1. 영웅

새 영웅 1명이고 DD1 영웅은 바꾸지 않는다(확인).
- hexer: 전투 스킬 수 7(hexer_eroded_mind, hexer_excruciating_pain, hexer_ichor_incantation, hexer_malform, hexer_malicious, hexer_melt, hexer_putrefied_flesh), DD1과 같은 id 0, mode 22개 (hex0, hexer_base, hexer_bliss, hexer_flesh_1, hexer_flesh_2, hexer_ichor_1, hexer_ichor_2, hexer_ichor_3 …)(확인, `other_mod_metrics.json`의 heroes).
- 질병 3개(rictus, rictus_mortis, rictus_mortis_tended), 장신구 7개, 세트 1(hexer_cc), 몬스터 폴더 1개(소환체 추정)(확인).

## 4. 전투 체계

새 영웅 전용 효과·버프만 정의한다(확인).
- 필수 수치(확인): 기상·붕괴 신규 0, rules 변경 0, 고유 상태(actor_dot) 0, 효과 246개, 버프 367개, DD1에 없는 buff stat 3(hp_dot_bleed, quirk_tag_evolution_duration, stress_dot)·rule 3(target_hpabove, target_hpbelow, torch_setting)·Effect 필드 1(individual_target_actor_rolls). 목록: `other_mod_metrics.json`의 OM_br_hexer.new_fields.
- DD1 대비: 원본 효과·버프 id를 다시 정의하지 않고(ID 재정의 0), 새 값은 모두 Darkest.exe 목록에 있어 모드 종류 3이다(확인: id 대조·exe 목록 대조).

## 7. 리소스

영웅 스프라이트·Spine·전용 사운드 뱅크가 대부분이다(확인).
- 필수 수치(확인): 이미지 추가 115·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 44·덮어쓰기 0(같은 사본 0), 오디오 뱅크 1·오디오 연결 json 2, 영상 0, DLL 0, darkest 데이터 추가 5·덮어쓰기 0(같은 사본 0), json 데이터 추가 12·덮어쓰기 0, 현지화 0. 파일별 목록: `other_mod_metrics.json`의 OM_br_hexer.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 0개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 0개), 원본에 없는 새 경로 223개(확인).
- 이미지 덮어쓰기 1개는 preview_icon.png(모드 미리보기)다(확인).

## 8. 확인 필요

- DD1 단독(BR 없이)에서 BR 전용 버프·장신구 등급(crimson_court 등)을 참조해도 동작하는지(실행 필요).
