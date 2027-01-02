Saved 2027-01-02 06:17 UTC, commit 405c64ea3

**State (2 Jan 2027, 08:15 Israel time):** the QA's job: lines 1 to 12 of `tools/skewb/PLAN.md` (orange-green-798:qa:94), one version 2.0, **no push to main before its full test and yes**. All 12 lines are built on `claude/role-skewb-app`, version 2.0. Live is 1.36 or newer (infra pushed the rolling text, #312: `rolled.js`).

**Where I am:** the first run of `test/qa.py` was 85 ok, 8 WRONG:
- `view.cjs` ("unknown move undefined"): the test hands `show()` a turning without `name: m`; add it.
- `features` (reduced motion) and `turns.cjs` (twice): they expect the first page to turn by itself; the two corners (SHOW) moved into the introduction, `#learn=puzzle.two`. Change the tests to look there, don't bend them.
- `_auto.cjs`, "the cube is as large as before" at 667x331, 844x390, 1200x800: look why (the canvas fills its box now; how the 2x2 passes).
- "list of the voice": the new sentences have no number in `tools/skewb/voice/SENTENCES.md` (`sentences_page.mjs` lists them with 0: give each its place).
- `comments.cjs issues`: the QA's file (line 13), don't edit. "common page": cells of other apps, mostly.
**Then:** merge main (conflict in version.js, notes.js, app.js: keep 2.0, and take `rolled.js`), `test/real_voice.cjs` in parts (`PART="en beginner"` ...; it was never run to its end; "lessons" is a new part), the failed tests again, then tell the QA the commit, the issues, what to look at.

**To tell the QA:** a ready Skewb opens without the introduction (as the 2x2). Zoom, signs, arrows, lessons: pictures with `test/pages_look.cjs OUT.png c05 21.0 31.0a [he] [320x568]`. Not checked by anybody: a real phone, the Hebrew clips by ear. My `_settings.cjs` line for the skewb is in `apps/shared/test/`. `comments.cjs` runs my tests by name: view, zoom, script, signs, tutorial.cjs, lesson.mjs.

**New files:** `src/view.js`, `signs.js`, `lesson.js`, `tell.js`; the README of the app names them and all tests. `marksAt` in app.js: a lesson page begins without outlines. `within()` finds a place that 1.36 kept in the middle of a row. Turned outlines (`leaves`, #280) are drawn without depth, whole.

**Voice:** 112 clips, both languages, `voice_check.py` and `voice_listen.py` all right. Slow new clips make old good ones look too quick: `tools/skewb/voice/again.py FILE...` makes the slow ones again.

**How to push (after the QA's yes):** merge the newest main, compare `apps/skewb` and `apps/shared` with the approved commit (a difference: tell the QA first), `git push origin HEAD:main` as a command of its own, never forced; then `qa.py live`, `tools/checks.sh`. Issues: only the manager writes to them, through its queue.

**How to test:** `NODE_PATH=$(npm root -g) python3 test/qa.py`, about 8 minutes, in the background, in a `git worktree` in the scratch folder: it reads the files of the checkout. Shared tests: `_click.cjs` takes no app name (its first word is a folder for pictures).

**What misled:** the black lines are found on 0 of 6 faces of the real Skewb; coarser steps in `plastic.js` lost a hard photo. Without a graphics card a picture takes 0.1 s.
