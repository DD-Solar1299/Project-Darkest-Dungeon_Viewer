# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

PNG/atlas/Spine/bank/LOC2를 전수 조사했다.

- Spine skel 2,769개: 상태 {'success': 2769}, 버전 {'2.1.27': 2757, '2.1.08': 12}. attachment 23,824개 중 같은 이름 atlas region 일치 23,816개, atlas 후보 없는 skel 4개(`spine_resource_bindings.jsonl`). 렌더 NOT_RUN.
- PNG: 부분 판정 4개(전투 시작 효과/ycell sprite) — CRC·zlib 진단은 17·parse_failure_diagnostics.json.
- 오디오: BR bank 54개(성공 1, 부분 53 — FSB 스트림 포함 bank는 코덱 미해석으로 부분 유지). GUID override 3,490행: BR bank 객체 대상 발견 3,485, 미발견 5. event 이름 namespace {'BR_strings': 86, 'not_in_either_strings_table': 3404}. 코덱·재생 NOT_RUN(`audio_override_event_resolution.jsonl`, `audio_declarations.jsonl`).
- 셰이더(.cg/.pssl/.glsl), 폰트(.fnt), .tga, 영상(.mp4/.ogv/.sub)은 미지원(해시만). 미지원은 사용 불가를 뜻하지 않는다.
- 원본 이미지·음원·영상·자막 본문은 산출물에 포함하지 않았다.
