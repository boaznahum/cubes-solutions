Saved 2026-12-28 09:06 UTC, commit 23dce636

**Memory for the next one**

- **In work:** nothing. Live: 2.20 (main 23dce636): #188 by hand, #196 pictures come back, #203 a side held any way round, #156 pink outline (infra), #204 Back at the top of "My cubes". Tested on the live site; not on a real phone.
- **Small tools without an app file** need no yes from the QA (its word, 2026-12-28): push, and tell it in one line. `site_same.py`, `issue_line.py` are on main.
- **Next:** #162, #180, #201, when the infra session has the shared code on main; the QA says when. "Choose a cube" has its Back below the list too: the manager has asked Boaz.
- **Waits for Boaz, `live-check`:** #188, #196, #203, #204, and of 2.16 #168, #158, #139 and older ones.
- **Shared code** (#162, #180, #201) is built by the infra session, not here. A change in `apps/shared` forces new versions of the other apps.
- **By hand:** `check()` and `cubes()` in `src/hand.js`: all squares there, then the app finds how each side was held. No tap fills a whole long tile: its place is not sure before the end.
- **Known, not repaired:** step 4, "Turn y": the name of the place is partly below the edge on a phone; one can scroll.
- **Not listened to by anybody:** the 13 clips of 2.2 and the 10 of 2.7.
- **Tests, in the background:** `bash tools/bandaged-5x5/app_tests.sh OUTDIR [ISSUE ...]`, on a clean worktree, never while you edit. Red under load: run that one alone. Live: `node test/hand.cjs live`, `node test/comments.cjs live N` in the app folder, with `NODE_PATH=$(npm root -g)`.
- **A new version:** `src/version.js`, a line in `src/notes.js` (about 30 letters). After app.css: `python3 build/stamp.py`. A new sentence: `test/heights.cjs` before its clip.
- **When the guide changes:** `test/page.mjs` names the new marks for `src/recipe.js`.
- **Voice clips:** made in the cloud, the key is a network secret. Too fast: `CLIP_SPEED=0.88` to `0.96`.
- **Push:** read the talk again right before it (once a "wait" came minutes earlier, unread); fetch and merge; `git push origin HEAD:main`; then `tools/bandaged-5x5/site_same.py`, and `issue_line.py` for our line. An app feature also has its cell in `apps/HOW-TO-MAKE-AN-APP.md`.
- **Only in my container:** nothing.
