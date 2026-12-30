Saved 2026-12-30 15:49 UTC, commit 1e617c29c

Saved 30 December 2026, 17:40 Israel time, commit 8969e18d5.

**State.** On the site: 1.16. On `claude/role-polaris-app`: 1.17, all committed and pushed. NOT approved by the QA, not on main. Nothing runs, nothing half done. Effort here is high, not medium: Boaz said "Continue with High".

**DONE today: the hidden faces, Boaz's choice C** (#217), built, tested, in the private copy (version 1798642254-8b27). The QA has the numbers (message orange-green-242:app:88).
- `src/flat.js`: WHERE (R 12 degrees 1.9; B 126, 2.42, 0.8; D -90, 1.88), OUT (R 2.65, B 2.7, D 2.4), `places(out)`, `room()` (the largest cube clear of buttons and words), NAME, FRONT, FRONT_D. `src/draw.js` size(): `only` (the faces that a page shows), `out`, `page`, `boxes` (app.js gives the buttons; also "Moves" where it is hidden). The faces are drawn behind the puzzle and its solid arrow.
- Further out only on the lesson's pages R, d, "Read a sequence" (`out` in lesson.js). While solving they don't move: the arrow of R covers part of the right face until the turn begins. I told Boaz; no answer yet.
- Half an edge in px, 1.16 -> now: 390 50.9 -> 59.8, 320 37.3 -> 42.7 (Step 2 38.6, Step 1 with the small map 34.9), on its side 53.3 -> 62.4.
- Green on 1.17 with C: script 10 cubes, lesson, link, flash (its test has its own size of the cube now), guide.cjs steps, intro, lessons on three screens, buttons on 390 and 320, lost on 390, page, comments, corner_look. Not run since C: Auto, walk, mixed, buttons on its side.
- New tools: `test/place_look.cjs` (pictures of pages that links open, with `arrow`, `he`, sizes, "ready=p01&step=3 d'"), `test/titles.mjs`, `test/room.mjs`. shadow_try.cjs is gone.

**FIRST THING TO DO: #223** (message orange-green-242:qa:209, from Boaz; not begun). The phone drops the page in the background; after the reload the step begins again. keep() in src/app.js saves the page (`at`), not how many of its movements are done (`turned`); begin() then goes to the page's start. Fix: keep the count with the saved cube and in the address, go on with go(at, done); "Press Next to go on." stays; old kept cubes without the count must still open. Test: a few moves into a step, reload, the same move; also the introduction, the lessons and free play after a reload. Part of 1.17. Only the Polaris line in #223 is mine. Then a new private copy, and tell the QA.

**Waiting for Boaz, one question at a time ("Let's go by one"):** his fixes to 1.17; he said many will come. After each round a new private copy. He asked on 30 December what is published and what he can check: answered (5 apps, versions, the private copy, the issues with polaris-live).

**The private copy, how:** artifact "Polaris app, test copy" (list_artifacts; its link never goes to git or GitHub). `python3 build/preview.py OUT`, look with `test/link_open.cjs OUT` and `test/preview_open.cjs OUT`, compare sha256 with list_files, publish_files with only the changed files and base_version = live version, delete OUT.

**What 1.17 has besides:** view D, the realistic drawing, moves with letters (R L B l d y y2), the introduction in two steps (pieces, moves), links `#ready=p01&step=2.1` (ids in cubes.json never change), Step 2 by Boaz's new plan (first star, opposite star, last four; `starsStep()` in engine.js, `stars()` in script.js), tested on all 360 arrangements (`test/stars.mjs`, `test/way.py`).

**Next, after his fixes:** the full test, then the QA's yes on the exact commit, then main.
**Full test** (`python3 test/qa.py`, 1.5 hours, in a worktree; the old worktree `/tmp/claude-0/s/265002702096/scratchpad/full` is mine, `git worktree remove` it at the end): no complete run of 1.17 yet. "issue by issue" also asks GitHub's labels (`comments.cjs issues`, read the end). `guide.cjs intro buttons` in ONE run says "My cubes: one" WRONG: only because both parts open a cube; alone right. script.mjs with 300 cubes takes 4.6 minutes. "every clip" and the Hebrew voice parts say WRONG until the Hebrew is recorded.

**Clips:** all 348 English sentences have one. `voice_check.py` still calls four older clips wrong: 36e843ea1c, 1e2639a229 (a little fast), d1021efbc8 (low voice), he 8ff6cba807 (fast): take them again when Boaz lets me record next. 132 Hebrew ones wait: only when the fixes are over (Boaz: "Can postpone the Hebrew"). English is spoken with `aloud()`. Old clips without a sentence are still in `voice/`: take them away before main.

**Rules that are easy to forget:** the listener with `timeout: 3900000`; no force push to main; new clips cost money: ask Boaz; commits say #221 or #217, never "Fixes"; times for Boaz are Israel time; pictures for Boaz one by one, not a collage; at most 2 or 3 browser tests at once; the guide is the Guide's. Links #219/#220: when the app is live, every example and special case of the guide gets a link to a ready cube.
**Look, still to improve:** grooves a little dark, some dotted lines, tiny dark dots, yellow a little dull. #218 (arrows) is `todo`.
**The Stop hook names count.mjs and d.mjs** in an old scratch folder: I can't delete them (blocked), nothing in them is missing here.
