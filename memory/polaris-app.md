Saved 2026-12-27 14:50 UTC, commit 083f1716

**State:** 0.2 of the app (#154) is live: 499c7a7b on `main`, "Under construction", https://boaznahum.github.io/cubes-solutions/apps/polaris-cube/ ; tested live on four screens. Its workflow "Polaris app" had failed for a missing Pillow; repaired with e5a24b22 on `main`. `apps/polaris-cube/PLAN.md`: what is done, what is to do, all test commands.

**In work: 0.3,** commit 083f1716 on `claude/role-polaris-app`, not on `main`: a phone that needs more than a second for a picture gets coarser ones while the cube moves; a finger that rests doesn't count as slow. New test `test/slow.cjs` (ok; it finds both faults in 0.2). The whole `test/qa.py` (about 10 minutes, in the background) runs.
- **Next:** `qa.py` ok → write the QA the commit → its OK → `main` → look at the live page and the workflow's run → write the QA.

**Waits:** part 2, the guide's steps. The plan is in #154 (comment 8121431840), agreed with the QA. Nothing of it is built until the QA writes that Boaz has approved the guide. First its logic without a page, with the count of moves and cases. "Ready cubes first, photos later?" goes to Boaz through the QA.

**Pushing to `main`:** Boaz typed in this session's chat: "You may always push to main after the QA has approved, without asking me." A new session may be blocked by the permission check: then stop, tell the QA, no way round. One clean commit on top of `origin/main`: merge `main` into the branch, look at `git diff --name-status origin/main HEAD`, then `git commit-tree HEAD^{tree} -p <main's id>` and push that commit; `main` moves every few minutes, so merge and push in one command.
- The table of `apps/HOW-TO-MAKE-AN-APP.md` conflicts often there, when another app changes a cell: main's row plus our last cell, then `tools/app-page-check.py`, the whole output, not only its last line.

**To do, no hurry:** a reload loses the reader's cube (the other apps keep it).

**Not known:** speed on a real phone. `apps/shared/test/loader.cjs` waits for `#choose`, which comes with the steps.

**The words (Boaz, through the QA):** "In the cube shape nothing turns. First twist every corner half a click." "Turn" is only the full corner or the whole puzzle, "twist" only one corner with its leaves. A switched-off button shows the sentence, never nothing. Of the final corner clip Boaz said "perfect": the app's cube keeps moving as the clips do.

**#180** waits for the next shared change: commit fda1674 on this branch is that change alone (cherry-pick it).

**Rules:** questions go to the QA, no pictures to Boaz from here, don't change `apps/shared` or the other apps.

**Good to know**
- `pip install shapely==2.2.0 bpy pillow numpy` for the shape and Blender's pictures. The light in `render.js` is fitted by hand (`test/colours.py`).
- This computer needs about 2 s for one picture of the cube: browser tests one at a time, in the background, with long limits; a "Timeout" there is first of all the test's limit.
- The workflow has only the packages it installs: try its steps in a clean `python3 -m venv`. It runs on the role's branch too, before `main`.
- The site needs one to two minutes after a push; until then a new page says 404. `gh pr` and `gh issue` don't work, only `gh api`.
- The skewb app (`engine.js`, `way.js`, `test/stress.py`) is the model for "the guide decides".
