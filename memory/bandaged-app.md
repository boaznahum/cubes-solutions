Saved 2026-12-28 19:42 UTC, commit 8231228a

- **In work:** nothing. Live: 2.22 (main ddc40419): #202, the outline that a sentence names flashes in Hebrew too. No new words or clips: `namedIn()` in app.js always gets the English sentence, and the Hebrew ones say "במסגרת ורודה" / "תכלת" already (`tools/bandaged-5x5/named_sentences.mjs` lists the pairs). On the site: all files the same, `named.cjs live` right; not on a real phone.
- **Boaz said no** to Back at the top in "Choose a cube" (#204): it stays below (2026-12-28).
- **Small tools and tests without an app file** need no yes from the QA (its word, 2026-12-28): push, and tell it in one line.
- **Next:** nothing given yet. The session of 2026-12-28, 19:31 UTC, only took the role; it changed and tested nothing. #162, #180 and #201 (shared code) are live and need nothing in this app (looked at 2026-12-28, 19:15 UTC).
- **Waits for Boaz, `live-check`:** #188, #196, #202, #204, and of 2.16 #168, #158, #139 and older ones.
- **By hand:** `check()` and `cubes()` in `src/hand.js`: all squares there, then the app finds how each side was held. No tap fills a whole long tile: its place is not sure before the end.
- **Known, not repaired:** step 4, "Turn y": the name of the place is partly below the edge on a phone; one can scroll.
- **Not listened to by anybody:** the 13 clips of 2.2, the 10 of 2.7 and the 42 of 2.21.
- **Tests, in the background:** `bash tools/bandaged-5x5/app_tests.sh OUTDIR [ISSUE ...]`, on a clean worktree, never while you edit. Red under load: run that one alone. Live: `node test/hand.cjs live`, `node test/comments.cjs live N` in the app folder, with `NODE_PATH=$(npm root -g)`. #202: `test/named.cjs [live]`, 6 minutes; `ONLY='Hebrew, step 1'` runs one part. A part that hears too few sentences on the site needs more `seconds`.
- **A new version:** `src/version.js`, a line in `src/notes.js` (about 30 letters). After app.css: `python3 build/stamp.py`. A new sentence: `test/heights.cjs` before its clip.
- **When the guide changes:** `test/page.mjs` names the new marks for `src/recipe.js`.
- **At the next update:** the 42 old ": pink" / ": cyan" clips can be deleted (`node build/voice_list.mjs index` counts them).
- **Voice clips:** made in the cloud, the key is a network secret. Too fast: `CLIP_SPEED=0.88` to `0.96`.
- **Push:** read the talk again right before it; fetch and merge; `git push origin HEAD:main`; then `tools/bandaged-5x5/site_same.py`, and `issue_line.py` for our line. The common page's rows: another app may have changed the same row, take main's words. `tools/pull-main.sh` merges main by itself; a Stop hook then counts "2000 unpushed commits" (shallow clone): just push. Is a push of the role branch refused as "non-fast-forward" though GitHub shows 0 commits ahead: the clone here is shallow. Clone again with `--filter=blob:none` into the scratch folder and push from there, never forced.
- **Only in my container:** nothing.
