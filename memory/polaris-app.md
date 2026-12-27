Saved 2026-12-27 14:38 UTC, commit 6742d3bb

**State:** part 1 of the app (#154) is live: 0.1, ef1f054 on `main`, "Under construction", https://boaznahum.github.io/cubes-solutions/apps/polaris-cube/ . `apps/polaris-cube/PLAN.md`: what is done, what is to do, all test commands.

**In work: 0.2,** commit 6742d3bb on `claude/role-polaris-app`, not on `main`. A reader sees no change. It has: the clips' new moves in `src/guide.js`; the QA's branch `claude/polaris-qa` 9f782117 merged in (tests, workflow `polaris-app.yml`, the clips' scripts); `build/from_guide.py` reads the checkout, no other branch; the Polaris line, column and #154 in `apps/HOW-TO-MAKE-AN-APP.md`. The page's files are those of 166f9c43, which the QA found good.
- **Tests:** `python3 test/qa.py` on 72bad256: 16 of 18 ok. "common page": one line of the 3x3 app (#182), not ours, the same on `main`. "buttons, phone": 40 s were too few on a computer without a graphics card (12 quick taps took 48.6 s, all played); the limit is 150 s now, and `node test/buttons.cjs 390 664` runs again.
- **Next:** that test ok → write the QA the commit → its look at the common page and `from_guide.py` → its OK → `main` in one push: `apps/polaris-cube/`, `tools/polaris-cube/` (the QA's and the clips' files), the workflow, the common page. Then look at the live page and at the workflow's run, write the QA.

**Waits:** part 2, the guide's steps. The plan is in #154 (comment 8121431840), agreed with the QA. Nothing of it is built until the QA writes that Boaz has approved the guide. First its logic without a page, with the count of moves and cases. "Ready cubes first, photos later?" goes to Boaz through the QA.

**Pushing to `main`:** Boaz typed in this session's chat: "You may always push to main after the QA has approved, without asking me." A new session may be blocked by the permission check: then stop, tell the QA, no way round. One clean commit on top of `origin/main`.

**To do, no hurry:** a reload loses the reader's cube (the other apps keep it); on a phone that needs more than a second for a picture the drawing doesn't get coarser (`moving()` in `src/app.js`).

**Not known:** speed on a real phone. `apps/shared/test/loader.cjs` waits for `#choose`, which comes with the steps.

**The words (Boaz, through the QA):** "In the cube shape nothing turns. First twist every corner half a click." "Turn" is only the full corner or the whole puzzle, "twist" only one corner with its leaves. A switched-off button shows the sentence, never nothing.

**#180** waits for the next shared change: commit fda1674 on this branch is that change alone (cherry-pick it).

**Rules:** questions go to the QA, no pictures to Boaz from here, don't change `apps/shared` or the other apps.

**Good to know**
- `pip install shapely==2.2.0 bpy pillow numpy` for the shape and Blender's pictures. The light in `render.js` is fitted by hand (`test/colours.py`).
- This computer needs about 2 s for one picture of the cube: browser tests one at a time, in the background, with long limits.
- The site needs one to two minutes after a push; until then a new page says 404. `gh pr` and `gh issue` don't work, only `gh api`.
- The skewb app (`engine.js`, `way.js`, `test/stress.py`) is the model for "the guide decides".
