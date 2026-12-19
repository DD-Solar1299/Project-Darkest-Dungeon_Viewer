# Marvin Seo's Lamia Class Mod [ws_1130829365] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 영웅 추가, 형태 데이터, 모드 종류 추가 + 1, 출처 Workshop 1130829365, 파일 189개 36.2 MB(카드 자동 판정, 확인).
- Marvin Seo의 라미아 영웅 모드(Workshop 원본)다. `shared/trait/trait_library.json`을 통째로 덮어써 붕괴 class_limits에 lamia를 더한다(확인). 같은 파일을 통째로 덮어쓰는 모드가 표본에 9개 있어 하나만 이긴다(확인: 경로, 추정: 진 모드의 영웅은 붕괴 목록에서 빠짐).
- 같은 모드의 다른 판으로 보이는 표본: 라미아 (영웅 모드) [nm_088](확인: 폴더 80% 이상 겹침).
- 충돌(설치 표본 간): 라미아 (영웅 모드) [nm_088] 높음(같은 경로 178, 통째 겹침 raid/camping/lamia.camping_skills.json, shared/trait/trait_library.json); Marvin Seo Mods: Shared Assets [ws_1907321071] 높음(같은 경로 3, 통째 겹침 shared/trait/trait_library.json); Pitch Black Dungeon 높음(같은 경로 2, 통째 겹침 shared/trait/trait_library.json); 여성전사(영웅 모드) [nm_081] 높음(같은 경로 1, 통째 겹침 shared/trait/trait_library.json) 외 18개.

## 1. 영웅

새 영웅을 heroes/<id>/ 폴더와 추가형 파일로 넣는다(확인).
- lamia: 전투 스킬 수 7(arietta, captivate, hiss, petrifying_gaze, refresh, slither, the_veil), DD1에 없는 새 id이라 DD1과 같은 id 0, mode 4개 (beast, human, lamia_tooltip_1, lamia_tooltip_2)(확인, `other_metrics_v2.json`의 heroes).
- DD1 원본 영웅 info를 덮어쓰는 것: 없음, 원본 영웅 폴더에 파일만 더하는 것: 0개(확인).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 13개(신규·변경 13), rules 변경 0, 고유 상태(actor_dot) 0, 효과 97개, 버프 50개, DD1에 없는 buff stat 0(없음)·rule 0(없음)·Effect 필드 0(없음). 목록: `other_metrics_v2.json`의 OM2_ws_1130829365.new_fields.
- trait_library를 통째로 가진다(13개 정의). DD1 원본 기상·붕괴 파일을 같은 경로로 덮어쓰면 다른 모드의 같은 파일과 통째 충돌한다(확인: 경로, 추정: 영향).
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 102·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 23·덮어쓰기 0, 오디오 뱅크 1·오디오 연결 json 2, 영상 0, DLL 0, darkest 데이터 추가 4·덮어쓰기 0(같은 사본 0), json 데이터 추가 14·덮어쓰기 2, 현지화 14. 목록: `other_metrics_v2.json`의 OM2_ws_1130829365.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 2개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 2개), 원본에 없는 새 경로 187개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
