# BM04 — GR v1.0 사전 연계 (28_GR_Reference_Compatibility)

2026-12-19 KST. 입력: Drive `DD1_GR_Mod_Research_Archive_20261209.zip` (SHA256 a27141bc81fe5e4666ef40292b3035848056adae0cf22d3f31ae18c0ab170ad6, BM07 Rev.2와 같은 고정본) 안의 `GR-01_12_Dictionary_v1.0.zip`과 증거 ZIP. 비교 대상: BR 설치본 데이터 ZIP(BM04_BR_DD1_data_20261219.zip)과 PC 인벤토리 해시. 스크립트 `gr_link_bm04.py`(Python 표준 라이브러리, 정적 읽기만). 게임 실행 없음, GR v1.0 본문 수정 없음.

**결론:** GR 사전의 원본 기준 777개 파일 중 BR에 같은 바이트로 남은 것은 26개(3.4%)뿐이다. 한편 현재 PC의 DD1 설치본은 777개 중 776개가 GR과 같은 해시여서, GR v1.0은 지금의 DD1 기준선으로 그대로 쓸 수 있다. BR은 그 기준선에서 크게 벗어난 별도 제품이므로, GR 값을 BR에 그대로 적용하면 안 된다.

## 1. 파일 단위 (GR source_manifest 777행)

| 상태 | BR | 현재 DD1 |
| --- | ---: | ---: |
| 같은 해시 | 26 | 776 |
| 내용 변경 | 164 | 1 |
| 같은 경로 없음 | 587 | 0 |

- DD1에서 다른 1건은 `gr_audit/quirk_library.json`(9월 역사 스냅샷)으로, BM07 Rev.2에서 이미 기록된 예외와 같다.
- BR 변경이 많은 묶음: monsters 42, dungeons 31, heroes 30, campaign 24, upgrades 23. 경로 없음 587건 대부분은 BR이 몬스터·던전을 다른 경로로 재구성했기 때문이다(삭제 입증 아님).

## 2. 영역별 연계 (GR-01~12)

| GR | 영역 | GR 기준 | BR 결과 | 해석 |
| --- | --- | --- | --- | --- |
| GR-01 | 영웅 | 15 클래스 | 24 클래스 중 GR 범위 밖 9개 | 9개 중 flagellant·shieldbreaker·musketeer는 DD1 DLC/무료 클래스라 GR 15 범위 밖일 뿐 BR 신규가 아님. 진짜 BR 신규는 dredge·judicator·hexer·philomath·thrall·veiled 6개 |
| GR-02 | 스킬 | 1,147 키(actor+skill+level) | 545 일치, 602 없음, 2,263 BR 신규 | 없는 602 중 568은 몬스터 actor 자체가 BR에 없음. 영웅은 25키(5개 스킬×5레벨): antiquarian cower, grave_robber toxin_trickery, hellion adrenaline_rush, jester harvest, occultist weakening_curse가 빠지고 scavenge, bash, reckless_rage, prelude, amber_curse가 들어옴. 공통 영웅 대부분에 riposte1 추가 |
| GR-03 | Effect | 1,189 | 정의 필드 같음 682, 변형 469, 없음 38, BR 신규 5,924 | BR 전체 Effect 7,075개. 이름이 같아도 필드가 다른 469건은 수치·대상 변경 후보 |
| GR-04 | Buff | 2,019 ID | 같음 1,875, 변형 143, 없음 1, BR 신규 7,245 | 변형 143 중 136은 amount만 다름. duration이 BR에서 생략된 경우도 변형으로 셌으므로(생략≠변경), 실제 수치 변경은 그보다 적을 수 있음. GR에 없던 stat_type 57종, rule_type 19종이 BR에서 등장 |
| GR-07 | 기벽·질병 | 171 ID | 74 공통, 97 없음, 334 BR 신규 | BR은 `quirk_library.json` 대신 `BR_quirks/BR_disease/BR_affiliations/BR_quirk_clear` 4파일을 씀. fast_healer·god_fearing·nocturnal 등 DD1 기벽 97개가 BR에 없음(재설계) |
| GR-08 | 몬스터 AI | 165 brain | 165 모두 존재, BR 신규 350 | DD1 brain은 전부 유지하고 BR 전용 brain을 추가 |
| GR-09/10 | 아이템·loot·몬스터·던전 | 파일 단위만 | loot 4, monsters 42, dungeons 31 변경 | 레코드 단위 GR-09/10 대조는 이번 범위에서 파일 해시까지만 함 |
| GR-11 | 마을·경제·캠페인 값 | 5,239 JSON 값 | 같음 1,994, 변경 1,450, 경로 없음 1,733, 파일 없음 62 | 변경이 많은 파일: quest.generation 393, town_events 368, quest.plot_quests 293, quest.types 109, tavern 78, abbey 59, provision 42 |
| GR-12 | 모드·규칙 | rules.json 157키 | 38키 변경, 추가·삭제 0 | 예: 후퇴 확률 0.7→0.8, 붕괴 기본 확률 0.75→0.85, 붕괴 저항 시 스트레스 45→15, 긍정 기벽 최대 5→7 |

## 3. 산출물

- `27_GR_Dictionary_Linkage.jsonl` 7,439행: 파일 777행, Effect·Buff·기벽 레코드 행, GR-11 값 변경·누락 행, rules.json 변경 38행. 각 행에 GR 표·키, BR 경로·포인터, 비교 상태, `runtime_status=NOT_RUN`.
- `29_GR_Dictionary_Delta_Candidates.jsonl` 6,340행: GR v1.0에 없는 BR 항목(Effect·Buff·기벽 ID, 새 stat_type·rule_type, 새 영웅 클래스). **사전 v1.0에 자동 반영하지 않는 후보**이다.
- `GR_link_summary.json`: 위 표의 숫자 원본.

## 4. 한계

- 정적 비교이며 실제 게임 동작, 로드 순서, 수치 계산식은 확인하지 않았다(NOT_RUN).
- 이름이 같다고 같은 개체라는 뜻은 아니다. 변형 판정은 문자열 필드 비교로, 단위·문맥 차이는 따로 검토가 필요하다.
- GR-05(업그레이드)·GR-06(장비)·GR-09/10의 레코드 단위 대조, Mod Creation Spec·GRLAB 연계(BM07 Rev.2의 26·27번 산출물)는 이번에 하지 않았다.
