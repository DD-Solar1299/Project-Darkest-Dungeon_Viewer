# 핏빛 저주 약화 [nm_014] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 밸런스·난이도 / 편성·규칙 조정, 형태 데이터, 모드 종류 추가 + 1, 출처 로컬 모음(노말 모드모음): 01_2_Crimson Court Tweaks, 파일 17개 0.1 MB(카드 자동 판정, 확인).
- 1차 자동 판정은 '지도·편의·UI'였고 규칙 보정 2(세부 유형·의존 판정)로 바뀌었다(확인: `mod_cards_v3.json`의 보정 신호).
- 핏빛 저주(CC) 약화 모드다. conditional 편성·마을 이벤트·진행(progression)을 바꾼다(확인).
- 충돌(설치 표본 간): 핏빛 궁정 + (던전 모드) [nm_059] 낮음(같은 경로 15); Pitch Black Dungeon 낮음(같은 경로 14); Lustiest Lair Expanded v1.8.7 낮음(같은 경로 12); 흑위병 (영웅모드) [nm_067] 낮음(같은 경로 1) 외 7개.

## 3. 지역·편성·퀘스트

던전 편성(mash)·퀘스트를 더하거나 바꾼다(확인).
- 필수 수치(확인): 주요 편성 warrens: 편성 파일 3개, 주요 몬스터 tick_zombie(53), sycophant(43), chevalier(6), castellan(6); weald: 편성 파일 3개, 주요 몬스터 tick_zombie(53), sycophant(43), castellan(6), chevalier(6); cove: 편성 파일 3개, 주요 몬스터 tick_zombie(53), sycophant(43), castellan(6), chevalier(6); crypts: 편성 파일 3개, 주요 몬스터 tick_zombie(53), sycophant(43), castellan(6), chevalier(6). 퀘스트 유형 0개, 플롯 퀘스트 0개, 편성에서 부르지만 정의가 없는 몬스터 id 0개. 목록: `content_stats_v2.json`의 OM2_nm_014.regions.
- DD1 대비 편성: 원본 지역 이름의 편성 파일 4곳(warrens, weald, cove, crypts), 새 지역 0곳(확인: 경로 이름, 추정: 원본 편성 대체 여부는 파일 이름이 additional/conditional이면 추가).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 0, 효과 276개, 버프 1개, DD1에 없는 buff stat 0(없음)·rule 0(없음)·Effect 필드 1(buweff_ids). 목록: `other_metrics_v2.json`의 OM2_nm_014.new_fields.
- Darkest.exe 목록에 없는 값(오타·무효 후보, 종류 3에서 뺌): buweff_ids(확인).
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 0·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 0, 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 0·덮어쓰기 13(같은 사본 0), json 데이터 추가 1·덮어쓰기 3, 현지화 0. 목록: `other_metrics_v2.json`의 OM2_nm_014.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 16개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 16개), 원본에 없는 새 경로 1개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
