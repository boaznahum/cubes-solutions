Saved 2026-12-30 17:17 UTC, commit 89e4d65cd

Saved 30 December 2026, 18:25 Israel time, commit after 85f25e932 (the question script).

**State.** On the site: 1.16. On `claude/role-polaris-app`: 1.17, all committed and pushed. NOT approved by the QA, not on main. Effort here is high, not medium: Boaz said "Continue with High".

**DONE today: the hidden faces, Boaz's choice C** (#217), built, tested, in the private copy (version 1798642254-8b27). The QA has the numbers (message orange-green-242:app:88).
- `src/flat.js`: WHERE (R 12 degrees 1.9; B 126, 2.42, 0.8; D -90, 1.88), OUT (R 2.65, B 2.7, D 2.4), `places(out)`, `room()` (the largest cube clear of buttons and words), NAME, FRONT, FRONT_D. `src/draw.js` size(): `only` (the faces that a page shows), `out`, `page`, `boxes` (app.js gives the buttons; also "Moves" where it is hidden). The faces are drawn behind the puzzle and its solid arrow.
- Further out only on the lesson's pages R, d, "Read a sequence" (`out` in lesson.js). While solving they don't move: the arrow of R covers part of the right face until the turn begins. I told Boaz; no answer yet.
- Half an edge in px, 1.16 -> now: 390 50.9 -> 59.8, 320 37.3 -> 42.7 (Step 2 38.6, Step 1 with the small map 34.9), on its side 53.3 -> 62.4.
- Green on 1.17 with C: script 10 cubes, lesson, link, flash (its test has its own size of the cube now), guide.cjs steps, intro, lessons on three screens, buttons on 390 and 320, lost on 390, page, comments, corner_look. Not run since C: Auto, walk, mixed, buttons on its side.
- New tools: `test/place_look.cjs` (pictures of pages that links open, with `arrow`, `he`, sizes, "ready=p01&step=3 d'"), `test/titles.mjs`, `test/room.mjs`. shadow_try.cjs is gone.

**DONE today, his new words, all in the private copy (version 1798647544-488e), he tests it now:**
- Step 3: what is finished keeps its colours (all corners, stars, the leaves of finished corners); script.js leaves(), `near`. Tests: `test/leaves_kept.mjs`, `test/steps_kept.mjs` (each step keeps the work before it; 313 cubes right), `test/faces_true.cjs`, `test/walk_look.cjs`. He wants Step 3 only; Steps 1 and 2 untouched. Told him: on 19 of 313 cubes "Is a star in place?" ticks a star that is right by chance and moves on later; no answer.
- #223 (reload): `turned` in the kept cube and the address (`page.done`), `waits`, `halt(done)`, `again(done)`, `doneOf`. Test: `test/reload.cjs`.
- #224 (he leaves Chrome: Pause; back: goes on by itself): app.js, visibilitychange before Speed. Test: `test/away.cjs`. For all apps its place is shared/bar.js: infra's; then take mine out. The line "nothing changes, as before" (without Auto) in shared/test/_auto.cjs is now wrong for Polaris: infra's file, the QA knows (app:91).
- Green after all of it: steps, intro, lessons, lost, buttons 390, reload, keep, hand, link.mjs.

**Boaz's idea for Step 3, ONLY a question so far ("don't do anything yet", "let's discuss"):** no B move; the working corner at the bottom front left, the top as the store, R and L, all in front, the bottom shadow shows it filling up. Checked, `tools/polaris-cube/leaves_rl_try.mjs` (row, search, solve): YES. Names only in that script: f = twist of the bottom front left corner (it has no letter yet). Each fills the BOTTOM place of that corner: `L f L'` from top front right, its top gap; `L f' L'` from the same, its front gap; `L' f L` from top back left, its left gap; `L' f' L` from the same, its top gap. All four sources are in sight. As in a mirror R' d R, R' d' R, R d R', R d' R' with letters that exist. 210 mixed cubes with the bottom left corner and 70 with the bottom right one, all solved, replayed on the app's cube (a first run left 5 of 201 unsolved: a hold was missing in the script). Turns more than now (34 for 29), twists the same, whole-puzzle turns fewer (8 for 9). If he says yes: the guide first (its steps are the Guide's), then app, sheet, videos; the QA decides the order.
**#226:** the help for all apps (menu or "?"). In Auto, back in Chrome: the reader taps ▶ ("No, user need to continue"). Open: the same without Auto?

**WAITS FOR INFRA: #225,** a fourth speed between Normal and Fast, Polaris first; the QA tells me when it is on main. Then: `spoken` (and what infra asks) in src/pace.js. My proposal: turns 1.3, voice 1.12, "Quick", Hebrew "זריז".

**Waiting for Boaz, one question at a time ("Let's go by one"):** his fixes to 1.17; he said many will come. After each round a new private copy. He asked on 30 December what is published and what he can check: answered (5 apps, versions, the private copy, the issues with polaris-live).

**The private copy, how:** artifact "Polaris app, test copy" (list_artifacts; its link never goes to git or GitHub). `python3 build/preview.py OUT`, look with `test/link_open.cjs OUT` and `test/preview_open.cjs OUT`, compare sha256 with list_files, publish_files with only the changed files and base_version = live version, delete OUT.

**What 1.17 has besides:** view D, the realistic drawing, moves with letters (R L B l d y y2), the introduction in two steps (pieces, moves), links `#ready=p01&step=2.1` (ids in cubes.json never change), Step 2 by Boaz's new plan (first star, opposite star, last four; `starsStep()` in engine.js, `stars()` in script.js), tested on all 360 arrangements (`test/stars.mjs`, `test/way.py`).

**Next, after his fixes:** the full test, then the QA's yes on the exact commit, then main.
**Full test** (`python3 test/qa.py`, 1.5 hours, in a worktree; the old worktree `/tmp/claude-0/s/265002702096/scratchpad/full` is mine, `git worktree remove` it at the end): no complete run of 1.17 yet. "issue by issue" also asks GitHub's labels (`comments.cjs issues`, read the end). `guide.cjs intro buttons` in ONE run says "My cubes: one" WRONG: only because both parts open a cube; alone right. script.mjs with 300 cubes takes 4.6 minutes. "every clip" and the Hebrew voice parts say WRONG until the Hebrew is recorded.

**Clips:** all 348 English sentences have one. `voice_check.py` still calls four older clips wrong: 36e843ea1c, 1e2639a229 (a little fast), d1021efbc8 (low voice), he 8ff6cba807 (fast): take them again when Boaz lets me record next. 132 Hebrew ones wait: only when the fixes are over (Boaz: "Can postpone the Hebrew"). English is spoken with `aloud()`. Old clips without a sentence are still in `voice/`: take them away before main.

**Rules that are easy to forget:** the listener with `timeout: 3900000`; no force push to main; new clips cost money: ask Boaz; commits say #221 or #217, never "Fixes"; times for Boaz are Israel time; pictures for Boaz one by one, not a collage; at most 2 or 3 browser tests at once; the guide is the Guide's. Links #219/#220: when the app is live, every example and special case of the guide gets a link to a ready cube.
**Look, still to improve:** grooves a little dark, some dotted lines, tiny dark dots, yellow a little dull. #218 (arrows) is `todo`.
**The Stop hook names count.mjs and d.mjs** in an old scratch folder: I can't delete them (blocked), nothing in them is missing here.

**SIDE VERSION of Step 3 (30 December, evening), Boaz looks at it now.** He said "f is good so can't we use also F, F R L and maybe D too?" and "create a side version". Branch claude/polaris-step3-side (pushed, never for main), private copy: artifact "Polaris app, side version: Step 3 without B", version 1798651014-755b (list_artifacts; the link never goes to git). The normal test copy is unchanged. Only R L D F and l d f; engine.js ROWS, script.js leaves(), cases across, away, round; test/side.mjs (120 cubes solved). English only for the new sentences, no voice. Clip and 7 pictures sent. He asked about the case "last corner has its own leaves in the wrong order": it is in the guide ("The last corners"), in the app and in the side version (link "the last three leaves", p09).
**For the Guide:** apps/polaris-cube/FOR-THE-GUIDE.md; all else is in the guide already; the QA knows. Waits for Boaz's yes to the new Step 3. If yes: guide first, then merge the side branch into the app, Hebrew, voice (ask: costs money).
