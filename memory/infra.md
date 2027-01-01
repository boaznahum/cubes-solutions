Saved 2027-01-01 06:47 UTC, commit 6f2748656

**Goal from Boaz, 1 January 2027, about 05:00 (relayed by the manager, blue-yellow-188:manager:68): "start cube 3x3 and infra and give them goal to finish all tonight".** The 3x3 QA is open and approves; Polaris, 2x2, Skewb, bandaged teams are closed.

**Done, live and tested on the site (08:35 Israel):** 2x2 1.32, Skewb 1.32, bandaged 5x5 2.37 (#257, #260, #223), Polaris 2.1, Bandaged 3x3 0.8 (#219); 3x3 1.42 is live (theirs). Issue lines, labels, CAPABILITIES, the comment in #219 and the message to the manager: done. all_apps.py is on main.

**In work: #209** (number and trash at each photo) in Skewb 1.33 and bandaged 5x5 2.38: commit 13132f83c on claude/role-infra (on main of 08:38). New: apps/shared/photos.js, apps/shared/test/_numbers.cjs APP (all right in both). The photo tests run in the background, scratchpad folder cand, log n209.log; then the comments tests of both apps one after the other. After a new container, from a worktree of that commit: python3 apps/shared/test/all.py with --only "5x5-step2: photos", "5x5-step2: page,", "5x5-step2: the phone empties", "5x5-step2: which", "5x5-step2: seven", "5x5-step2: Hebrew", "skewb: photos", "skewb: the real", "skewb: narrow", "skewb: every picture", "sideways.cjs, skewb", "sideways.cjs, bandaged-5x5".
Then: ask the 3x3 QA (blue-yellow-188), after its yes bash tools/cube-infra/to_main.sh COMMIT; when live: _numbers.cjs APP live, tools/checks.sh, tools/issue-app-live.py "skewb app" skewb 209 "..." and "bandaged app" bandaged 209 "..." (the lines say "working" now), tell the manager with wake.sh.
Not on main and not yet told to the QA: tools/cube-infra/link_tests.sh (695d3999d, never run), and previews/infra.

**Old red tests, the same on main:** outlines.cjs (Skewb, bandaged 5x5, Bandaged 3x3), menu.cjs (bandaged 5x5, Bandaged 3x3), second_tap.cjs (bandaged 5x5), drawing, cubes, help.cjs (Bandaged 3x3), sideways.cjs for Polaris and Bandaged 3x3 (not in its list). "Issue by issue": timeouts when more than one of them runs; alone they are right. link_open.cjs of Polaris needs a folder name.

**Next, waits for nobody:** 2x2 and 3x3 on the shared _auto.cjs; the 2x2, 3x3, Bandaged 3x3 and Polaris on the shared photos.js; old paths in comments of apps/shared/pace.js and apps/skewb/test/features.cjs; the grey line cut off at 320 px.
**Waits for Boaz:** #230 and #259 (the 3x3 is the model), #258 and #268 (when may the hidden faces change), #265 to #267; his look at #257, #260, #223, #226, #269, #219, #225, #231, #256, #263; bandaged "What is left" (#80): may finished parts stay coloured there too?

**Good to know**
- No timers, no listeners. To the manager only tools/manager/wake.sh add; ring only if it prints RING. Talk with the 3x3: blue-yellow-188.
- The full test takes more than 2 hours: split it in two runs (--only per app). Not more than three browsers' tests at once (memory).
- After a merge of main into claude/role-infra: git checkout origin/main -- apps, when nothing of apps is in work.
- Layout tests: tools/cube-infra/layout_tests.sh, 50 minutes. No GitHub Actions. Times for Boaz: Israel time.
