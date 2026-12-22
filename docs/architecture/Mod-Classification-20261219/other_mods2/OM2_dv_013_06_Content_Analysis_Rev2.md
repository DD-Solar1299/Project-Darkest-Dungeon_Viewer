# 「幻术师」The Mesmer Class [dv_013] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 영웅 추가, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(데오볼렌테): Eos_Mesmer, 파일 218개 95.6 MB(카드 자동 판정, 확인).
- 의존 후보: Lilith class [dv_017](확인: 같은 폴더 이름, 추정: 실제 의존).
- 충돌(설치 표본 간): Lilith class [dv_017] 높음(같은 경로 7, 통째 겹침 shared/trait/deovolente.trait_library.json); 「黯星 · Mage」Astral Weaver · Mage [dv_002] 낮음(같은 경로 6); 톱사냥꾼 (영웅 모드) [nm_102] 낮음(같은 경로 5); 천문학자 (영웅 모드) [nm_107] 낮음(같은 경로 5) 외 71개.

## 1. 영웅

새 영웅을 heroes/<id>/ 폴더와 추가형 파일로 넣는다(확인).
- Mesmer: 전투 스킬 수 13(Mesmer_Skill_1, Mesmer_Skill_10, Mesmer_Skill_11, Mesmer_Skill_12, Mesmer_Skill_13, Mesmer_Skill_2, Mesmer_Skill_3, Mesmer_Skill_4, Mesmer_Skill_5 …), DD1에 없는 새 id이라 DD1과 같은 id 0, mode 5개 (Mesmer_A, Mesmer_B, Mesmer_C, Mesmer_D, tooltip)(확인, `other_metrics_v2.json`의 heroes).
- deovolente: 전투 스킬 수 9(deovolente_dawn, deovolente_dusk, deovolente_ephemeral_echo, deovolente_etherealness_a, deovolente_etherealness_b, deovolente_guardian_fiend, deovolente_nightfall, deovolente_starfall, deovolente_wine_of_arrogance), DD1에 없는 새 id이라 DD1과 같은 id 0, mode 3개 (etherealness_a, etherealness_b, etherealness_c)(확인, `other_metrics_v2.json`의 heroes).
- 다른 모드의 영웅·몬스터 폴더를 쓴다(의존 후보): Lilith class [dv_017]. 대상 모드 없이 쓰면 일부 파일이 쓰이지 않는다(추정).
- DD1 원본 영웅 info를 덮어쓰는 것: 없음, 원본 영웅 폴더에 파일만 더하는 것: 0개(확인).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 4개(신규·변경 4), rules 변경 0, 고유 상태(actor_dot) 0, 효과 633개, 버프 807개, DD1에 없는 buff stat 7(hp_dot_bleed_amount_percent, hp_dot_bleed_amount_received_percent, hp_dot_bleed_duration_percent, hp_dot_heal, hp_dot_poison_amount_received_percent, hp_heal_amount)·rule 0(없음)·Effect 필드 3(daze, individual_target_actor_rolls, uncontrol). 목록: `other_metrics_v2.json`의 OM2_dv_013.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 121·덮어쓰기 3(그중 원본과 같은 사본 2), Spine 추가 29·덮어쓰기 0, 오디오 뱅크 1·오디오 연결 json 2, 영상 0, DLL 0, darkest 데이터 추가 11·덮어쓰기 1(같은 사본 0), json 데이터 추가 16·덮어쓰기 2, 현지화 2. 목록: `other_metrics_v2.json`의 OM2_dv_013.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 5개(그중 원본과 바이트까지 같은 사본 4개, 실제로 바뀌는 것 1개), 원본에 없는 새 경로 213개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
