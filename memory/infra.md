Saved 2026-12-29 00:35 UTC, commit 4c16429c

**State on 29 December 2026, 00:45 UTC.** #207 LIVE in all five apps (f314417f), live-check. #140 LIVE; left in it: "My cubes" and its buttons, not begun, the manager is asked. The Polaris flag "Under construction" is live (1.10). The tools read "<cube>-live" (2f4cab7d). Nothing in work, nothing off main.

**Good to know**
- Red tests again: `tools/cube-infra/red_again.py` (branch and main side by side), `comments_parts.sh` for the bandaged comments. all.py overloads this computer: a red one counts only after a run alone.
- Red on main too: bandaged #75, menu.cjs, Hebrew page (cube 4), second_tap.cjs (250 ms); Polaris comments 202, flash.cjs; Skewb jump.cjs, voice_button.cjs.
- menu.cjs doesn't run for Polaris: its own page.cjs. Long Polaris walks: guide_runs.sh, 3 at a time at most.
- Look at main's version numbers right before a push. To see a version on the site look for "VERSION = 'x.y'", not only the number: the comment above has 1.10 in it.
- tools/bandaged-5x5/video/youtube.py can't make part3-step2 (StopIteration in make.py), the manager knows.
- The mark in the code is still called `orange`, on purpose; colours in apps/shared/marks.js. To the manager only with wake.sh.
