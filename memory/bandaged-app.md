Saved 2027-01-02 09:53 UTC, commit 5b70c71ca

- **In work:** nothing. The night order of 2 January (lines 1 to 14 of `tools/bandaged-5x5/PLAN.md`) is done: version 3.0 is live since 2027-01-02, 7d477109f, looked at on the site, told the QA.
- **Version 3.1 is live** since 2027-01-02 (6eba6dfaf): #312, the line at 320 x 568, the cross of Step 5 in app and guide (#278). Looked at on the site, told the QA. Nothing waits.
- **The new clips** were only measured, nobody listened.
- **Shared tests are infra's:** never copy or change them here.
- **Boaz said no** to Back at the top in "Choose a cube" (#204).
- **Waits for Boaz, `live-check`:** #188, #196, #202, #204, #168, #158, #139 and older ones.
- **Tests, in the background:** `bash tools/bandaged-5x5/app_tests.sh OUTDIR [ISSUE ...]` on a clean worktree. `NODE_PATH=$(npm root -g)`.
- **Voice clips:** made in the cloud, the key is a network secret. Too fast: `CLIP_SPEED=0.88` to `0.96`.
- **Push:** read the talk right before it; fetch, merge; `git push origin HEAD:main`; then `tools/bandaged-5x5/site_same.py`. Branch push refused as non-fast-forward: the clone is shallow; clone again with `--filter=blob:none`, never forced.
- **Only in my container:** nothing.
- **Live in 3.0, Boaz looks:** #230 #250 #267 #93 #219 #258 #268 #271 #259 #265 #277 #288 #266 #276 #272 #274 #275; in 3.1: #312, #278. The QA was asked to give the labels to the manager.
- **A new case or step in the 3x3** (moves, words) changes Step 5 here: run `test/like3.mjs`. The guide's words changed: `test/page.mjs` prints the new number for `src/recipe.js`; read the words first.
- **The full test** (`test/qa.py --here`) took 34 minutes here; its red ones often only for lack of time: run them again alone.
