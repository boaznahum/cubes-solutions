Saved 2026-12-31 02:28 UTC, commit faa7a7a36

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

**SIDE VERSION 2 (30 December, 20:30 Israel time):** he said of the first one "Still not intuitive, even less. In step 3 I want F the working area and R the store". Built: one shape L (twist) L', see FOR-THE-GUIDE.md. Same side artifact, new content. Waits for his look. If he doesn't like the number of moves: L f' L' takes the store's front gap and saves an r.
**QA message qa:215:** #225 is on main; Polaris is 1.17 on main (infra's number): merge main, take 1.18. src/pace.js spoken: { slow: .75, normal: 1, quick: 1.12, fast: 1.25 }; app.js new Speed({ box: $('pace'), PACE, turned: ... }); #224: leaves: true in Polaris's line of APPS in apps/shared/test/_auto.cjs. 1.3, 1.12, "Quick", "זריז" are my proposal: show them to Boaz as that. TO DO.

**SIDE VERSION 3 (30 December, late):** he wanted F target, T source, the turn round the TOP back left corner, both as visible as possible. Built, in the side artifact (list_artifacts), all in FOR-THE-GUIDE.md. Waits for his look. Alternative ready to offer: target bottom front left, source top front right, `D' f D` (best seen, picture C, tools/polaris-cube/step3_ways.cjs).
**1.18 on the role branch: main merged, the fourth speed built (#225), leaves: true in _auto.cjs.** The Auto tests ran after it, see the next line. Not in the normal test copy yet: renew it, and show Boaz 1.3 / 1.12 / "Quick" / "זריז" as my proposal.

**The normal test copy has 1.18 with the fourth speed now** (30 December, about 21:20). All Auto tests green (174). The QA knows (#225). Boaz has not said yes to the numbers and the word yet.

**Corner numbers for the talk with Boaz (tools/polaris-cube/corner_names.cjs):** 1 ULF, 2 URF, 3 DLF, 4 DRF, 5 ULB, 6 URB, 7 DLB, 8 DRB. Side version 3 = target 1, source 6, turn round 5. Front pair = target 3, source 2, turn round 4. He is asked for his three numbers.

**SIDE VERSION 4 (30 December, 21:40): Boaz chose "3 target 2 source"** (he first said source 6: impossible). I turn round 4 (`D' f D`). Built, 120 cubes solved, in the side artifact, side branch pushed, FOR-THE-GUIDE.md has it. He said "later we improve the view": the higher view (VIEW3 in draw.js) is off, a line in app.js turns it on. Waits for his look.

**guide.js renewed from the guide (sentence downUp).** It has no English clip: one clip to record, needs his yes. Answered qa:217.

**Boaz, 30 December late: "now check if can rotate only 5": YES.** T' r T (T = the half round 5, ULB) does exactly what D' f D did; own three leaves T f T' f T f T'; a leaf at 5 or 8: turn the whole puzzle round 3. 120 cubes solved, 37 turns 42 twists (version 4: 49 / 50; today 29 / 37). Side version 5 is written and pushed on the side branch (script, lesson, side tests green; guide.cjs, link, preview_open not run), NOT in his copy: he said "Leave it now". His copy still shows version 4. In the final: corner NAMES, not numbers ("Of course in the final we go back to corner names").

**SIDE VERSION 5 is in his copy now** (30 December, about 23:00): only 5 turns; the wrong-order case at the very end, two links to compare (7 moves with f only, the default; 15 moves with 2 and 3, `&last=23`). He said "it's okay, I will get used to it", "the move is the same move always". All tests there green. Waits for his look.
**His rule: commit after every small step, even every minute** (his tokens may end). Push too when a piece is done.

**Saving, his last word:** commit AND push often, to the role branch and the side branch, never to main.

**SIDE VERSION 6 in his copy** (30 December, about 23:20): he said "Beautiful, now try to do it on the upper corner when it is more visible": the last corner (wrong order) is at Left (1), `B l B' l B l B'`, all three leaves seen, the same as today's guide; to compare `&last=2`, at Right, `T' r T r T' r T`. 440 cubes solved. Waits for his choice. Then: the view of Step 3, names in place of numbers, guide.

**He said "you misunderstood me, show me the corner numbers again":** picture sent; he is asked which corner, and for every leaf or only the last corner. Possible pairs: tools/polaris-cube/pairs.mjs (4 -> 1 NOT round 5: round 2, 3, 6 or 7; I corrected it).

**SIDE VERSION 7 in his copy** (30 December, about 23:50): "The unordered corner is 2 you rotate into 3 using 5": the last corner at Right (2), `T' r T r T' r T`; only R L T f r in the whole app. Version 6 (at Left, B l) is dropped. 140 cubes solved, all side tests green. Waits for his look.

**His bug "Pressing moves no way back": fixed in both** (role branch 1.18 and side branch), both copies updated: the button says Close and stays in sight, the button back closes the list too; test/moves_close.cjs, in qa.py. The site has no such button yet. The normal copy has the OLD guide.js (one sentence, downUp, whose new form has no clip yet).

**Boaz said YES to the last corner** (at 2, through 3, only 5 turns), 31 December about 00:05. Next: improve the view of Step 3, corner names in place of numbers; then the real guide and app when he says so.

**31 December, about 00:40. Side version 8** (artifact version 1798669728-aae5): new view of Step 3 (VIEW3 yaw -10; Boaz agrees, "but remember also the previous view" = yaw -25, noted in draw.js), names Left Right Front Top in place of numbers. Issue #227 has the to-do list (Boaz asked for it); its text: gh api issues/227.
**Now: he wants to talk about Step 1.** My suggestion, not built, he has not answered: working place Front (3) in place of Down (4), with L / L' in place of R' / R, the whole puzzle goes the other way (y'), next corner = white, clockwise. Proven equal to today (tools/polaris-cube/step1_place.mjs: 1.5 turns, 12 of 12 orders have a good first corner). Why: one target in Steps 1 and 3, only the four named corners, and Top is seen three times better than Back (4176 against 1329 pixels). In the side version Step 1 still says "the place Down", which its lesson no longer names. reload.cjs on the side branch: runs over a minute, look at the result.

Boaz on Step 1: "Step 1 is ok" (31 December): I took it as: it stays as it is (R, R', target Down); told him so. Picture of all letters: corner_names.cjs OUT.png letters (sent).

**31 December, 01:15: "Give me final app". Version 1.19 on claude/role-polaris-app, committed.** Boaz's words: "Because we use f let's maintain also F, and replace T with B", first screen lighter ("the list of the steps too heavy, add link that opens the page, way to go back", "called something like introduction and tutorial"), "New cube is not a good name, Home is better, all cubes", list all issues of the last hours for the QA (guide, video), common and Polaris-only.
- Done: side version merged into the real app; letters R L B F r f (B = ULB top back left, F = DLF, F never needed); say.js/he.js without the old elevator; page Tutorial (section #tutorial, link #tutorialLink); Home; way.py, bank.mjs, guide.cjs changed; test/leaves.mjs (was side.mjs).
- To do: preview_open + browser tests, update his normal copy (slug 973f705a, base 1798667644-9f2f), list to the QA (its message qa:222: words, app now, guide/clips now, settled or tried; the QA opens the issues, I open none), FOR-THE-GUIDE.md with the final letters, voice for the new sentences (ASK him, price from tools/polaris-cube/voice_missing.mjs), full qa.py.
- He asked "Do we need a general back button near Home?" I answered no: make the phone's own Back go one screen back (today it leaves the app); waiting for his word.
- "Before any task commit and push, session is going to end."

**01:55: 1.19 is in his normal copy; the list for guide, video and all apps is with the QA (commit d9955551c).** To do: voice (ask), browser tests, full qa.py.

**31 December, 01:20: his copy is 1798672503-4997 = commit bce8d7245.** Voice recorded (his "Sure"), all 356 in both languages, checked; about 0.31 + 0.08 dollars with the takes made again. New: Back at the top beside Home (#231, for all apps, he asked for the issue; suggested to infra), stays on Pause after another app (#224). Running: guide.cjs parts, page, title_fit, real_voice, way.py broken (r-*.txt in the scratch folder). Open: #218 arrows, #226 help (menu or "?"), full qa.py by the QA after he has tried it.

**31 December, 01:50: his copy 1798674155-2f5a.** One introduction (16 pages, moves played, "Skip intro"), Tutorial page with all examples, Moves closes with every Back, shared Pause from main. The QA has 4 points without an issue (app message after 99). Tests running: r-*.txt. Waits for him: help in the menu or "?".

**31 December, 04:15 Israel time.** Full qa.py runs on 30d907d35 in the worktree /tmp/claude-0/s/207635712981/scratchpad/full (remove it at the end: git worktree remove). Its failed parts are corrected on the branch: flash, title_fit, script, keys, hand turned pass again. comments.cjs has a check for every issue to #234. Next: rest of qa.py, then the parts that the corrections touch, his copy (base 1798674155-2f5a) with the clips that are gone removed, then ask the QA. Help #226 waits for his choice.
**04:30: his copy is 1798684127-6d52 (= faa7a7a36). comments.cjs issues: green.**
