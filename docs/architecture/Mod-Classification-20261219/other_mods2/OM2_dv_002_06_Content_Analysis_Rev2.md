# 「黯星 · Mage」Astral Weaver · Mage [dv_002] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 영웅 추가, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(데오볼렌테): 300 Astral FS, 파일 296개 57.6 MB(카드 자동 판정, 확인).
- 충돌(설치 표본 간): 「黯星 · jk」Astral Weaver · jk's Memory [dv_003] 높음(같은 경로 15, 통째 겹침 shared/quirk/astraljk.quirk_library.json); 「莉薇娅」Livia Class [dv_012] 낮음(같은 경로 6); 「灾厄」Scourge Class [dv_004] 낮음(같은 경로 6); 「幻术师」The Mesmer Class [dv_013] 낮음(같은 경로 6) 외 49개.

## 1. 영웅

새 영웅을 heroes/<id>/ 폴더와 추가형 파일로 넣는다(확인).
- Astralfs: 전투 스킬 수 9(Astralfs_Skill_1, Astralfs_Skill_2, Astralfs_Skill_3, Astralfs_Skill_4, Astralfs_Skill_5, Astralfs_Skill_6, Astralfs_Skill_7, Astralfs_Skill_8, Astralfs_Skill_9), DD1에 없는 새 id이라 DD1과 같은 id 0, mode 3개 (Astralfs_A, Astralfs_B, tooltip)(확인, `other_metrics_v2.json`의 heroes).
- 같은 영웅·몬스터 id를 가진 다른 표본: 「黯星 · jk」Astral Weaver · jk's Memory [dv_003]. 함께 설치하면 모드 목록 위 모드의 정의가 이긴다(확인: 폴더 이름, 규칙은 GR-LAB 실측).
- DD1 원본 영웅 info를 덮어쓰는 것: 없음, 원본 영웅 폴더에 파일만 더하는 것: 0개(확인).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 2개(신규·변경 2), rules 변경 0, 고유 상태(actor_dot) 10 (Astralfs_TriACC, Astralfs_TriCRIT, Astralfs_TriDMG, Astralfs_TriDream), 효과 703개, 버프 2587개, DD1에 없는 buff stat 12(ambush_chance, hp_dot_bleed_amount_received_percent, hp_dot_bleed_duration_received_percent, hp_dot_heal, hp_dot_poison_amount_received_percent, hp_dot_poison_duration_received_percent)·rule 3(stress_below, target_is_guarding, target_is_stealthed)·Effect 필드 2(daze, uncontrol). 목록: `other_metrics_v2.json`의 OM2_dv_002.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 160·덮어쓰기 3(그중 원본과 같은 사본 2), Spine 추가 44·덮어쓰기 0, 오디오 뱅크 6·오디오 연결 json 2, 영상 0, DLL 0, darkest 데이터 추가 7·덮어쓰기 0(같은 사본 0), json 데이터 추가 24·덮어쓰기 2, 현지화 2. 목록: `other_metrics_v2.json`의 OM2_dv_002.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 5개(그중 원본과 바이트까지 같은 사본 4개, 실제로 바뀌는 것 1개), 원본에 없는 새 경로 291개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
