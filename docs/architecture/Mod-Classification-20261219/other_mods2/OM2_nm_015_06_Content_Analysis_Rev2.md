# 마빈서 핏빛궁정/광기의 색체 장신구 [nm_015] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 지역·콘텐츠 추가 / 아이템·기벽 추가, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(노말 모드모음): 01_2_marvin, 파일 92개 0.8 MB(카드 자동 판정, 확인).
- 1차 자동 판정은 '지도·편의·UI'였고 규칙 보정 2(세부 유형·의존 판정)로 바뀌었다(확인: `mod_cards_v3.json`의 보정 신호).
- 충돌(설치 표본 간): S-퍼플 광기의 색체 장신구 [nm_021] 높음(같은 경로 4, 통째 겹침 shared/trait/color_of_madness.trait_library.json); Modded Classes Color of Madness Act-Outs [ws_1416418524] 높음(같은 경로 2, 통째 겹침 shared/trait/color_of_madness.trait_library.json); 망령 (영웅 모드) [nm_115] 낮음(같은 경로 9); 핏빛 궁정 + (던전 모드) [nm_059] 낮음(같은 경로 8) 외 57개.

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 1개(신규·변경 1), rules 변경 0, 고유 상태(actor_dot) 0, 효과 11개, 버프 149개, DD1에 없는 buff stat 5(hp_dot_bleed_amount_percent, hp_dot_bleed_duration_percent, hp_dot_bleed_duration_received_percent, hp_dot_poison_duration_received_percent, hp_heal_dot_duration_percent)·rule 1(stress_below)·Effect 필드 0(없음). 목록: `other_metrics_v2.json`의 OM2_nm_015.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 5. 아이템·장신구·기벽·질병

장신구·기벽·소모품을 더하거나 바꾼다(확인).
- 필수 수치(확인): 장신구 18개, 등급 2종(crimson_court 22, comet 6), 세트 6개, 기벽 긍정 0·부정 0·질병 0, 새 소모품 0개. 목록: `content_stats_v2.json`의 OM2_nm_015.trinkets.
- DD1 원본 대비: 원본 장신구 파일 덮어쓰기 여부는 카드의 덮어쓰기 목록으로 본다. 직업 전용 장신구 28개(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 18·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 0, 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 4·덮어쓰기 6(같은 사본 5), json 데이터 추가 26·덮어쓰기 3, 현지화 28. 목록: `other_metrics_v2.json`의 OM2_nm_015.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 9개(그중 원본과 바이트까지 같은 사본 3개, 실제로 바뀌는 것 6개), 원본에 없는 새 경로 83개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
