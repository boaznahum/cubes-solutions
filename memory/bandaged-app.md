Saved 2027-01-02 02:06 UTC, commit bd49b156f

- **In work:** the night order of Boaz (2 January 2027): plan `tools/bandaged-5x5/PLAN.md`, lines 1-14 are mine, version 3.0. The QA's order: message orange-orange-704:bandaged-qa:186. Finish without asking; choose by the files and write in the plan what was chosen. No push to main before the QA's yes for exactly that commit: tell it the commit, it runs the one full test, then one push.
- **Done and on the branch `claude/role-bandaged-app`:** lines 1 to 10 (view.js, signs.js, settings, click, icons, arrows, one page for each row, cross as 3x3 1.49, #288).
- **Next: lines 11, 12, 13:** `src/lesson.js` after `apps/2x2/src/lesson.js`; connect `apps/shared/tutorial.js` as in `apps/2x2/src/app.js` (learn, lessons, helps, introduced, `#learn=ID`, the button "Tutorial", `.taught`, `lessons.box` in `drawing.free`). Tests `apps/shared/test/help.cjs`, `apps/beginner-3x3/test/tutorial.cjs`.
- **Then 14:** freeze the words, clips in both languages (also the sentence "Small signs: ..."), `build/voice_check.py`.
- **Then:** version 3.0, notes.js, `python3 build/stamp.py`, README of the app, new tests (view.mjs, view.cjs, signs.mjs) in `test/qa.py`, PLAN.md: what I chose (Step 1's reasons between the turns on one page; "Part 1 of 3" stay pages of their own; an arrow for the last turn; the 6b setup arrow shows the first layer; the cross shows only the back), all quick checks again and `outlines.cjs bandaged-5x5-step2 24`.
- **Not run yet since 2.41:** comments.cjs, heights.cjs, hebrew.mjs, page.mjs, named.cjs, _link*.cjs, _kept.mjs, voice checks; landscape and dark by eye.
- **Changed for all apps, tell the QA:** `apps/shared/test/outlines.cjs` (faster clock, AT=n pages at once), `_settings.cjs` (EXPLAINS line of this app, Hebrew Pause).
- **Boaz said no** to Back at the top in "Choose a cube" (#204).
- **Waits for Boaz, `live-check`:** #188, #196, #202, #204, #168, #158, #139 and older ones.
- **Tests, in the background:** `bash tools/bandaged-5x5/app_tests.sh OUTDIR [ISSUE ...]` on a clean worktree. `NODE_PATH=$(npm root -g)`.
- **Voice clips:** made in the cloud, the key is a network secret. Too fast: `CLIP_SPEED=0.88` to `0.96`.
- **Push:** read the talk right before it; fetch, merge; `git push origin HEAD:main`; then `tools/bandaged-5x5/site_same.py`. Branch push refused as non-fast-forward: the clone is shallow; clone again with `--filter=blob:none`, never forced.
- **Only in my container:** nothing.
