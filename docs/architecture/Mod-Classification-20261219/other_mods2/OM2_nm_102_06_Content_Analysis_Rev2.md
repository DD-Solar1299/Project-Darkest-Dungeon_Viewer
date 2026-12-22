# 톱사냥꾼 (영웅 모드) [nm_102] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 영웅 추가, 형태 데이터, 모드 종류 추가 + 1 + 2 + 3, 출처 로컬 모음(노말 모드모음): 05_sawhunter, 파일 163개 11.8 MB(카드 자동 판정, 확인).
- 충돌(설치 표본 간): 영웅 스킨 모드 [nm_035] 중간(같은 경로 29); 방랑자 (영웅 모드) [nm_113] 중간(같은 경로 10); 망령 (영웅 모드) [nm_115] 중간(같은 경로 8); 마빈서 에셋 [nm_016] 중간(같은 경로 7) 외 81개.

## 1. 영웅

새 영웅을 heroes/<id>/ 폴더와 추가형 파일로 넣는다(확인).
- sawhunter: 전투 스킬 수 7(cr_sh_cleavingsaw, cr_sh_ebrietas, cr_sh_heckling, cr_sh_hunter_salutation, cr_sh_sawcleaver, cr_sh_serrated, cr_sh_visceral), DD1에 없는 새 id이라 DD1과 같은 id 0, mode 2개 (sawhunter1, sawhunter2)(확인, `other_metrics_v2.json`의 heroes).
- DD1 원본 영웅 info를 덮어쓰는 것: 없음, 원본 영웅 폴더에 파일만 더하는 것: 0개(확인).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 13개(신규·변경 13), rules 변경 0, 고유 상태(actor_dot) 0, 효과 116개, 버프 111개, DD1에 없는 buff stat 2(hp_dot_bleed_amount_percent, riposte)·rule 0(없음)·Effect 필드 0(없음). 목록: `other_metrics_v2.json`의 OM2_nm_102.new_fields.
- trait_library를 통째로 가진다(13개 정의). DD1 원본 기상·붕괴 파일을 같은 경로로 덮어쓰면 다른 모드의 같은 파일과 통째 충돌한다(확인: 경로, 추정: 영향).
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): trait 13(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 60·덮어쓰기 3(그중 원본과 같은 사본 2), Spine 추가 24·덮어쓰기 0, 오디오 뱅크 1·오디오 연결 json 2, 영상 0, DLL 0, darkest 데이터 추가 4·덮어쓰기 6(같은 사본 5), json 데이터 추가 11·덮어쓰기 2, 현지화 12. 목록: `other_metrics_v2.json`의 OM2_nm_102.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 10개(그중 원본과 바이트까지 같은 사본 7개, 실제로 바뀌는 것 3개), 원본에 없는 새 경로 153개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
