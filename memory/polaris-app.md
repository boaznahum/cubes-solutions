Saved 2026-12-27 12:21 UTC, commit 730ec79

**In work:** the first part of the app (#154). Read `apps/polaris-cube/PLAN.md`: what is done, and all test commands.

- **Done, on the branch 730ec79, reported to the QA 2026-12-27 12:2x UTC:** the still cube on the page, the menu, `live.js` (turn, twist, undo, reset, scramble; not on the page), the solver and `states.py`, #180 (`photos: false`).
- **Waits for the QA:** its test; its answer whether the buttons may come on the page now with the motion of the draft clip; who gives the 3x3, bandaged and Skewb apps new version numbers when `menu.js` goes on `main`.
- **HOLD from Boaz through the manager (12:11 UTC, "Sorry I answered too fast"):** nothing of the Polaris on the site, not in `preview/` either, until the QA writes. The motion comes last and only in `step()` of `src/cube.js`.
- **The Guide still changes 4 hidden points in `real3d.py`:** then `python3 build/from_guide.py --shape` (reads the Guide's role branch), and `test/look.cjs` again.

**Rules:** questions go to the QA, no pictures to Boaz from here, `main` only after the QA's word and then only `apps/polaris-cube/`. The list of apps and the sitemap are the manager's. In `apps/shared` only #180 was allowed.

**After the buttons:** the files that every app needs (`tools/app-page-check.py` lists them), the row and column in `apps/HOW-TO-MAKE-AN-APP.md`, a workflow. The guide's steps, words and voice wait for Boaz's yes to the guide.

**Good to know**
- `pip install shapely==2.2.0 bpy pillow numpy` for the shape and Blender's pictures; the first building takes 15 s.
- The light in `render.js` is fitted by hand to `real3d.py`'s pictures: diffuse `.98 + .11 cos`, gloss `1 / (1 + (o / 5.4)^1.23)`. Not measured on a real phone: how fast it draws.
- `gh pr` and `gh issue` don't work here, only `gh api`.
- Taking the role: the new session's branch began at `main`, so `role.sh take` said "look at the branch"; `git merge origin/claude/role-polaris-app` first solved it.
