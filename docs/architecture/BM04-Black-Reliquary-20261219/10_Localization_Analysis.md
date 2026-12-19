# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

XML 문자열은 english만 23,364 entry(BR_*.string_table.xml 7종 + 기존 형식 파일). Base 대비 Added 9,593 / Modified 1,326 / Unchanged 12,445.

LOC2 6개(english.loc2 + nx/pc/ps4/psv/xb1 플랫폼별): 항목 수 [15480, 206, 70, 126, 213, 174]. hash53 대응: {'unique_hash_match': 15901, 'no_XML_hash_match': 368}. 플랫폼 LOC2의 XML 미일치는 플랫폼 전용 문자열 후보이며 누락으로 환산하지 않는다.

이슈 후보: {'duplicate_definition_candidate': 3406, 'protected_token_difference_candidate': 259}. 중복 정의는 같은 ID가 여러 string_table에 있는 경우이며 엔진 우선순위는 미검증. 보호 토큰 차이 후보 259건은 Base 같은 ID와 토큰 구성이 다른 경우.

한국어 등 다른 언어 XML은 BR 설치본에 없다(번역 작업 시 신규 언어 파일이 필요한지 여부는 엔진 검증 전 미확정). 문자열 본문은 복제하지 않았다.
