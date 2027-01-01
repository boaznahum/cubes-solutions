Saved 2027-01-01 23:56 UTC, commit 60385b3c1

# Memory of 2x2-app (2027-01-01)

## In work: version 2.0, tools/2x2/PLAN.md, App lines 1 to 12 (order of the QA: blue-blue-773:qa:212)
Night order: finish today, don't stop for questions, decide by the files and write the choice in the plan. No push to main until all lines are built; then the QA gets the commit, tests once, I push once, version 2.0.
- Built and committed on `claude/role-2x2-app` (65039de16): lines 1-8 and 11.
- Now: 9 (link Tutorial, introduction before Step 1 with "Skip intro") and 10 (lessons Read the moves, In its place?, Looks broken?), by `apps/shared/tutorial.js`, model `apps/beginner-3x3/src/lesson.js` and `app.js`; the introduction at a new cube as in `apps/bandaged-3x3-tiles/src/app.js` (`introduce()`).
- Then 12: clips only for new sentences (`build/voice_list.mjs he`, `build/voice_he_clips.py`; the same sentence in the 3x3: copy its clip).
- Then: version 2.0, notes.js, README (new files and tests), new tests into `test/qa.py` (view, zoom, signs, settings, click, top, tutorial, lesson), merge main, tell the QA.

## Choices to write in the plan
Hidden faces cover every outlined square; signs belong to the piece and change only after a whole case; the lock travels during the parity's U2; the 3x3's sentence about the signs reused; `#where` smaller at 345 px and less.

## Waits for infra (white-white-324:app-2x2:2)
Take '2x2' out of `without` in `apps/shared/test/_settings.cjs`; `_settings.cjs` and `_top.cjs` take an app's name.

## How to test
- `export NODE_PATH=$(npm root -g)`; `cd apps/2x2`; everything: `python3 test/qa.py`. Change no file while page tests run: use a worktree (mine: scratchpad `base`, remove it at the end).
- `test/browser.cjs` part 3 needs 290 s; `auto.cjs` has not run since the changes.
- `ONLY=...` goes before `timeout` or through `env`.

## Learned
- `apps/shared/` belongs to infra: use it, don't change it.
- A tap on Next cuts the zoom and the outline fade short (`soon()`), or `next_twice` is red.
