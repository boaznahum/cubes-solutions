Saved 2027-01-02 12:00 UTC, commit 5babe8f4

- **In work:** commit 5babe8f40 on claude/role-bandaged-app (only tests: #75, #262, picture_lost, crude_fixes) waits for the QA's "approved"; then push to main. The app is unchanged, 3.1 is live.
- **Answered to the QA (its message 201):** #280 ok (24 cubes), #316 nothing to change, again() is right already. Open for the QA: arrows go away at the first turn in all apps, CAPABILITIES.md says they stay.
- **crude_fixes.py:** the copies now have the logo; only 75 was run since, other ROUGH lines may show new results.
- **outlines.cjs:** AT=8 and 24 cubes take about 3 minutes.
- **The new clips** were only measured, nobody listened.
- **Shared tests are infra's:** never copy or change them here.
- **Boaz said no** to Back at the top in "Choose a cube" (#204).
- **Waits for Boaz, `live-check`:** #188, #196, #202, #204, #168, #158, #139 and older ones; in 3.0: #230 #250 #267 #93 #219 #258 #268 #271 #259 #265 #277 #288 #266 #276 #272 #274 #275; in 3.1: #312, #278.
- **Tests, in the background:** `bash tools/bandaged-5x5/app_tests.sh OUTDIR [ISSUE ...]` on a clean worktree. `NODE_PATH=$(npm root -g)`.
- **Voice clips:** made in the cloud, the key is a network secret. Too fast: `CLIP_SPEED=0.88` to `0.96`.
- **Push:** read the talk right before it; fetch, merge; `git push origin HEAD:main`; then `tools/bandaged-5x5/site_same.py`. Branch push refused as non-fast-forward: the clone is shallow; clone again with `--filter=blob:none`, never forced.
- **Only in my container:** nothing.
- **A new case or step in the 3x3** (moves, words) changes Step 5 here: run `test/like3.mjs`. The guide's words changed: `test/page.mjs` prints the new number for `src/recipe.js`; read the words first.
- **The full test** (`test/qa.py --here`) took 34 minutes here; its red ones often only for lack of time: run them again alone.
