# BM04 — Black Reliquary 통합 정적 분석

2026-12-19 KST. 원본 게임 폴더·Steam·Save·프로젝트·확정 요구사항 변경 없음. 게임·실행 파일 실행 NOT_RUN. 확인=파일·구조·해시에서 관측, 추정=의미·적용 후보, 미확인=엔진·로드·실제 동작.

## 실패 파일

- `shared/hero/backer_heroes.json`: 초기 오류 `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xb1 in position 1: invalid `. 첫 8바이트 `01b1000000000000` → DSON_STRUCTURE_HYPOTHESIS_SUPPORTED (objects 382, fields 3423). 분류: binary DSON container with .json extension (not text JSON); not a corruption claim.

## 부분 판정 사유

- .darkest 19개: nonrecord statement / unterminated quote / attached property boundary (no whitespace before .attr).
- bank: {'has_FSB_streams': 53}.
- PNG: monsters/ac_battle_start_effect/anim/ac_battle_start_effect.sprite.combat.png (CRC 오류 0, 압축 not_attempted); monsters/ac_battle_start_effect/anim/ac_battle_start_effect.sprite.defend.png (CRC 오류 0, 압축 not_attempted); monsters/ae_ycell/anim/ae_ycell.sprite.combat.png (CRC 오류 0, 압축 not_attempted); monsters/ae_ycell/anim/ae_ycell.sprite.defend.png (CRC 오류 0, 압축 not_attempted).
- LOC2: all LOC2 kept partial by policy: flags/engine semantics unknown. txt/log: hash/size only by privacy policy.

원본 파일은 수정하지 않았고 복구본도 만들지 않았다.
