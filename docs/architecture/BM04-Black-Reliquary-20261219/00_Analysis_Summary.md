# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

## 범위

- BR(Black Reliquary, Steam app 2119270, buildid 14272027): 15,098 파일 / 1,890,869,701 bytes / 구조 레코드 91,288. 파싱 상태 {'unsupported': 391, 'partial': 94, 'success': 14605, 'unanalyzed': 7, 'failed': 1}.
- Base(DD1, app 262060, buildid 27064903): 18,873 파일(루트 mods/ 제외) / 레코드 519,160. BM07 인벤토리와 SHA가 같은 18,539 파일은 BM07 파싱 결과를 재사용했다.
- BR은 DD1 위의 모드가 아니라 DD1 엔진 기반의 **독립 제품**이다. 따라서 base→br 비교는 "덮어쓰기"가 아니라 같은 상대경로·같은 kind+ID 기준의 계보 비교이며, 부재는 삭제가 아니라 Unknown이다.
- 비교 기준: BM01(LLE)·BM02·BM03·BM05·BM06·BM07 고정 projection(비교 전용, provider 아님).

## 주요 발견

1. 파일 계보: base→br 경로 비교 Added 10,135 / Modified 4,170 / Unchanged 784 / Unknown(Base에만 존재) 13,919. 같은 경로·같은 해시로 남은 DD1 파일은 784개뿐이다.
2. 레코드 계보: base→br Added 33,717 / Modified 3,585 / Unchanged 9,820.
3. 영웅 24개 클래스 중 DD1에 없는 클래스 6개: core의 dredge·judicator, 내장 모드의 hexer·philomath·thrall·veiled. 영웅 스킬 행 3,566.
4. 몬스터 info 582개/161 family, 그중 DD1에 없는 경로 561개(trog·kvarotz·cact·wildlander·levantine·yngolian 등). Brain 514개/AI 규칙 4,674행, death_class 선언 actor 321개.
5. 기벽 408개(질병 171), 질병 진화 전이 112개(대상 미정의 0). 로스터 전염 설정 3행은 quirk_tag=vampire를 가리키지만 BR 기벽 라이브러리에 vampire 태그 기벽이 0개다 → 비활성 잔존 설정 후보(미검증).
6. 내장 모드 7개(mods/): 영웅 팩 4, 편의 2(속도), 광과민 모드 1. 같은 상대경로 덮어쓰기 후보 31건, 로드 우선순위는 미검증.
7. 오디오: BR bank 54개, GUID override 3,490행 중 GUID 대상이 BR bank에 있는 행 3,485. event 이름 3,404개는 BR·DD1 strings 어디에도 없는 BR 신규 이름(override가 이름을 정의).
8. 기법 사례 20건, 6개 비교 BM과 120행 비교: {'related_primitive_candidate': 86, 'insufficient_same_function_evidence': 13, 'shared_ID_different_fields': 13, 'exact_structural_signature': 8}.
9. 원본 재해시 결과 PASS_NO_DRIFT; 독립 브리프 인벤토리(BM04_BR_inventory_20261219)와 BR 15,091 / DD1 18,770 해시 교차 비교 불일치 0.

## 품질 비교

BM02~07과 같은 38개 산출물 기준으로 비교했다. 결과·보강 내역은 `23_Quality_Comparison.md`와 `quality_rubric_matrix.json`.

## 생성 문서

00~15 핵심 문서, 16 기법 비교, 17 파싱 실패 조사, 18 영웅·내장 모드, 19 내장 모드 덮어쓰기 후보, 20 몬스터·전투·AI, 21 질병·기벽·전염, 22 원본 경계·drift, 23 품질 비교, 24 영웅 밸런스 필드 변경, 25 다른 오버홀과의 겹침, 26 BR 상세 표, BM04_Analysis_Handoff.md.
