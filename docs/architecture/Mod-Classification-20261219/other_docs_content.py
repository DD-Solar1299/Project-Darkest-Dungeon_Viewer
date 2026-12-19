# per-mod facts (checked in this session); executed by write_other_docs.py
doc('OM_sfm_video', 'SFM Video (BM12, LLE 배포 동봉)',
 ["- 성인 영상 갤러리 모드다. 기념비(statue) 미디어 목록과 플롯 퀘스트 보상 영상을 바꾼다(확인).",
  "- 영상 33개를 참조하지만 모드 안 영상은 16개뿐이고, 그것도 `video/.backup/` 아래에 있어 게임이 찾는 `video/<이름>.ogv` 경로에 없다. 영상은 설치 폴더 `video/`에 직접 넣는 방식(모드 종류 5)을 전제로 한 배포로 보인다(추정). 현재 설치 폴더 video/에는 DD1 원본 3개뿐이다(확인)."],
 [("## 7. 리소스", [
   "영상·이미지·현지화가 대부분이고, 데이터는 json 2개(기념비 미디어 목록, 플롯 퀘스트)만 바꾼다(확인).",
   res_line('OM_sfm_video'), dd1_line('OM_sfm_video'),
   "- `campaign/town/buildings/statue/statue_media_info.json`을 통째로 덮어써 DD1 원본 분류 5개(prologue, dd_entries, boss_entries, epilog, backerjournal)와 영상 3개가 사라지고 hentai 분류 1개·영상 33개만 남는다(확인).",
   "- `campaign/quest/quest.plot_quests.json` 덮어쓰기: DD1 플롯 퀘스트 34개 중 33개에 `post_raid_video`를 더했다. tutorial 퀘스트의 `is_stall_enabled false`가 빠졌다(확인: 값 비교, 미확인: 게임 영향).",
   "- `cheat/` 폴더에는 모든 영상을 처음부터 열어 두는 다른 판 statue_media_info.json이 있다. 손으로 바꿔 끼우는 선택지다(확인: access_only_if_previously_viewed true→false).",
   "- 현지화 hentai_*.loc2 13개는 LLE와 같은 이름 계열이다(LLE 의존 후보, 추정)."])],
 ["- 영상 파일을 모드 폴더 `video/`에 두면 게임이 읽는지, 설치 폴더에만 두어야 하는지(실행 필요).",
  "- DD1 원본 기념비 영상(프롤로그·보스 기록)이 사라지는 문제를 사용자가 의도했는지."])

doc('OM_lle_ui', 'Lustiest Lair: Expanded UI Overhaul (LLE UI)',
 ["- LLE용 UI 교체 모드다. 화면 이미지 502개를 덮어쓰고 레이아웃 darkest 12개를 바꾼다(확인). 영웅·몬스터 데이터는 바꾸지 않는다."],
 [("## 7. 리소스", [
   "UI 이미지 교체가 중심이고, 레이아웃 파일로 패널 배치를 함께 바꾼다(확인).",
   res_line('OM_lle_ui'), dd1_line('OM_lle_ui'),
   "- 바뀐 레이아웃(DD1 대비 차이 줄 수): colours/base.colours 148, shared/character/character.layout 120, shared/hero/hero.layout 34, panel.monster 26, resistance.layout 24, town.layout 24, panel.hero 10, quirk.layout 8, raid_results.layout 4, raid.lighting 4, resolve_level_bar.anim 2, realm_inventory.layout 0(같은 내용)(확인).",
   "- heroes/ 아래 16개 영웅 폴더와 dollmaid 폴더에 UI용 이미지만 넣는다. dollmaid는 LLE 영웅이라 LLE 의존 후보다(추정)."])],
 ["- LLE 없이 dollmaid 이미지가 문제를 일으키는지(실행 필요).", "- PBD·BR Visual Intensity와 같은 경로 이미지가 겹친다(모드 목록 위 모드가 이김)."])

doc('OM_ws_3397540211', 'Immersive Weald Backgrounds (Workshop 3397540211)',
 ["- 숲(weald) 지역 배경 교체 모드다. 배경 이미지 54개를 덮어쓰고 68개를 더하며, 통로 배경 움직임 설정 `dungeons/weald/dungeon_animations.darkest`를 새로 넣는다(확인)."],
 [("## 7. 리소스", [
   "숲 배경 이미지와 배경 움직임 설정만 바꾸는 외형 모드다(확인).",
   res_line('OM_ws_3397540211'), dd1_line('OM_ws_3397540211'),
   "- dungeon_animations.darkest는 DD1 원본에 없는 파일 이름이다(`corridor_animation_data_N` 블록, 배경·중경·전경 이동 값). 엔진이 읽는 이름인지는 Darkest.exe 대조가 필요하다(미확인)."])],
 ["- dungeon_animations.darkest가 실제로 적용되는지(실행 필요)."])

doc('OM_ws_3642705386', 'Little bandits (Workshop 3642705386)',
 ["- 도적(brigand_blood·cutthroat·fusilier A~C) 외형 교체 모드다. info·art darkest 18개는 DD1 원본과 바이트까지 같은 사본이라, 실제로 바뀌는 것은 Spine·이미지뿐이다(확인)."],
 [("## 7. 리소스", [
   "도적 3계열 9개 변형의 Spine과 이미지만 실제로 바뀐다(확인).",
   res_line('OM_ws_3642705386'), dd1_line('OM_ws_3642705386'),
   "- 같은 사본 darkest 18개는 효과가 없지만, 다른 모드가 같은 몬스터 info를 바꾸면 모드 목록 순서에 따라 그 변경을 되돌린다(PBD와 같은 경로 27개, 확인: 경로, 추정: 영향)."])],
 ["- PBD 위에 두면 PBD의 도적 수치 변경이 원본으로 돌아가는지(실행 필요)."])

doc('OM_ws_3855418753', 'Elite bandit change (Workshop 3855418753)',
 ["- 도적 9계열(barrel, blood, cannon, cutthroat, fuseman, fusilier, hunter, raider, sapper)의 Spine과 이미지만 덮어쓰는 순수 외형 모드다(확인). 데이터 파일은 없다."],
 [("## 7. 리소스", [
   "데이터 없이 리소스만 덮어쓴다(확인).",
   res_line('OM_ws_3855418753'), dd1_line('OM_ws_3855418753'),
   "- Little bandits와 같은 경로 9개가 겹친다. 둘 다 쓰면 모드 목록 위 모드의 외형이 보인다(확인: 경로, 규칙은 GR-LAB 실측)."])],
 ["- 없음(외형만)."])

doc('OM_dd_mod_lib', 'DD Mod Lib (DDModLoader 기능 모음)',
 ["- DDModLoader용 DLL 14개 묶음이다. 데이터 파일이 없고 모두 DLL이다(모드 종류 4, 확인).",
  "- 데이터 모드가 DDModLoader 확장 필드(buff_icon, <type>_type_additional_effect_ids, immune_*, level_cap:, level_up_buff:)를 쓰면 이 라이브러리가 필요하다(추정: 파일 이름과 DDModLoader 기능 문서 대응). DLL 내부 분석은 DLL 분석 쪽 담당이다."],
 [("## 7. 리소스", [
   "리소스·데이터는 없고 DLL만 있다(확인).",
   res_line('OM_dd_mod_lib'), dd1_line('OM_dd_mod_lib'),
   "- DLL: buff_icon, custom_type_effects, dd_immune, hero_level_cap, level_up_buff, hero_aura, scroll_wheel, DeathBlowCapMod, ProtectionCapMod, DarkestCrashFix, FmodCrashFix, SpineFix, DDCore, MinHook.x64(후킹 라이브러리)(확인: 파일 목록). 원본 게임 파일은 덮어쓰지 않는다."])],
 ["- 각 DLL이 요구하는 게임 빌드(DLL 분석 쪽 확인)."])

doc('OM_hero_skin_viewer', 'Hero Skin Viewer 1.5',
 ["- 영웅 정보창 확대·모션 미리보기 DLL 모드다(모드 종류 4). 데이터는 오디오 연결 json 1개뿐이고, C 소스와 .inc 파일이 함께 들어 있다(확인).",
  "- README 기준 대상은 DD1 빌드 28385 Windows 64비트, DDModLoader 필요, DD Mod Lib 개별 DLL에는 의존하지 않는다(확인: 동봉 문서)."],
 [("## 7. 리소스", [
   "DLL 1개와 오디오 연결 json 1개가 전부다(확인).",
   res_line('OM_hero_skin_viewer'), dd1_line('OM_hero_skin_viewer'),
   "- `audio/hero_skin_viewer.town.load_order.json`은 마을에서 영웅 사운드 뱅크를 읽게 한다(README 설명, 추정). 원본 파일은 덮어쓰지 않는다.",
   "- 실제 DLL은 `mods/Hero Skin Viewer 1.5/mods/Hero_Skin_Viewer_1_5/` 안에 있다. README는 게임의 `mods/` 바로 아래에 `Hero_Skin_Viewer_1_5` 폴더를 복사하라고 안내하므로, 지금 위치는 배포 ZIP 구조째 한 단계 더 들어가 있다(확인: 경로). 게임 데이터 모드는 `mods/<모드>/` 바로 아래만 인식한다(mod-load-rules, 사용자 확인)."])],
 ["- 지금 위치에서 DDModLoader가 DLL을 찾는지, 게임이 오디오 연결 json을 읽는지(실행 필요). 안 되면 안쪽 폴더를 mods/ 바로 아래로 옮기는 안내가 필요하다."])

doc('OM_dlc_seidoreiseijyo', 'seidoreiseijyo_kr (dlc 폴더에 설치된 영웅 모드)',
 ["- 새 영웅 seidoreiseijyo 1명을 넣는 모드인데, mods가 아니라 설치 폴더 `dlc/000000_seidoreiseijyo_kr`에 들어 있다. 게임이 `dlc/[0-9]+_.*` 형태만 인식하는 점을 이용한 비공식 설치라 모드 종류 5(틀 밖)다(확인: 경로, mod-load-rules).",
  "- 공식 SB DLC와 같은 방식으로 `default.camping_skills.json`을 원본+영웅 추가 형태로 덮어쓰고, 역마차 첫 모집 영웅 vestal을 seidoreiseijyo로 바꾼다(확인)."],
 [("## 1. 영웅", hero_block('OM_dlc_seidoreiseijyo', [
   "새 영웅 1명이고 DD1 영웅은 바꾸지 않는다(확인).",
   "- 야영 스킬 4개(sexualservice, blessedbodycamp, milktank, allnighttoture), 업그레이드 트리 9개, 마을 이벤트 2개(bonus_recruit_seidoreiseijyo, first_seidoreiseijyo)(확인).",
   "- `raid/camping/default.camping_skills.json`: DD1 64개 중 encourage·first_aid·pep_talk 3개의 hero_classes에 seidoreiseijyo를 더함. `stage_coach.building.json`(기본·radiant 2곳): first_hero_classes의 vestal → seidoreiseijyo(확인)."])),
  ("## 4. 전투 체계", ["효과 62개를 새로 정의하고 원본 전투 규칙은 바꾸지 않는다(확인).", combat_line('OM_dlc_seidoreiseijyo'),
   "- `.on_miss_true`(5곳)는 `.on_miss true`의 공백 누락 오타로 보인다. 게임이 무시하면 해당 효과는 빗나갈 때 적용되지 않는다(확인: exe 목록 대조, 미확인: 동작)."]),
  ("## 7. 리소스", ["영웅 스프라이트·Spine이 대부분이다(확인).", res_line('OM_dlc_seidoreiseijyo'), dd1_line('OM_dlc_seidoreiseijyo'),
   "- SB 이벤트 이미지 2개를 같은 내용으로 복사했고, `localization/CC_koreana.loc2`(CC 한국어)를 덮어쓴다. 오디오는 load_order·guid_overrides json으로 다른 사운드에 연결한다(확인: 파일, 추정: 연결 대상)."])],
 ["- CC_koreana.loc2 덮어쓰기가 CC 한국어 문구를 바꾸는지(내용 비교 필요).",
  "- LLE·PBD도 default.camping_skills.json을 통째로 덮어써 충돌 높음. dlc 폴더는 모드보다 먼저 읽히므로 LLE·PBD를 켜면 이 영웅의 야영 스킬 연결이 사라질 수 있다(추정, MR-01 순서 근거).",
  "- 모드 종류 5라 프로그램은 설치 안내만 한다(사용자 결정)."])

doc('OM_dlc_fires_edge', "Fire's Edge (공식 DLC, 비교 기준)",
 ["- 공식 DLC다. 분류 대상이 아니라 공식 추가형 작성법의 기준으로 넣었다. features/duelist·runaway·fires_edge 구조를 쓰고, 원본 파일은 덮어쓰지 않는다(starting_roster.darkest·localization.bat·preview_icon.png는 DLC마다 두는 같은 이름 파일, 확인).",
  "- 기존 기록의 450파일은 집계 기준 차이로 보이며, 이번 목록은 584개(메타 1 제외 583)다(확인)."],
 [("## 1. 영웅", hero_block('OM_dlc_fires_edge', ["새 영웅 2명(duelist, runaway)을 추가형 파일로 넣는다(확인).", "- 장신구 25개(uncommon 7, rare 6, very_rare 6, common 4, runaway 2), 마을 이벤트 9개(the_fires_edge, tangible_legacy 등)(확인)."])),
  ("## 4. 전투 체계", ["화상(burn)·발화 계열 규칙과 효과 필드를 추가한다(확인).", combat_line('OM_dlc_fires_edge'),
   "- 위 값은 이번 기준선(Fire's Edge 제외) 대비 신규다. 실제 설치본에는 Fire's Edge가 있으므로, 다른 모드가 이 값을 써도 '원본 미사용'(종류 3)이 아니다(확인: 기준선 설정)."]),
  ("## 7. 리소스", ["이미지·Spine·현지화 추가가 대부분이다(확인).", res_line('OM_dlc_fires_edge'), dd1_line('OM_dlc_fires_edge')])],
 ["- 없음(공식 기준)."])

doc('OM_br_fasterscouting', 'BR 내장: Faster Scouting',
 ["- Black Reliquary에 들어 있는 편의 모드다. 지도 패널 `scripts/layout/panel.map.darkest` 1개를 덮어써 정찰 표시 속도를 올린다(확인)."],
 [("## 7. 리소스", ["설정 파일 1개만 바꾸는 편의 모드다(확인).", res_line('OM_br_fasterscouting'), dd1_line('OM_br_fasterscouting'),
   "- BR·DD1 원본 대비: fog_of_war `.maximum_total_reveal_time` 2.0→1.5, `.time_between_reveals` 0.4→0.1, `.tile_reveal_time` 0.4→0.1(확인). DD1에서도 같은 파일이라 그대로 쓸 수 있다(추정)."])],
 ["- 없음."])

doc('OM_br_fasterwalking', 'BR 내장: Faster Walking',
 ["- 이동 속도 편의 모드다. `shared/fasterwalking.rules.json` 추가형 파일 1개로 원정 이동 속도를 바꾼다(확인)."],
 [("## 7. 리소스", ["규칙 추가 파일 1개뿐이다(확인).", res_line('OM_br_fasterwalking'), dd1_line('OM_br_fasterwalking'),
   "- DD1 rules.json 대비: m_MaxForwardSpeed 400→600, m_MaxReverseSpeed 200→400(확인). `<이름>.rules.json` 접미사 추가형은 DLC의 crimson_court.rules.json·com.rules.json과 같은 형식이다(확인: 파일 이름, 추정: 병합 방식)."])],
 ["- rules 추가형 파일이 키 단위로 병합되는지(실행 필요)."])

for k, t, extra in [
  ('OM_br_hexer', 'BR 내장: Hexer', ["- 질병 3개(rictus, rictus_mortis, rictus_mortis_tended), 장신구 7개, 세트 1(hexer_cc), 몬스터 폴더 1개(소환체 추정)(확인)."]),
  ('OM_br_philo', 'BR 내장: Philomath', ["- 장신구 7개, 세트 1(cc_philomath)(확인)."]),
  ('OM_br_thrall', 'BR 내장: Thrall', ["- 장신구 8개(fight_pit 등급 포함), 세트 1(cc_thrall)(확인)."]),
  ('OM_br_veiled', 'BR 내장: Veiled', ["- 장신구 7개, 세트 3(cc_veiled, veiled_com_1·2). HP 구간 mode(tenhp~fullhp)로 체력에 따라 스킬이 바뀐다(확인)."])]:
    doc(k, t, ["- Black Reliquary 안 `mods/`에 든 영웅 추가 모드다. 원본 파일을 덮어쓰지 않는 추가형만 쓴다(확인). BR 본편 기준으로 만들어져 DD1 단독 동작은 미확인이다."],
        [("## 1. 영웅", hero_block(k, ["새 영웅 1명이고 DD1 영웅은 바꾸지 않는다(확인)."] + extra)),
         ("## 4. 전투 체계", ["새 영웅 전용 효과·버프만 정의한다(확인).", combat_line(k), "- DD1 대비: 원본 효과·버프 id를 다시 정의하지 않고(ID 재정의 0), 새 값은 모두 Darkest.exe 목록에 있어 모드 종류 3이다(확인: id 대조·exe 목록 대조)."]),
         ("## 7. 리소스", ["영웅 스프라이트·Spine·전용 사운드 뱅크가 대부분이다(확인).", res_line(k), dd1_line(k), "- 이미지 덮어쓰기 1개는 preview_icon.png(모드 미리보기)다(확인)."])],
        ["- DD1 단독(BR 없이)에서 BR 전용 버프·장신구 등급(crimson_court 등)을 참조해도 동작하는지(실행 필요)."])

doc('OM_br_visual_intensity', 'BR 내장: Visual Intensity',
 ["- BR의 던전 이미지 밝기·강도 조정용 외형 모드로 보인다. 던전 이미지 24개 덮어쓰기와 2개 추가, 기타 리소스 3개 덮어쓰기다(확인: 경로, 추정: 목적)."],
 [("## 7. 리소스", ["이미지만 바꾼다(확인).", res_line('OM_br_visual_intensity'), dd1_line('OM_br_visual_intensity'),
   "- DD1 원본과 같은 경로를 덮어써서 DD1에 켜도 이미지가 바뀐다. LLE UI와 같은 경로 27개가 겹친다(확인)."])],
 ["- 없음(외형만)."])
