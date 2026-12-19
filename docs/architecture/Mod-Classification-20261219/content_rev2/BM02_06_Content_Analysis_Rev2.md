# BM02 Sunward Isles — 콘텐츠 분석 Rev.2 (2026-12-19)

기존 `06_Content_Analysis.md`는 그대로 둔다. DD1 모드 콘텐츠 분석 기준(공통 절 0~8)으로 다시 썼다. 정적 분석, 게임 미실행. 입력: 분석 당시(2026-12-08) 파일 목록과 선언 jsonl.

## 0. 요약
- 유형: 지역·콘텐츠 추가. 모드 종류 추가 + 1(공용 이미지·퀘스트 수 파일 33개) + 2(buff 1, effect 1) + 3. 파일 1,161개, 130 MB.
- 일본 요괴 테마의 새 지역 **ship**(배)과 몬스터 19계열을 더한다. 영웅은 건드리지 않는다.
- 덮어쓰기는 콘텐츠 파일의 2.3%뿐이라 다른 모드와 겹침이 적다(최고 충돌 등급 중간, PBD와 같은 경로 26개).

## 1. 영웅
- 영웅 info·스킬 변경 없음(확인). 기벽·장신구 18개가 특정 클래스 전용이다.
- 필수 수치 보강: info.darkest가 있는 영웅 클래스 0개(해당 없음, 확인). 전체 목록: `content_metrics.json`.

## 2. 몬스터·스킬
- 새 계열 19개: oni, kappa, yurei, heike_crab, shorogoro, karakasa, bakekujira, bozu, dorotabo(2), ghost(2: ghost_samurai 등), hyakume, isonade, jubokko, onamazu, stone(2), tsuchigumo.
- 원본 계열 5개(collector, maggot, shambler, skeleton_common, spider_spitter)에 파일을 덮어쓴다.
- 고유 스킬 81개. 메커니즘: 디버프 68, 자기 이동 28, 출혈 26, 스트레스 25, 기절 22, 역병 16. 포획·소환은 없다.
- 스킬이 많은 몬스터: jubokko 8, dorotabo_burrowed·hyakume 6.
- 필수 수치 보강: 몬스터 스킬 선언 212개, 고유 스킬(폴더+id) 81개, DD1에 없는 스킬 필드 can_crit_heal, per_battle_limit(확인). 스킬별 분류는 `../Overhaul-Mechanics-Comparison-20261219/per_skill.jsonl`, 계열 목록은 `content_metrics.json`의 monster_families.

## 3. 지역·편성·퀘스트
- 새 지역 **ship**(편성 파일 14개)과 웨이브 편성 ship_wave. 주요 몬스터: oni 736, kappa 689, yurei 619, heike_crab 615, shorogoro 609, karakasa 607.
- 퀘스트 유형 4개(gather_ship_quest, inventory_activate_ship_quest, kill_boss, kill_mushfloor), 플롯 퀘스트 5개. 기존 4개 지역 편성은 바꾸지 않는다.
- 필수 수치 보강: 편성(mash)에서 참조하지만 이 모드와 DD1 어디에도 정의가 없는 몬스터 id 2개: onamazu_B, onamazu_C. 잔존 데이터·오타 후보다(미확인: 게임이 무시하는지 오류를 내는지). 퀘스트 유형 4개, 플롯 퀘스트 5개. 전체 목록: `content_metrics.json`의 regions·orphan_mash_refs.
- DD1 대비 편성 변화(편성 참조 중 DD1에 없는 몬스터 계열 비율, 괄호는 참조 수, 확인): ship 92%(4622).

## 4. 전투 체계
- 붕괴·미덕 변경 없음. rules.json 변경 없음.
- 특수 상태 8개: eyestick, bloodied1~3, spiders1~3, fog(east_addon·east_town actor_dot).
- 새 buff stat 8종(guard_duration_received_percent, hp_heal_amount, torchlight_burn_percent 등)과 rule 2종(target_hpabove, target_hpbelow), 모두 Darkest.exe에 있음 → 모드 종류 3.
- 필수 수치 보강: 기상·붕괴 신규 0/변경 0/같음 0, rules.json 바뀐 키 0개, 고유 상태 8개, DD1에 없는 buff stat 8·rule 2·Effect 필드 cure_disease(확인). 전체 목록: `../Overhaul-Mechanics-Comparison-20261219/overhaul_deltas_vs_DD1.json`.

## 5. 아이템
- 장신구 43개(east_addon·east_addoncom·east_town·east_townspecial_com, 모두 추가형). sakura 등급 20개가 핵심, trophy 4.
- 기벽 70개 전부 신규: 긍정 31·부정 21·질병 18(beriberi, dysentery, gangrene 등 역사 질병, ghost_fear·ghost_slayer 등 요괴 관련).
- 필수 수치 보강: 장신구 43개, 등급 9종, 세트 1개(umi_trophy), 기벽 긍정 31/부정 21/질병 18, 신규 소모품·마을 아이템 16개(red_seal, talisman_anchor, talisman_mega, talisman_pure, talisman_sight, talisman_sorrow …)(확인). 전체 목록: `content_metrics.json`의 trinkets·quirks·new_inventory_items.
- DD1 대비(확인): 장신구는 추가형 파일이라 DD1 615개를 유지하고 43개를 더한다. 등급 9종 중 DD1에 없는 등급 1종(sakura). 기벽은 DD1 213개(긍정 91·부정 93·질병 29)에 70개를 더한다(DD1과 같은 id 0개).

## 6. 마을
- 마을 이벤트 8개(ship.town_events.events.json). 건물 변경 없음. provision·quest_select 이미지 몇 개를 덮어씀(다른 모드와 겹치는 지점).
- 필수 수치 보강: 마을 이벤트 8개, 건물 정의 차이(DD1 같은 파일 대비 값 단위): 없음(확인; 값이 비용인지 효과인지는 미분류). 전체 목록: `content_metrics.json`의 building_diff.

## 7. 리소스
- 이미지 459, Spine 약 242쌍, 현지화 loc2 14(추가형), 지도 .dm 5.

## 8. 확인 필요
- buff 1·effect 1 재정의 대상 id와 의도(원본 값을 바꾸는지).
- ship 지역이 퀘스트 생성에 어떻게 연결되는지(number.quest.generation.json 덮어쓰기와 함께 실행 확인).
