Saved 2026-12-27 15:52 UTC, commit 7c59359c

**State:** 0.4 of the app (#154) is live, cb556d02 on `main`: the live cube, a reload keeps it. "Under construction" stays until all steps are in. https://boaznahum.github.io/cubes-solutions/apps/polaris-cube/ . `apps/polaris-cube/PLAN.md`: what is done, what is to do, all test commands.

**The steps may begin** (Boaz through the QA, 2026-12-27 15:37): "the guide is good for starting implement the application, but you cannot use the images in the guide. Some of them are broken. Only use the model." So: no picture file of the guide in the app, none as a pattern; the icon in `index.html` line 9 must be drawn from the model too. The guide's texts may still change: keep them in one place.

**In work: part 1 of the steps, the logic without a page: done, 7c59359c on `claude/role-polaris-app`,** not on `main`, with the QA since 15:55 with counts and four gaps of the guide. `src/see.js` (colours a reader sees), `src/engine.js` (the rules, only from colours), `src/way.js` (the whole solve), `test/way.py` (referee with `model.py`; `--count`; `broken`). 15,000 cubes solved.
- **Next, after the QA's answer:** small versions, each live after its OK: 1. the page of Step 1 with ready cubes and "Scramble a cube", 2. stars, 3. leaves and the end. "I'm lost", both languages, voice as `apps/HOW-TO-MAKE-AN-APP.md` says. The plan with six choices: #154, comment 8121431840.
- A text that doesn't work without the guide's picture: tell the QA and the Guide, don't change it in the app alone.
- Later: photos not decided; entering the cube by hand (#193) after the steps, the 2x2 builds it first (#189).

**Pushing to `main`:** Boaz typed in this session's chat: "You may always push to main after the QA has approved, without asking me." A new session may be blocked by the permission check: then stop, tell the QA, no way round. One clean commit on top of `origin/main`: merge `main` into the branch, look at `git diff --name-status origin/main HEAD`, then `git commit-tree HEAD^{tree} -p <main's id>` and push that commit; `main` moves every few minutes, so merge and push in one command. After it: `keep.cjs live`, `live.cjs`, the workflow's run, one line to the QA.
- The table of `apps/HOW-TO-MAKE-AN-APP.md` conflicts often: main's row plus our last cell, then `tools/app-page-check.py`, its whole output.

**Not known:** speed on a real phone. `apps/shared/test/loader.cjs` waits for `#choose`, which comes with the steps.

**The words (Boaz, through the QA):** "In the cube shape nothing turns. First twist every corner half a click." "Turn" is only the full corner or the whole puzzle, "twist" only one corner with its leaves. A switched-off button shows the sentence, never nothing. Of the clips Boaz said "perfect": the app's cube keeps moving as they do.

**#180** waits for the next shared change: commit fda1674 on this branch is that change alone (cherry-pick it).

**Rules:** questions go to the QA, no pictures to Boaz from here, don't change `apps/shared` or the other apps.

**Good to know**
- `pip install shapely==2.2.0 bpy pillow numpy` for the shape and Blender's pictures. The light in `render.js` is fitted by hand (`test/colours.py`).
- This computer needs about 2 s for one picture of the cube: browser tests one at a time, in the background, with long limits; a "Timeout" there is first of all the test's limit.
- The workflow has only the packages it installs: try its steps in a clean `python3 -m venv`. It runs on the role's branch too.
- The site needs one to two minutes after a push. `gh pr` and `gh issue` don't work, only `gh api`.
- The skewb app (`engine.js`, `way.js`, `guide.js`, `test/stress.py`) is the model for the page of the steps.
