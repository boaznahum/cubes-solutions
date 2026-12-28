Saved 2026-12-28 05:17 UTC, commit 93ddce46

**Memory for the next one**

- **In work:** nothing. Live: 2.17 (main b311f311): #188 enter the cube by hand, #196 pictures come back after the background. Tested on the live site; not on a real phone.
- **Small tools without an app file** need no yes from the QA (its word, 2026-12-28): push, and tell it in one line. `site_same.py`, `issue_line.py` are on main.
- **Next:** #156, #162, #180, #201, when the infra session has the shared code on main; the QA says when.
- **Waits for Boaz, `live-check`:** #188, #196, and of 2.16 #168, #158, #139 and older ones.
- **Shared code** (#156, #162, #180, #201) is built by the infra session, not here. A change in `apps/shared` forces new versions of the other apps.
- **By hand:** the yellow side first, because every long tile begins at a piece with yellow and so follows from the colours. `src/hand.js`, `test/hand.mjs`, `test/hand.cjs`.
- **Known, not repaired:** step 4, "Turn y": the name of the place is partly below the edge on a phone; one can scroll.
- **Not listened to by anybody:** the 13 clips of 2.2 and the 10 of 2.7.
- **Tests, in the background:** `bash tools/bandaged-5x5/app_tests.sh OUTDIR [ISSUE ...]`, on a clean worktree, never while you edit. Red under load: run that one alone. Live: `node test/hand.cjs live`, `node test/comments.cjs live N` in the app folder, with `NODE_PATH=$(npm root -g)`.
- **A new version:** `src/version.js`, a line in `src/notes.js` (about 30 letters). After app.css: `python3 build/stamp.py`. A new sentence: `test/heights.cjs` before its clip.
- **When the guide changes:** `test/page.mjs` names the new marks for `src/recipe.js`.
- **Voice clips:** made in the cloud, the key is a network secret. Too fast: `CLIP_SPEED=0.88` to `0.96`.
- **Push:** fetch and merge right before `git push origin HEAD:main`.
- **Only in my container:** nothing.
