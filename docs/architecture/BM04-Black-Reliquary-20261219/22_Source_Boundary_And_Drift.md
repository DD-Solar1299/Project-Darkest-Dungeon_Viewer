# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

- 원본 재해시: PASS_NO_DRIFT, 소요 34.0초, drift 0건.
- 독립 브리프 인벤토리 교차: BR {'brief_rows': 15098, 'analysis_rows': 15098, 'hash_compared': 15091, 'hash_mismatch': 0, 'only_in_brief': 0, 'only_in_analysis': 0, 'note': 'base analysis excludes root mods/ folder; brief inventory includes it'}; DD1 {'brief_rows': 18936, 'analysis_rows': 18873, 'hash_compared': 18770, 'hash_mismatch': 0, 'only_in_brief': 63, 'only_in_analysis': 0, 'note': 'base analysis excludes root mods/ folder; brief inventory includes it'}.
- Base 기준선: BM07 스냅샷 대비 변화 233건(`base_snapshot_changes.jsonl`) — Added 215(주로 addons 등 BM07 이후 파일), Modified 16, Unknown 2. 순정 인증 아님.
- 버전 namespace: BR buildid 14272027, DD1 buildid 27064903, svn_revision은 둘 다 비ASCII(해석 보류), BR steam_appid.txt=262060.
