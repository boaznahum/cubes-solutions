Saved 2027-01-02 09:53 UTC, commit e190242a6

**State (2 Jan 2027, shut down on Boaz's order):** app 2.0 is LIVE (e26c4ce0d; tests and capability list a2edae265), all 12 lines of `tools/skewb/PLAN.md`. `qa.py live` passed (QA); red only #279, left out by the plan. **In work: nothing. Waits for others:** the manager has 13 issues for `skewb-live` in its queue. After a push: `tools/skewb/app/live_look.cjs OUTDIR`.

**Good to know:** a ready Skewb opens without the introduction (as the 2x2). Zoom, signs, arrows, lessons: pictures with `test/pages_look.cjs OUT.png c05 21.0 31.0a [he] [320x568]`. Not checked by anybody: a real phone, the Hebrew clips by ear. My lines for the skewb in `apps/shared/test/`: `_settings.cjs`, and its sizes in `_auto.cjs` (288, 328, 358, 281, 362, 608). `comments.cjs` runs my tests by name: view, zoom, script, signs, tutorial.cjs, lesson.mjs.

**New files:** `src/view.js`, `signs.js`, `lesson.js`, `tell.js`; the README of the app names them and all tests. `marksAt` in app.js: a lesson page begins without outlines. `within()` finds a place that 1.36 kept in the middle of a row. Turned outlines (`leaves`, #280) are drawn without depth, whole.

**Voice:** 112 clips, both languages, `voice_check.py` all right, `voice_listen.py` all right (English only). Slow new clips make old good ones look too quick: `tools/skewb/voice/again.py FILE...` makes the slow ones again.

**How to push (after the QA's yes):** merge the newest main, compare `apps/skewb` and `apps/shared` with the approved commit (a difference: tell the QA first), `git push origin HEAD:main` as a command of its own, never forced; then `qa.py live`, `tools/checks.sh`. Issues: only the manager writes to them, through its queue.

**How to test:** `real_voice.cjs` in parts: `PART="en lessons"` and so on.  `NODE_PATH=$(npm root -g) python3 test/qa.py`, about 8 minutes, in the background, in a `git worktree` in the scratch folder: it reads the files of the checkout. Shared tests: `_click.cjs` takes no app name (its first word is a folder for pictures).

**What misled:** the black lines are found on 0 of 6 faces of the real Skewb; coarser steps in `plastic.js` lost a hard photo. Without a graphics card a picture takes 0.1 s.
