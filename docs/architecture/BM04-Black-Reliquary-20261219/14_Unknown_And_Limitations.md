# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

- 실패 1개: `shared/hero/backer_heroes.json` — 텍스트 JSON이 아니라 DSON 바이너리 컨테이너(헤더 구조 가설 지지). 값은 해석·출력하지 않았다(17).
- 부분 94개: bank 53, .darkest 19, LOC2 6, txt/log 12, PNG 4.
- 미지원 391개: 셰이더·폰트·tga·영상·exe/dll/스크립트·DM 등(해시만).
- unknown_syntax 11행(비레코드 구문 5, 닫히지 않은 인용부호 6) — `malformed_declaration_diagnostics.jsonl`에 줄 SHA만 보존.
- typed 미해결 2,150(effects·types·summon_monsters 등), Base에만 대상 후보 1,529. BR이 DD1 자원을 실제로 읽는지는 미검증이므로 Base 후보를 해결로 승격하지 않았다.
- 레코드 diff의 Unknown(hall/room 등 위치형 ID)은 변경 여부를 판단할 수 없는 행이다. 필드 비교 모호 19,371건(같은 kind+ID 후보 0 또는 다수).
- 로스터 전염의 vampire 태그 대상 0건 — 엔진이 무시하는지, DD1 자원을 참조하는지 미확인.
- steam_appid.txt가 262060(DD1)인데 설치 app은 2119270 — 의미 미검증.
- 권리: 상용 독립 제품. 파생 메타데이터·자체 스크립트만 산출, 자산·대사 미배포.

<!-- BM04-gap-fill -->
## typed 미해결 상세 조사(보강)

`typed_reference_gap_investigation.jsonl` 3,679행(고유 토큰 1,267) 분류: {'target_only_in_DD1_base': 1529, 'no_definition_found': 2113, 'actor_variant_sibling_exists': 3, 'tooltip_marker_token_no_definition': 16, 'defined_under_other_kind_or_source': 17, 'case_variant_exists': 1}.

- `no_definition_found` 2,113: 대부분 monster info의 `spawn: .effects` 토큰(예: hero1_pr, wild_bear_disables, offering_dmg). BR의 모든 .darkest(effects/와 mods/ 포함)와 DD1 Base 어디에도 같은 이름의 effect 정의가 없다. 정의 없는 참조를 엔진이 무시하는지 오류를 내는지는 미검증이며 자동 수정하지 않았다.
- `target_only_in_DD1_base` 1,529: 대상 정의가 DD1에만 있다(예: named courtyard mash의 baron_A/viscount_A/countess_A). BR이 DD1 자원을 읽지 않는다면 미해결이다.
- `tooltip_marker_token_no_definition` 16: *_TT 형태 buff_ids — 툴팁 표지 후보.
- `defined_under_other_kind_or_source` 17, `actor_variant_sibling_exists` 3, `case_variant_exists` 1: 근접 후보만 기록.
