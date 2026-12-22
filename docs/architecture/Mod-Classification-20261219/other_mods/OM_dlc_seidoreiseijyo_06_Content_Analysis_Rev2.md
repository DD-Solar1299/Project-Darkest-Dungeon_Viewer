# seidoreiseijyo_kr (dlc 폴더에 설치된 영웅 모드) — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 영웅 추가, 형태 데이터, 모드 종류 추가 + 1 + 5, 설치 위치 dlc/000000_seidoreiseijyo_kr, 파일 135개 23.7 MB(카드 자동 판정, 확인).
- 새 영웅 seidoreiseijyo 1명을 넣는 모드인데, mods가 아니라 설치 폴더 `dlc/000000_seidoreiseijyo_kr`에 들어 있다. 게임이 `dlc/[0-9]+_.*` 형태만 인식하는 점을 이용한 비공식 설치라 모드 종류 5(틀 밖)다(확인: 경로, mod-load-rules).
- 공식 SB DLC와 같은 방식으로 `default.camping_skills.json`을 원본+영웅 추가 형태로 덮어쓰고, 역마차 첫 모집 영웅 vestal을 seidoreiseijyo로 바꾼다(확인).
- 충돌(설치 표본 간): Pitch Black Dungeon 높음(같은 경로 3, 통째 겹침 raid/camping/default.camping_skills.json); Lustiest Lair Expanded v1.8.7 높음(같은 경로 1, 통째 겹침 raid/camping/default.camping_skills.json).

## 1. 영웅

새 영웅 1명이고 DD1 영웅은 바꾸지 않는다(확인).
- seidoreiseijyo: 전투 스킬 수 7(blessedbody, kickback, kickfront, orgasm, spreadmilk, squirting, whipped), DD1과 같은 id 0, mode 0개(확인, `other_mod_metrics.json`의 heroes).
- 야영 스킬 4개(sexualservice, blessedbodycamp, milktank, allnighttoture), 업그레이드 트리 9개, 마을 이벤트 2개(bonus_recruit_seidoreiseijyo, first_seidoreiseijyo)(확인).
- `raid/camping/default.camping_skills.json`: DD1 64개 중 encourage·first_aid·pep_talk 3개의 hero_classes에 seidoreiseijyo를 더함. `stage_coach.building.json`(기본·radiant 2곳): first_hero_classes의 vestal → seidoreiseijyo(확인).

## 4. 전투 체계

효과 62개를 새로 정의하고 원본 전투 규칙은 바꾸지 않는다(확인).
- 필수 수치(확인): 기상·붕괴 신규 0, rules 변경 0, 고유 상태(actor_dot) 0, 효과 62개, 버프 0개, DD1에 없는 buff stat 0(없음)·rule 0(없음)·Effect 필드 1(on_miss_true). 목록: `other_mod_metrics.json`의 OM_dlc_seidoreiseijyo.new_fields. 다음 값은 Darkest.exe 목록에 없어 오타 후보로 보고 모드 종류 3에서 뺐다: on_miss_true.
- `.on_miss_true`(5곳)는 `.on_miss true`의 공백 누락 오타로 보인다. 게임이 무시하면 해당 효과는 빗나갈 때 적용되지 않는다(확인: exe 목록 대조, 미확인: 동작).

## 7. 리소스

영웅 스프라이트·Spine이 대부분이다(확인).
- 필수 수치(확인): 이미지 추가 63·덮어쓰기 3(그중 원본과 같은 사본 2), Spine 추가 26·덮어쓰기 0(같은 사본 0), 오디오 뱅크 0·오디오 연결 json 2, 영상 0, DLL 0, darkest 데이터 추가 3·덮어쓰기 0(같은 사본 0), json 데이터 추가 3·덮어쓰기 3, 현지화 2. 파일별 목록: `other_mod_metrics.json`의 OM_dlc_seidoreiseijyo.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 6개(그중 원본과 바이트까지 같은 사본 2개, 실제로 바뀌는 것 4개), 원본에 없는 새 경로 129개(확인).
- SB 이벤트 이미지 2개를 같은 내용으로 복사했고, `localization/CC_koreana.loc2`(CC 한국어)를 덮어쓴다. 오디오는 load_order·guid_overrides json으로 다른 사운드에 연결한다(확인: 파일, 추정: 연결 대상).

## 8. 확인 필요

- CC_koreana.loc2 덮어쓰기가 CC 한국어 문구를 바꾸는지(내용 비교 필요).
- LLE·PBD도 default.camping_skills.json을 통째로 덮어써 충돌 높음. dlc 폴더는 모드보다 먼저 읽히므로 LLE·PBD를 켜면 이 영웅의 야영 스킬 연결이 사라질 수 있다(추정, MR-01 순서 근거).
- 모드 종류 5라 프로그램은 설치 안내만 한다(사용자 결정).
