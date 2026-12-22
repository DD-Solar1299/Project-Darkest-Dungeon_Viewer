# 다른 모드 16종 분류·분석 (2026-12-19)

오버홀 7종에 쓴 분류 기준(7축)과 콘텐츠 분석 기준(유형별 필수 절)을 작은 모드에 그대로 적용했다. 정적 분석이며 게임·exe는 실행하지 않았고, 사용자 PC의 원본 파일은 읽기만 했다.

- 대상: 사용자 PC에서 찾은 9종(LLE 배포 폴더 2, Workshop 3, mods 2, dlc 폴더 2)과 Black Reliquary 안의 내장 모드 7종.
- 기준선: 현재 DD1 설치본. 이번에는 Fire's Edge와 `dlc/000000_seidoreiseijyo_kr`을 기준선에서 뺐다(둘 다 분류 대상이라서). 오버홀 7종의 판정은 이 변경 뒤에도 그대로다(확인).
- 카드: `mod_cards_all.json`(23종), 표: `31_Mod_Cards_All.md`, 충돌: `conflict_matrix_all.json`, 개별 분석: `other_mods/OM_*_06_Content_Analysis_Rev2.md`, 점수: `33_Content_Quality_Scores.md`.

## 1. 분류 결과

| 모드 | 유형 | 모드 종류 | 핵심 |
|---|---|---|---|
| SFM Video (BM12) | 외형·리소스 | 추가 + 1 (+5 후보) | 기념비 미디어 목록을 통째로 바꿔 DD1 원본 영상 분류 5개가 사라짐. 영상 33개 참조 중 모드 안에는 16개뿐이고 `video/.backup/`에 있어 설치 폴더 직접 넣기 전제로 보임 |
| LLE UI | 지도·편의·UI | 추가 + 1 | UI 이미지 502개 덮어쓰기, 레이아웃 12개. LLE 의존 후보(dollmaid 폴더) |
| Immersive Weald Backgrounds | 외형·리소스 | 추가 + 1 | 숲 배경 54 덮어쓰기·68 추가, 원본에 없는 dungeon_animations.darkest |
| Little bandits | 외형·리소스 | 1 | info·art 18개가 원본과 같은 사본. 실제 변경은 Spine·이미지뿐 |
| Elite bandit change | 외형·리소스 | 1 | 도적 9계열 Spine·이미지만 |
| DD Mod Lib | 기능 라이브러리/DLL | 추가 + 4 | DLL 14개. DDModLoader 확장 필드를 쓰는 모드의 기반 |
| Hero Skin Viewer 1.5 | 지도·편의·UI | 추가 + 4 | DLL 1 + 오디오 연결 json 1, C 소스 동봉. 배포 ZIP 구조째 설치돼 한 단계 깊음 |
| seidoreiseijyo_kr | 영웅 추가 | 추가 + 1 + 5 | dlc 폴더에 넣은 비공식 영웅. 역마차 첫 모집 vestal→새 영웅, default.camping_skills 통째 덮어쓰기, `.on_miss_true` 오타 5곳 |
| Fire's Edge | 공식 DLC(참고) | 추가 + 1 + 3 | 공식 추가형 작성법 기준. 영웅 2, 장신구 25, 이벤트 9 |
| BR Faster Scouting | 지도·편의·UI | 1 | 정찰 표시 시간 2.0/0.4/0.4 → 1.5/0.1/0.1 |
| BR Faster Walking | 지도·편의·UI | 추가 | `fasterwalking.rules.json` 추가형, 이동 속도 400/200 → 600/400 |
| BR Hexer·Philomath·Thrall·Veiled | 영웅 추가 | 추가 + 3 | 영웅 1명씩, 원본 덮어쓰기 없음, 새 엔진 값 모두 exe 목록에 있음 |
| BR Visual Intensity | 외형·리소스 | 추가 + 1 | 던전 이미지 24 덮어쓰기 |

유형 분포: 외형·리소스 5, 지도·편의·UI 4, 영웅 추가 5, 기능 라이브러리/DLL 1, 공식 DLC 참고 1.

## 2. 이번에 판정 규칙에 더한 것

- **원본과 같은 사본 구분**: 덮어쓰기 파일 중 DD1 원본과 바이트까지 같은 파일을 따로 센다. 같은 사본 데이터만 있으면 리소스 모드로 본다(Little bandits). 같은 사본은 단독으로는 효과가 없지만, 다른 모드의 같은 파일 변경을 모드 목록 순서에 따라 되돌릴 수 있다.
- **외형·리소스 판정 보강**: 새 영웅·몬스터·DLL이 없고, 실제 데이터 파일이 3개 이하이며, 현지화를 뺀 파일의 80% 이상이 이미지·Spine·영상·오디오이면 외형·리소스.
- **모드 종류 3의 exe 대조**: 새 엔진 값은 Darkest.exe 목록(`DD1_in_frame_support_catalog_20261219.json`)에 있을 때만 3으로 센다. `<이름>_effects` 형태는 exe의 `.%s_effects` 일반 필드로 인정한다. 목록에 없는 값은 "오타·무효 후보"로 따로 적는다.
- 이 대조로 오버홀 쪽에서도 BR의 `crit_doet_apply_to_roll`(34곳, `crit_doesnt_apply_to_roll` 오타 후보)을 새로 찾았다. 다른 오버홀은 판정 변화 없음.
- **dlc 폴더 설치**: 공식 DLC가 아닌데 `dlc/` 아래에 있으면 모드 종류 5(틀 밖, 안내만).

## 3. 충돌(설치 표본 간, 높음·중간만)

| 짝 | 등급 | 이유 |
|---|---|---|
| seidoreiseijyo ↔ LLE, PBD | 높음 | `raid/camping/default.camping_skills.json` 통째 겹침. dlc는 모드보다 먼저 읽혀 LLE·PBD를 켜면 새 영웅의 야영 스킬 연결이 사라질 수 있음(추정) |
| LLE UI ↔ LLE | 중간 | 같은 경로 117(UI 이미지). 같이 쓰도록 만든 짝이라 목록 순서만 맞추면 됨 |
| LLE UI ↔ PBD | 중간 | 같은 경로 35 |
| LLE UI ↔ BR Visual Intensity | 중간 | 같은 경로 27 |
| Little bandits ↔ PBD | 중간 | 같은 경로 27. Little bandits가 위에 있으면 PBD 도적 수치가 원본으로 돌아갈 수 있음(추정) |

## 4. 남은 확인

- SFM Video 영상을 모드 폴더에서 읽는지, Hero Skin Viewer가 지금 위치에서 로드되는지, dungeon_animations.darkest가 적용되는지(모두 실행 필요).
- seidoreiseijyo의 CC_koreana.loc2 덮어쓰기 내용 비교.
- BR 내장 모드를 BR 본편 기준으로 다시 비교(BR 전용 id 참조).
- BM08~BM11과 확장 표본 11종은 원본 파일이 PC에 없어 분석하지 못했다.
