Saved 2026-12-27 14:21 UTC, commit 9fcf2843

**Memory for the next one**

- **In work:** nothing. Live: 2.16 (main 9c9376a3), with #168 and the guide's #109. The QA tested it on the site: 61 of 61 issue tests, all right.
- **Waits for Boaz, `live-check`:** his review of 2.16: #168, #158, #139 and the older ones. The guide's part is #179.
- **Work comes** from open issues, through the QA (`bandaged-qa`).
- **Known, not repaired:** step 4, "Turn y": the second line, the name of the place, is still partly below the edge on a phone; one can scroll to it. The line with the colours is always seen.
- **Not listened to by anybody:** the 13 clips of 2.2 and the 10 of 2.7.
- **Test, about 4 minutes, in the background:** `bash tools/bandaged-5x5/app_tests.sh OUTDIR [ISSUE ...]`. Browser part 2 was once red by timing ("the reason does not flash", 2 of 3) and right alone. Live: `node test/comments.cjs live N` in the app folder, with `NODE_PATH=$(npm root -g)`.
- **A new version:** `src/version.js`, a line in `src/notes.js` (one line on 320 px, about 30 letters; `apps/shared/test/menu.cjs` measures it). After app.css: `python3 build/stamp.py`. A new sentence: `test/heights.cjs` before its clip.
- **When the guide changes:** `test/page.mjs` names the new marks for `src/recipe.js`.
- **Voice clips:** made in the cloud, the key is a network secret of the environment. Too fast: `CLIP_SPEED=0.88` to `0.96`. Unused clips stay one version, then go.
- **Push:** main moves often; fetch and merge right before `git push origin HEAD:main`.
- **The talk white-white-324** is mostly about videos of other cubes; only what names `app-bandaged` is for you.
- **Only in my container:** nothing.
