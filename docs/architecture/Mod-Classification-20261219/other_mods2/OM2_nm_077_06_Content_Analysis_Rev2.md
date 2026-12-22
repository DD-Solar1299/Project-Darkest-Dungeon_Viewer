# 결투사 (영웅 모드) [nm_077] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 영웅 추가, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(노말 모드모음): 05_duelist, 파일 162개 7.5 MB(카드 자동 판정, 확인).
- 결투사(duelist)는 공식 DLC Fire's Edge에도 같은 id로 들어 있다. Fire's Edge가 설치된 게임에서는 같은 id 영웅이 둘이 되어 충돌한다(확인: 폴더 이름, 미확인: 실제 승자).
- 충돌(설치 표본 간): Fire's Edge (공식 DLC, 참고) 높음(같은 경로 54, 통째 겹침 raid/camping/duelist.camping_skills.json); 영웅 스킨 모드 [nm_035] 중간(같은 경로 29); 흑위병 (영웅모드) [nm_067] 낮음(같은 경로 3); 혈병술사 (영웅 모드) [nm_085] 낮음(같은 경로 3) 외 50개.

## 1. 영웅

새 영웅을 heroes/<id>/ 폴더와 추가형 파일로 넣는다(확인).
- duelist: 전투 스킬 수 7(backpedal_blow, come_at_me, disarm, feint, lunge, on_guard, slice), DD1에 없는 새 id이라 DD1과 같은 id 0, mode 0개(확인, `other_metrics_v2.json`의 heroes).
- 같은 영웅·몬스터 id를 가진 다른 표본: Fire's Edge (공식 DLC, 참고). 함께 설치하면 모드 목록 위 모드의 정의가 이긴다(확인: 폴더 이름, 규칙은 GR-LAB 실측).
- DD1 원본 영웅 info를 덮어쓰는 것: 없음, 원본 영웅 폴더에 파일만 더하는 것: 0개(확인).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 0, 효과 43개, 버프 53개, DD1에 없는 buff stat 1(tag)·rule 0(없음)·Effect 필드 0(없음). 목록: `other_metrics_v2.json`의 OM2_nm_077.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 57·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 28·덮어쓰기 0, 오디오 뱅크 0·오디오 연결 json 2, 영상 0, DLL 0, darkest 데이터 추가 3·덮어쓰기 0(같은 사본 0), json 데이터 추가 6·덮어쓰기 2, 현지화 12. 목록: `other_metrics_v2.json`의 OM2_nm_077.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 2개(그중 원본과 바이트까지 같은 사본 2개, 실제로 바뀌는 것 0개), 원본에 없는 새 경로 160개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
