Saved 2026-12-27 12:53 UTC, commit 7933567

**In work:** the first part of the app (#154): a live cube to turn, "Under construction". `apps/polaris-cube/PLAN.md`: what is done, all test commands, and two things that look like faults and aren't.

**State:** commit 7933567 is finished and tested; I wrote it to the QA (2026-12-27, about 13:00 UTC). It waits for the QA's test. The shape is the Guide's 6593f15 (approved by the QA). Don't use b3cd76b.

**Next**
1. The QA finds something: repair it on the branch, write the new commit.
2. The QA says OK: put `apps/polaris-cube/` alone on `main`, "Under construction"; look at the live page; write the QA. The lists of apps and the sitemap are the manager's.

**Not done or not known:** speed on a real phone; `loader.cjs` (waits for `#choose`, comes with the steps), so the update after a new version is untested; `buttons.cjs` with the final shape ran again only on 390 664.

**The words (Boaz, through the QA 12:32):** "In the cube shape nothing turns. First twist every corner half a click." "Turn" is only the full corner or the whole puzzle, "twist" only one corner with its leaves. A switched-off button shows the sentence, never nothing.

**#180** waits for the next shared change: commit fda1674 on this branch is that change alone (cherry-pick it). `apps/shared` is as on `main`. `menu.cjs` passed for 3x3, bandaged and Skewb with it.

**Rules:** questions go to the QA, no pictures to Boaz from here, don't change `apps/shared` or the other apps. Push only to claude/role-polaris-app until the QA's OK.

**Later:** the files every app needs (`tools/app-page-check.py`), the row in `apps/HOW-TO-MAKE-AN-APP.md`, a workflow, Hebrew. The guide's steps, words and voice wait for the guide.

**Good to know**
- `pip install shapely==2.2.0 bpy pillow numpy` for the shape and Blender's pictures.
- The light in `render.js` is fitted by hand (`test/colours.py`).
- This computer draws WebGL slowly: `buttons.cjs` takes minutes, run it in the background, at most four at once.
- `test/shots.cjs OUT_DIR`: quick pictures for the eye. `gh pr` and `gh issue` don't work, only `gh api`.
