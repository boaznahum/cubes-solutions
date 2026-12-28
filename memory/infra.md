Saved 2026-12-28 22:04 UTC, commit 1fed6670

**State on 28 December 2026, night. Shut down on Boaz's word (all sessions). NOT READY: #207 is not live.**

**#140, the shared drawing: LIVE** (113daaaf) in all five apps, looked at on the site. Left: "My cubes" and its buttons, not begun.

**In work: #207, a voice clip that hangs.** Repaired on `claude/role-infra` (980cc2a1, tested as dc215432, main merged since). All that the branch has and main lacks is #207 and one test repair (`arrow_look.cjs`).
- Green: 2x2, 3x3, Polaris QAs. Skewb: 58 tests by infra, 4 red, none from #207.
- Bandaged 5x5: stopped after 14 of 87. Red: menu.cjs (on main too), comments parts 1, 2, 3 of 5 (**cause not looked at**, computer overloaded). Not run: comments 4 and 5 and the rest.
- The manager said: don't open the bandaged or Skewb teams for it, infra runs their tests.

**Next**
1. Bandaged comments parts, one at a time with nothing beside, here and on main; then the rest of its tests (`apps/shared/test/all.py --only bandaged-5x5-step2`).
2. Merge main, take the next version numbers. The 3x3 app has 1.27 waiting on its own branch (#209, #210, f0425d13) and goes first; then #207 is 1.28 there. Branch now: 2x2 1.21, 3x3 1.27, bandaged 2.25, Polaris 1.10, Skewb 1.21.
3. `python3 tools/app-version-check.py`, `python3 tools/contact.py`, `tools/cube-infra/for_main.sh`, push, look at the five apps on the site. Tell the QAs (the 2x2 QA wants the commit) and the manager, state in #207, label live-check.
4. Later, if wanted (2x2 and 3x3 QAs): if no clip ever comes, each sentence waits 10 s; wait less after the first one.

**Good to know**
- Look at main's version numbers right before a push: they were taken twice.
- `menu.cjs` doesn't run for Polaris ("NOT RUN", exit 0): use its own `page.cjs`.
- Red on this slow computer, on main too: bandaged menu.cjs ("to page 4"), Polaris comments 202 and flash.cjs, Skewb jump.cjs and voice_button.cjs, app-page-check.py. Polaris "844x390 steps" is #208.
- all.py runs the bandaged comments parts together and overloads the computer (load 18).
- Long Polaris walks: `tools/cube-infra/guide_runs.sh`, 20 minutes each, 3 at a time at most, nothing beside them.
- `tools/bandaged-5x5/video/youtube.py` can't make part3-step2 (StopIteration in make.py, `outlined`); older fault, for the bandaged video team, the manager knows.
- `build/preview.py` of the bandaged app says "Step 6 could not be read from the guide", on main too; nobody told.
- The mark in the code is still called `orange`, on purpose; the colours are in `apps/shared/marks.js`.
- To the manager only with `bash tools/manager/wake.sh add infra < message.md`.
