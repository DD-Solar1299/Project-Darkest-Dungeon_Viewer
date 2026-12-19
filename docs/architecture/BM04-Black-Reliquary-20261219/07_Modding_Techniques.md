# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본·Save 변경 없음, 게임 실행 NOT_RUN.

`modding_techniques.jsonl`의 20개 사례(정확한 경로·위치·SHA·signature 근거). 동일 기능·엔진 신규성은 단정하지 않는다.

1. **로스터 전염 설정(quirk_tag=vampire 형식 재사용)** — roster.contagion.json의 idle/building/activity별 contraction chance·저항 보정·감염 상한을 quirk_tag=vampire로 선언. BR quirk_library에는 vampire 태그 기벽이 0건이라 대상 미해결(비활성 잔존 설정 후보) (근거 레코드 1)
2. **질병 진화 상태 머신(Treated/Untreated 단계)** — BR_disease 168+hexer 3 질병, evolution_class_id/duration 112 전이(대상 전부 정의됨), Quirk_Treated/Untreated 태그; 시간 단위 미검증 (근거 레코드 171)
3. **소속(affiliation) 기벽 체계** — 별도 quirk_library 파일로 세력 소속을 기벽 형식으로 표현 (근거 레코드 4)
4. **기벽 정리(quirk_clear) 라이브러리** — 기벽 제거 전용 정의 분리 (근거 레코드 2)
5. **Actor DoT 확장** — raid/actor_dot JSON 14종(아군/적 분리)로 지속 상태 선언 (근거 레코드 40)
6. **전용 몬스터 Brain** — BR 전용 brain 파일과 기존 base/DLC brain 병존 (근거 레코드 311)
7. **시체 크기 변형(BR_corpse_*)** — 시체 actor를 크기별 별도 info로 분리 (근거 레코드 191)
8. **사망 클래스 전이** — death_class 선언으로 사망 후 다른 actor 전이 후보 (근거 레코드 323)
9. **내장 모드 기반 영웅 팩** — 제품 내 mods/ 폴더에 영웅 클래스를 독립 모드 구조(project.xml 포함)로 배포 (근거 레코드 807)
10. **플레이 속도 내장 모드(스크립트/공유)** — 소형 내장 모드가 scripts/shared를 같은 상대경로로 덮는 후보 (근거 레코드 10)
11. **감염(infestation) 진행 시퀀스** — activity_level·sequence_element·plot/town_event 의존·주차 기간으로 진행 단계 선언 (근거 레코드 3)
12. **전용 통화·선박 갑판 통화** — BR 통화 inventory 파일 분리 (근거 레코드 13)
13. **밀수품·기념품 장신구 계열** — entries 파일을 계열별로 분리하고 sets/rarities 전용 파일 추가 (근거 레코드 63)
14. **Riposte 툴팁 전용 effect·loot 파일** — BR_Riposte_Tooltips 이름의 effects/loot 파일 분리; 표시 용도는 이름 근거 후보이며 미검증 (근거 레코드 186)
15. **Mash hall/room 조우 풀 대량 확장** — additional/conditional mash 파일의 hall:/room: 선언 대량 추가; 등장 확률 합성·실제 조우 미검증 (근거 레코드 20,055)
16. **세력별 처치 표지 Actor DoT** — levantine/wildlander/troglodyte/cactonid/kvarotz/lost/ghoul/giant/wildlife_kill 등 세력 표지를 actor_dot으로 선언하고 spawn effect(*_kill_apply)로 부여 (근거 레코드 9)
17. **Brain 추가 행동 우선권(bonus_initiative_desires)** — monster_brains의 bonus_initiative_desires 그룹 168행으로 추가 행동 조건을 선언(BR 전용 그룹 후보) (근거 레코드 518)
18. **치료(tended) 질병 변형으로 단계 되돌림** — *_tended 질병 정의가 evolution으로 다시 원 질병 단계로 전이하는 구조(예: rictus_mortis_tended→rictus_mortis) (근거 레코드 3)
19. **광과민 모드: colour grade 이미지 대체** — 내장 모드가 던전 colour_grade PNG와 town 색상을 같은 상대경로로 대체(접근성 옵션 후보) (근거 레코드 1)
20. **장신구 세트 보너스 전용 파일** — trinkets/*.sets.trinkets.json으로 세트 정의를 entries와 분리 (근거 레코드 46)

## 비교(16)

6개 비교 BM×20 사례=120행. 분류: {"related_primitive_candidate": 86, "insufficient_same_function_evidence": 13, "shared_ID_different_fields": 13, "exact_structural_signature": 8}.

- `exact_structural_signature`: 시체 actor(BR_corpse_*)·일부 통화 선언 등이 다른 오버홀과 같은 kind+ID·signature — DD1 공용 계보 후보이며 복제 허가·의존이 아니다.
- `shared_ID_different_fields`: death_class·hall/room 등 같은 kind+ID지만 필드가 다르다. hall/room은 위치형 ID라 의미 동일성은 약하다.
- `related_primitive_candidate`: 경로/종류/ID 토큰이 관련된 원시 요소만 관측.
- 소속(affiliation) 기벽은 6개 비교 BM 모두에서 관련 근거가 없었다(BR 고유 후보).
- 광과민 모드(19)는 PNG 대체라 레코드 근거가 project.xml 1건이며, 실제 대체 파일 29개는 19_Embedded_Mod_Override_Candidates.jsonl에 있다.
