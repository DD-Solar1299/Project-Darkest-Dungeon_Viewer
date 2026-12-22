# 선워드 재조정 [nm_056] — 콘텐츠 분석 Rev.2 (2026-12-20)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer; Fire's Edge·dlc/000000_seidoreiseijyo_kr는 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 수치는 자동 측정값이고 문장 메모는 작성자 확인이다. 전체 수치: `other_metrics_v2.json`, 카드: `mod_cards_v3.json`, 충돌: `conflict_matrix_v2.json`.

## 0. 요약
- 유형: 밸런스·난이도 / 다른 모드 조정, 형태 데이터, 모드 종류 추가 + 1 + 3, 출처 로컬 모음(노말 모드모음): 04_4_sunward refresh, 파일 188개 7.1 MB(카드 자동 판정, 확인).
- 1차 자동 판정은 '지도·편의·UI'였고 규칙 보정 2(세부 유형·의존 판정)로 바뀌었다(확인: `mod_cards_v3.json`의 보정 신호).
- Sunward용 조정 패치다. Sunward 몬스터 info 61개와 장신구 68개·기벽 70개를 다시 정의한다(확인). Sunward 없이 쓰면 info가 가리키는 리소스가 없다(추정).
- 의존 후보: Sunward Isles(확인: 같은 폴더 이름, 추정: 실제 의존).
- 충돌(설치 표본 간): 선워드 (던전 모드) [nm_062] 높음(같은 경로 50, 통째 겹침 shared/quirk/east_town.quirk_library.json, shared/quirk/olden_mod.quirk_library.json); Sunward Isles 높음(같은 경로 44, 통째 겹침 shared/quirk/east_town.quirk_library.json, shared/quirk/olden_mod.quirk_library.json); 몬스터 스킨 모드 (선워드) [nm_040] 낮음(같은 경로 17); NKCC (선워드 몬스터 모드) [nm_063] 낮음(같은 경로 17) 외 76개.

## 2. 몬스터

몬스터 정의(info·art)와 스킬을 넣거나 바꾼다(확인).
- 필수 수치(확인): 몬스터 스킬 선언 234개, 고유 스킬 82개, DD1에 없는 스킬 필드 2(can_crit_heal, per_battle_limit), 새 계열(신규 폴더) 22개·원본 계열 파일 덮어쓰기 0개·원본 폴더에 변형 추가 0개, 디버프·버프 스킬 9개(출혈 17, 중독 18, 기절 11). 목록: `content_stats_v2.json`의 OM2_nm_056.monster_families.
- 계열(변형 수): earth_tengu(1), hannya(1), torii(4), kappa(4), stone_lioness(1), nozuchi(8), heaven_tengu(1), otoroshi(4), karakasa(4), ghost_anchor(2) 외(확인).
- DD1 원본 몬스터와 비교: 덮어쓴 원본 계열 없음(확인).

## 4. 전투 체계

효과(effect)·버프(buff) 정의로 전투 수치를 더한다(확인).
- 필수 수치(확인): 기상·붕괴 정의 0개(신규·변경 0), rules 변경 0, 고유 상태(actor_dot) 0, 효과 55개, 버프 188개, DD1에 없는 buff stat 9(hp_dot_bleed_amount_percent, hp_dot_poison_amount_percent, hp_heal_amount, hp_heal_dot_amount_received_percent, quirk_tag_evolution_duration, stealth)·rule 1(activated_first)·Effect 필드 0(없음). 목록: `other_metrics_v2.json`의 OM2_nm_056.new_fields.
- DD1 원본 id를 추가형 파일에서 다시 정의(종류 2): 없음(확인).

## 5. 아이템·장신구·기벽·질병

장신구·기벽·소모품을 더하거나 바꾼다(확인).
- 필수 수치(확인): 장신구 68개, 등급 11종(sakura 34, rare 5, trophy 5, uncommon 5, very_common 4, very_rare 4), 세트 3개, 기벽 긍정 31·부정 21·질병 18, 새 소모품 0개. 목록: `content_stats_v2.json`의 OM2_nm_056.trinkets.
- DD1 원본 대비: 원본 장신구 파일 덮어쓰기 여부는 카드의 덮어쓰기 목록으로 본다. 직업 전용 장신구 37개(확인).

## 7. 리소스

이미지·Spine 같은 리소스 구성은 아래와 같다(확인).
- 필수 수치(확인): 이미지 추가 26·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 17·덮어쓰기 0, 오디오 뱅크 0·오디오 연결 json 0, 영상 0, DLL 0, darkest 데이터 추가 69·덮어쓰기 6(같은 사본 5), json 데이터 추가 26·덮어쓰기 2, 현지화 8. 목록: `other_metrics_v2.json`의 OM2_nm_056.resources.
- DD1 대비: 원본 경로를 덮어쓰는 파일 7개(그중 원본과 바이트까지 같은 사본 4개, 실제로 바뀌는 것 3개), 원본에 없는 새 경로 181개(확인).

## 8. 확인 필요

- 게임 안 적용은 실행 확인 전이다(미확인).
