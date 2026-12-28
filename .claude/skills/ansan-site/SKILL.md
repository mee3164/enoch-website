---
name: ansan-site
description: 에녹실용음악학원 안산점(ENOCH 안산, enoch-ansan.kr) 홈페이지를 기획 → 카피 → 개발 · 디자인 → 검수 순서로 만들거나 고친다. "안산 홈페이지", "안산점 사이트", "enoch-ansan", "/ansan-site <요청>"에 사용. 시흥점 홈페이지(site/, enoch-music.com)에는 쓰지 않는다.
---

# 안산점 홈페이지 제작 절차

기준 문서는 **`site_ansan/CLAUDE.md`** 입니다 (루트 CLAUDE.md는 시흥점 문서). 시흥점과 완전히 분리해서 일합니다.

당신은 **프로듀서**입니다. 팀원에게 순서대로 맡기고 결과를 이어 줍니다. 모든 팀원에게 "site_ansan/CLAUDE.md를 먼저 읽고, 시흥점 정보 · 파일은 쓰지도 고치지도 말 것"을 전달합니다.

| 순서 | 팀원 (`subagent_type`) | 결과물 |
|---|---|---|
| 1 | `ansan-web-planner` | `site_ansan/plan.md` |
| 2 | `ansan-web-writer` | `build.py` · `data/` 문구 |
| 3 | `ansan-web-builder` | `build.py` 구조 · CSS, `dist/`, 스크린샷 |
| 4 | `ansan-web-reviewer` | `site_ansan/review.md` |

- 작은 수정(문구 한 줄, 전화번호 등)은 해당 담당 한 명 → 검수자만 부른다.
- 수정 요청이 나오면 담당별로 다시 부르고 재검수. 최대 2회, 남은 문제는 사용자에게 보고.
- 사실이 새로 확인되면 `site_ansan/data/brand.json`과 `site_ansan/CLAUDE.md` 2번을 함께 고친다.

## 끝나면
1. 커밋 · 푸시 (작업 브랜치). 시흥 `site/dist`는 건드리지 않았는지 `git status`로 확인.
2. 배포: `site_ansan/dist/` 내용을 `mee3164/enoch-ansan` 저장소(GitHub Pages, enoch-ansan.kr)에 올린다. 저장소 권한이 없으면 사용자에게 Claude GitHub 앱에 저장소를 추가해 달라고 요청한다.
3. 사용자에게 모바일 첫 화면 스크린샷 + 바뀐 점 + 원장님께 확인할 것 보고.
