# SFM Video (BM12, LLE 배포 동봉) — 콘텐츠 분석 Rev.2 (2026-12-19)

정적 분석이며 게임·exe는 실행하지 않았다. 기준선은 현재 DD1 설치본(+CC·CoM·SB·Musketeer, Fire's Edge와 dlc/000000_seidoreiseijyo_kr은 기준선에서 뺌). 근거 수준: **확인**(파일에서 직접 셈) / **추정**(이름·구조로 판단) / **미확인**(실행 필요). 전체 수치: `other_mod_metrics.json`, 카드: `mod_cards_all.json`.

## 0. 요약
- 유형: 외형·리소스, 형태 데이터, 모드 종류 추가 + 1, 설치 위치 mods, 파일 68개 89.6 MB(카드 자동 판정, 확인).
- 성인 영상 갤러리 모드다. 기념비(statue) 미디어 목록과 플롯 퀘스트 보상 영상을 바꾼다(확인).
- 영상 33개를 참조하지만 모드 안 영상은 16개뿐이고, 그것도 `video/.backup/` 아래에 있어 게임이 찾는 `video/<이름>.ogv` 경로에 없다. 영상은 설치 폴더 `video/`에 직접 넣는 방식(모드 종류 5)을 전제로 한 배포로 보인다(추정). 현재 설치 폴더 video/에는 DD1 원본 3개뿐이다(확인).
- 충돌(설치 표본 간): Vermintide 낮음(같은 경로 1); Pitch Black Dungeon 낮음(같은 경로 1); Lustiest Lair Expanded v1.8.7 낮음(같은 경로 1).

## 7. 리소스

영상·이미지·현지화가 대부분이고, 데이터는 json 2개(기념비 미디어 목록, 플롯 퀘스트)만 바꾼다(확인).
- 필수 수치(확인): 이미지 추가 35·덮어쓰기 1(그중 원본과 같은 사본 0), Spine 추가 0·덮어쓰기 0(같은 사본 0), 오디오 뱅크 0·오디오 연결 json 0, 영상 16, DLL 0, darkest 데이터 추가 0·덮어쓰기 0(같은 사본 0), json 데이터 추가 0·덮어쓰기 2, 현지화 13. 파일별 목록: `other_mod_metrics.json`의 OM_sfm_video.resources, 카드 `mod_cards_all.json`.
- DD1 대비: 원본 경로를 덮어쓰는 파일 2개(그중 원본과 바이트까지 같은 사본 0개, 실제로 바뀌는 것 2개), 원본에 없는 새 경로 66개(확인).
- `campaign/town/buildings/statue/statue_media_info.json`을 통째로 덮어써 DD1 원본 분류 5개(prologue, dd_entries, boss_entries, epilog, backerjournal)와 영상 3개가 사라지고 hentai 분류 1개·영상 33개만 남는다(확인).
- `campaign/quest/quest.plot_quests.json` 덮어쓰기: DD1 플롯 퀘스트 34개 중 33개에 `post_raid_video`를 더했다. tutorial 퀘스트의 `is_stall_enabled false`가 빠졌다(확인: 값 비교, 미확인: 게임 영향).
- `cheat/` 폴더에는 모든 영상을 처음부터 열어 두는 다른 판 statue_media_info.json이 있다. 손으로 바꿔 끼우는 선택지다(확인: access_only_if_previously_viewed true→false).
- 현지화 hentai_*.loc2 13개는 LLE와 같은 이름 계열이다(LLE 의존 후보, 추정).

## 8. 확인 필요

- 영상 파일을 모드 폴더 `video/`에 두면 게임이 읽는지, 설치 폴더에만 두어야 하는지(실행 필요).
- DD1 원본 기념비 영상(프롤로그·보스 기록)이 사라지는 문제를 사용자가 의도했는지.
