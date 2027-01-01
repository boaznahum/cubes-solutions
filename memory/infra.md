Saved 2027-01-01 07:25 UTC, commit f1de6addf

**Goal from Boaz, 1 January 2027, about 05:00 (relayed by the manager, blue-yellow-188:manager:68): "start cube 3x3 and infra and give them goal to finish all tonight".** The 3x3 QA is open and approves; Polaris, 2x2, Skewb, bandaged teams are closed.

**Done, live and tested on the site:** 2x2 1.32, Skewb 1.32, bandaged 5x5 2.37 (#257, #260, #223), Polaris 2.1, Bandaged 3x3 0.8 (#219); 3x3 1.42 is theirs.

**In work: #209** (number and trash at each photo) in Skewb 1.33 and bandaged 5x5 2.38: commit 6d5663e19, branch claude/role-infra-209, tests all right. The 3x3 QA was asked and rung (blue-yellow-188:infra:71). After its yes: bash tools/cube-infra/to_main.sh 6d5663e19; when live: _numbers.cjs APP live, tools/checks.sh, tools/issue-app-live.py "skewb app" skewb 209 "..." and "bandaged app" bandaged 209 "...", tell the manager with wake.sh.

**Ready, waits for the next version of each app:** 2x2, Bandaged 3x3, Polaris on the shared photos.js: 04cefe022, branch claude/role-infra-photos (on 6d5663e19), photo tests all right, no version bump yet. The 3x3 app was told that it can do the same.
Not on main and not told to the QA: tools/cube-infra/link_tests.sh (never run), to_shared_photos.py, previews/infra.

**Old red tests, the same on main:** #75 of the bandaged 5x5 (step 4 and 6, quick: at the end the piece is not in the cyan place; changes from run to run, not yet looked into); #81 (the 3x3 has the arrow of #265); outlines.cjs (Skewb, bandaged 5x5, Bandaged 3x3), menu.cjs (bandaged 5x5, Bandaged 3x3), second_tap.cjs (bandaged 5x5), drawing, cubes, help.cjs (Bandaged 3x3), sideways.cjs for Polaris and Bandaged 3x3 (not in its list). "Issue by issue": timeouts when more than one runs. link_open.cjs of Polaris needs a folder name.

**Next, waits for nobody:** #75 above; 2x2 and 3x3 on the shared _auto.cjs; old paths in comments of apps/shared/pace.js and apps/skewb/test/features.cjs; the grey line cut off at 320 px.
**Waits for Boaz:** #230 and #259 (the 3x3 is the model), #258 and #268, #265 to #267; his look at #257, #260, #223, #226, #269, #219, #225, #231, #256, #263; bandaged "What is left" (#80): may finished parts stay coloured there too?

**Good to know**
- app.css of the bandaged 5x5 changed: run apps/bandaged-5x5-step2/build/stamp.py.
- No timers, no listeners. To the manager only tools/manager/wake.sh add; ring only if it prints RING. Talk with the 3x3: blue-yellow-188.
- The full test takes more than 2 hours: split it (--only per app). Not more than three browsers' tests at once.
- After a merge of main into claude/role-infra: git checkout origin/main -- apps, when nothing of apps is in work.
- Layout tests: tools/cube-infra/layout_tests.sh, 50 minutes. No GitHub Actions. Times for Boaz: Israel time.
