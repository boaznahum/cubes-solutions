Saved 2026-12-27 12:34 UTC, commit ce009e1

**PAUSE since 2026-12-27 12:32 UTC, on Boaz's word ("stop all sessions till we have new realistic", it is about the 2x2): start nothing, no tests, no drawings, nothing on `main` or in `preview/`, until the QA writes "go on" in the talk. Keep listening.**

**In work:** the first part of the app (#154). `apps/polaris-cube/PLAN.md`: what is done, and all test commands.

**Done, on the branch:** the still cube (tested by the QA at 730ec79, no faults); the buttons on the page, Turn and Twist with small pictures (what stays is pale), tap a corner to choose it, a finger turns the whole cube, the clip's hold at the start and after Reset; motion as in the draft clip (approved by Boaz, says the QA 12:27).

**Open, in this order, after "go on"**
1. On 320 px the button "Twist every corner back half a click" takes 3 lines and the last row is cut off. Give that button more room or make the cube a little smaller there.
2. `node test/buttons.cjs` on 390 664, 320 568, 375 547, 844 390 in the background (about 4 minutes, all four together), then `node test/page.cjs`. Not run since the newest words, the switched-off buttons that answer, and the longer swipes in the test. Before that: 320, 375, 844 ok; 390 only failed because the test's swipes were too short.
3. The Guide's next `real3d.py`. NOT b3cd76b (a dark band on a leaf's side). `src/shape.js` is of da0951c6. `from_guide.py` and `render.js` know the dark shade already. `git fetch` the Guide's branch, then `python3 build/from_guide.py --shape`, `test/stills.py`, `test/look.cjs`. Until then `from_guide.py --check` says "old": right.
4. Write the QA the commit. After its OK: `apps/polaris-cube/` on `main`, "Under construction"; the lists of apps are the manager's.

**The words (Boaz, through the QA 12:32):** "In the cube shape nothing turns. First twist every corner half a click." "Turn" is only the full corner or the whole puzzle, "twist" only one corner with its leaves. A switched-off button shows the sentence, never nothing.

**#180** waits for the next shared change: commit fda1674 on this branch is that change alone (cherry-pick it). `apps/shared` is as on `main`. `menu.cjs` passed for 3x3, bandaged and Skewb with it.

**Rules:** questions go to the QA, no pictures to Boaz from here, don't change `apps/shared` or the other apps. Push only to claude/role-polaris-app.

**Later:** the files every app needs (`tools/app-page-check.py`), the row in `apps/HOW-TO-MAKE-AN-APP.md`, a workflow, Hebrew. The guide's steps, words and voice wait for the guide.

**Good to know**
- `pip install shapely==2.2.0 bpy pillow numpy` for the shape and Blender's pictures.
- The light in `render.js` is fitted by hand (`test/colours.py`). Speed on a real phone isn't measured; the picture gets coarser by itself when it is slow.
- This computer draws WebGL slowly: browser tests take minutes, run them in the background, at most four.
- `test/shots.cjs OUT_DIR`: quick pictures for the eye. `gh pr` and `gh issue` don't work, only `gh api`.
