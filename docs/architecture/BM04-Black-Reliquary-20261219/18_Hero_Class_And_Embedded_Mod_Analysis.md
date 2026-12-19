# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

## 영웅 클래스

|클래스|소유|파일|combat_skill ID|DD1에 있음|
|---|---|---:|---:|---|
|hexer|br_hexer|183|7|아니오|
|philomath|br_philo|192|7|아니오|
|thrall|br_thrall|213|7|아니오|
|veiled|br_veiled|228|7|아니오|
|abomination|core|201|7|예|
|antiquarian|core|210|7|예|
|arbalest|core|180|7|예|
|bounty_hunter|core|183|7|예|
|crusader|core|198|7|예|
|dredge|core|243|10|아니오|
|flagellant|core|195|7|예|
|grave_robber|core|192|7|예|
|hellion|core|198|7|예|
|highwayman|core|183|7|예|
|houndmaster|core|189|7|예|
|jester|core|195|7|예|
|judicator|core|201|7|아니오|
|leper|core|180|7|예|
|man_at_arms|core|174|7|예|
|musketeer|core|237|7|예|
|occultist|core|192|7|예|
|plague_doctor|core|198|7|예|
|shieldbreaker|core|207|7|예|
|vestal|core|195|7|예|

## 내장 모드

|모드|제목|파일|최상위 폴더|
|---|---|---:|---|
|br_fasterscouting|Faster Scouting|3|scripts|
|br_fasterwalking|Faster Walking Speed|3|shared|
|br_hexer|The Hexer Class Addon|225|activity_log, audio, campaign, effects, heroes, loot, monsters, panels, raid, shared, trinkets, upgrades|
|br_philo|The Philomath Class Addon|222|steam_workshop_uploader.log, audio, campaign, effects, heroes, loot, panels, raid, shared, trinkets, upgrades|
|br_thrall|The Thrall Class Addon|244|audio, campaign, effects, heroes, loot, panels, raid, shared, trinkets, upgrades|
|br_veiled|The Veiled Class Addon|256|audio, campaign, effects, heroes, loot, panels, raid, shared, trinkets, upgrades|
|br_visual_intensity|Photosensitive Mode|31|colours, dungeons|

내장 모드 project.xml의 VersionMajor/Minor/TargetBuild는 모두 0이다. 같은 상대경로 덮어쓰기 후보 31건: br_visual_intensity의 colour grade PNG 29건(BR core와 해시 다름), br_fasterscouting의 `scripts/layout/panel.map.darkest`, br_thrall의 `trinkets/doot.entries.trinkets.json`. 활성화·우선순위는 미검증(`19_Embedded_Mod_Override_Candidates.jsonl`).
