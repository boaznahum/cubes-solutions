Saved 2026-12-29 06:03 UTC, commit 453b342f

**State on 29 December 2026, 06:20 UTC.** #140 "My cubes" LIVE in all five apps (572c732d), apps/shared/cubes.js. Left in #140: the row of buttons under the drawing; the manager is asked: wait for the play mode (#211) or begin. Nothing in work, nothing off main.

**Good to know**
- "My cubes" changed: apps/shared/test/cubes.cjs APP [live], tools/cube-infra/same_cubes.cjs OLD_CHECKOUT. The bandaged app keeps its own store, src/mine.js. Never change the keys in the browser.
- app.css of the bandaged app changed: python3 build/stamp.py in it.
- All tests of the four other apps need more than 2 hours: one app per background command. Red tests again: red_again.py (branch and main side by side; compare the REASONS), comments_parts.sh, guide_runs.sh for the long Polaris walks. Nothing else beside them.
- Red on main too: bandaged #75, menu.cjs, Hebrew page (cube 4), second_tap.cjs; Polaris "844x390 steps" (#208); Skewb jump.cjs; common page (#208); issue by issue (#209, #211 have no test).
- for_main.sh, then look that it is one commit and that origin/main has it, before "on main".
- To see a version on the site look for "VERSION = 'x.y'".
- The mark in the code is still called `orange`, on purpose. To the manager only with wake.sh.
