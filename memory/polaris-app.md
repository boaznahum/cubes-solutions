Saved 2026-12-27 14:10 UTC, commit be3056cf

**State:** part 1 of the app (#154) is live: ef1f054 on `main`, version 0.1, "Under construction", https://boaznahum.github.io/cubes-solutions/apps/polaris-cube/ . The QA tested it on the live site: good. `apps/polaris-cube/PLAN.md`: what is done, all test commands, two things that look like faults and aren't.

**Waits:** part 2, the guide's steps. The plan is in #154 (comment 8121431840), agreed with the QA with all its changes. **Nothing of it is built until the QA writes that Boaz has approved the guide** (guide live: f45e997). Then begin with its first part: the logic without a page, with the count of moves and cases. The question "ready cubes first, photos later?" goes to Boaz through the QA.

**Pushing to `main`:** Boaz typed in this session's chat: "You may always push to main after the QA has approved, without asking me." A new session may be blocked by the permission check: then stop, tell the QA, no way round. One clean commit with only `apps/polaris-cube/` on top of `origin/main`.

**Not done or not known:** speed on a real phone; `loader.cjs` (waits for `#choose`, comes with the steps), so the update after a new version is untested. The list of apps and the sitemap are the manager's.

**The words (Boaz, through the QA):** "In the cube shape nothing turns. First twist every corner half a click." "Turn" is only the full corner or the whole puzzle, "twist" only one corner with its leaves. A switched-off button shows the sentence, never nothing.

**#180** waits for the next shared change: commit fda1674 on this branch is that change alone (cherry-pick it).

**Rules:** questions go to the QA, no pictures to Boaz from here, don't change `apps/shared` or the other apps.

**Later:** `tools/app-page-check.py`, the row in `apps/HOW-TO-MAKE-AN-APP.md`, a workflow, Hebrew.

**Good to know**
- `pip install shapely==2.2.0 bpy pillow numpy` for the shape and Blender's pictures. The light in `render.js` is fitted by hand (`test/colours.py`).
- This computer draws WebGL slowly: browser tests one page at a time or in the background, long timeouts.
- The site needs one to two minutes after a push; until then a new page says 404.
- `gh pr` and `gh issue` don't work, only `gh api`.
- The skewb app (`engine.js`, `way.js`, `test/stress.py`) is the model for "the guide decides".

**Next push also takes the clips' scripts** (QA, 14:09): `tools/polaris-cube/video/*.py` and `look_pair.sh` from `origin/claude/role-polaris-video`, unchanged, no stills. I suggested to wait for the Video's new elevator (it changes `moves.py`, so `src/guide.js` is made anew: `python3 build/from_guide.py`); the QA may answer "now".
