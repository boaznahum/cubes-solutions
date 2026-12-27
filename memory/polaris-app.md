Saved 2026-12-27 13:23 UTC, commit b46e67a

**State:** the first part of the app (#154) is live: commit ef1f054 on `main` (2026-12-27), https://boaznahum.github.io/cubes-solutions/apps/polaris-cube/ , version 0.1, "Under construction": a live cube to turn. Looked at live on two phone sizes, ok. The QA was told and tests it there too. `apps/polaris-cube/PLAN.md`: what is done, all test commands, and two things that look like faults and aren't.

**Pushing to `main`:** Boaz typed in this session's chat: "You may push your Polaris work to main now. You may always push to main after the QA has approved, without asking me." Before that the permission check had blocked the push. A new session may be blocked again: then stop, tell the QA, no way round. One clean commit with only `apps/polaris-cube/` on top of `origin/main`.

**Next**
1. The QA finds something on the live page: repair it, a higher version, the QA's OK, push.
2. The next part waits for an order from the QA: the guide's steps, words and voice, when the guide is on `main`. The list of apps and the sitemap are the manager's.

**Not done or not known:** speed on a real phone; `loader.cjs` (waits for `#choose`, comes with the steps), so the update after a new version is untested.

**The words (Boaz, through the QA):** "In the cube shape nothing turns. First twist every corner half a click." "Turn" is only the full corner or the whole puzzle, "twist" only one corner with its leaves. A switched-off button shows the sentence, never nothing.

**#180** waits for the next shared change: commit fda1674 on this branch is that change alone (cherry-pick it). `menu.cjs` passed for 3x3, bandaged and Skewb with it.

**Rules:** questions go to the QA, no pictures to Boaz from here, don't change `apps/shared` or the other apps.

**Later:** `tools/app-page-check.py`, the row in `apps/HOW-TO-MAKE-AN-APP.md`, a workflow, Hebrew.

**Good to know**
- `pip install shapely==2.2.0 bpy pillow numpy` for the shape and Blender's pictures. Shape: 6593f15 of the Guide. The light in `render.js` is fitted by hand (`test/colours.py`).
- This computer draws WebGL slowly: browser tests one page at a time or in the background, long timeouts.
- The site needs one to two minutes after a push; until then the page says 404.
- `gh pr` and `gh issue` don't work, only `gh api`.
