# Lilith class [dv_017] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 영웅 추가, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(데오볼렌테): lilith, 파일 170개 34.7 MB(카드 자동 판정, 확인).
- 충돌(설치 표본 간): 「幻术师」The Mesmer Class [dv_013] 높음(같은 경로 7, 통째 겹침 shared/trait/deovolente.trait_library.json); 군세장(영웅 모드) [nm_112] 낮음(같은 경로 16); 사서 (영웅모드) [nm_089] 낮음(같은 경로 15); 링마스터 (보스 모드) [nm_050] 낮음(같은 경로 12) 외 59개.

## 1. 영웅

새 영웅을 heroes/<id>/ 폴더와 추가형 파일로 넣는다(확인).
- deovolente: 전투 스킬 수 9(deovolente_dawn, deovolente_dusk, deovolente_ephemeral_echo, deovolente_etherealness_a, deovolente_etherealness_b, deovolente_guardian_fiend, deovolente_nightfall, deovolente_starfall, deovolente_wine_of_arrogance), DD1에 없는 새 id이라 DD1과 같은 id 0, mode 3개 (etherealness_a, etherealness_b, etherealness_c)(확인, `other_metrics_v2.json`의 heroes).
- 같은 영웅·몬스터 id를 가진 다른 표본: 「幻术师」The Mesmer Class [dv_013]. 함께 설치하면 모드 목록 위 모드의 정의가 이긴다(확인: 폴더 이름, 규칙은 GR-LAB 실측).
- DD1 원본 영웅 info를 덮어쓰는 것: 없음, 원본 영웅 폴더에 파일만 더하는 것: 0개(확인).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 2개(신규·변경 2), rules 변경 0, 고유 상태(actor_dot) 1 (marksman_burn_1), 효과 119개, 버프 134개, DD1에 없는 buff stat 2(hp_heal_amount, quirk_tag_evolution_duration)·rule 2(monstersize, quest_end)·Effect 필드 2(clear_guarding, skill). 목록: `other_metrics_v2.json`의 OM2_dv_017.new_fields.
- Darkest.exe 목록에 없는 값(오타·무효 후보, 종류 3에서 뺌): monstersize, clear_guarding(확인).
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 75·덮어쓰기 15(그중 원본과 같은 사본 14), Spine 추가 23·덮어쓰기 0, 오디오 뱅크 1·오디오 연결 json 2, 영상 0, DLL 0, darkest 데이터 추가 6·덮어쓰기 0(같은 사본 0), json 데이터 추가 15·덮어쓰기 2, 현지화 7. 목록: `other_metrics_v2.json`의 OM2_dv_017.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 17개(그중 원본과 바이트까지 같은 사본 15개, 실제로 바뀌는 것 2개), 원본에 없는 새 경로 153개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
