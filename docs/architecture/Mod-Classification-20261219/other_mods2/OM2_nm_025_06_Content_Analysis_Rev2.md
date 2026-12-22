# 총사 리워크 [nm_025] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 지역·콘텐츠 추가 / 아이템·기벽 추가, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(노말 모드모음): 01_3_musketrework, 파일 111개 27.7 MB(카드 자동 판정, 확인).
- 1차 자동 판정은 '지도·편의·UI'였고 규칙 보정 2(세부 유형·의존 판정)로 바뀌었다(확인: `mod_cards_v3.json`의 보정 신호).
- 충돌(설치 표본 간): Lustiest Lair Expanded v1.8.7 높음(같은 경로 22, 통째 겹침 raid/camping/default.camping_skills.json); Pitch Black Dungeon 높음(같은 경로 5, 통째 겹침 raid/camping/default.camping_skills.json); seidoreiseijyo_kr (dlc 폴더 설치 영웅) 높음(같은 경로 1, 통째 겹침 raid/camping/default.camping_skills.json); 영웅 스킨 모드 [nm_035] 중간(같은 경로 23) 외 77개.

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 1 (musk_refresh), 효과 116개, 버프 90개, DD1에 없는 buff stat 5(cure_bleed_chance, cure_poison_chance, guard_duration_received_percent, riposte_duration_percent, stealth)·rule 1(stress_below)·Effect 필드 1(individual_target_actor_rolls). 목록: `other_metrics_v2.json`의 OM2_nm_025.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 5. 아이템·장신구·기벽·질병

장신구·기벽·소모품을 더하거나 바꾼다(확인).
- 필수 수치(확인): 장신구 75개, 등급 9종(crimson_court 36, comet 19, very_rare 10, thing 4, trophy 3, uncommon 2), 세트 17개, 기벽 긍정 0·부정 0·질병 0, 새 소모품 0개. 목록: `content_stats_v2.json`의 OM2_nm_025.trinkets.
- DD1 원본 대비: 원본 장신구 파일 덮어쓰기 여부는 카드의 덮어쓰기 목록으로 본다. 직업 전용 장신구 58개(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 10·덮어쓰기 17(그중 원본과 같은 사본 2), Spine 추가 1·덮어쓰기 6, 오디오 뱅크 1·오디오 연결 json 4, 영상 0, DLL 5, darkest 데이터 추가 4·덮어쓰기 4(같은 사본 1), json 데이터 추가 11·덮어쓰기 10, 현지화 13. 목록: `other_metrics_v2.json`의 OM2_nm_025.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 49개(그중 원본과 바이트까지 같은 사본 18개, 실제로 바뀌는 것 31개), 원본에 없는 새 경로 62개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
