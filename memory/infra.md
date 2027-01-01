Saved 2027-01-01 07:32 UTC, commit 7c569fd92

**Goal from Boaz, 1 January 2027, about 05:00 (relayed by the manager, blue-yellow-188:manager:68): "start cube 3x3 and infra and give them goal to finish all tonight".** The 3x3 QA is open and approves; Polaris, 2x2, Skewb, bandaged teams are closed.

**Done, live and tested on the site:** 2x2 1.32, Skewb 1.32, bandaged 5x5 2.37 (#257, #260, #223), Polaris 2.1, Bandaged 3x3 0.8 (#219); 3x3 1.42 is theirs.

**#209 is live** in Skewb 1.33 and bandaged 5x5 2.38 (c7417ad9a), tested live, all told. Nothing in work.

**Ready, waits for the next version of each app:** 2x2, Bandaged 3x3, Polaris on the shared photos.js: bcfae0009 (with the repaired test of #75), branch claude/role-infra-photos (on 6d5663e19), photo tests all right, no version bump yet. The 3x3 app was told that it can do the same.
Not on main and not told to the QA: tools/cube-infra/link_tests.sh (never run), to_shared_photos.py, previews/infra.

**Old red tests, the same on main:** #81 of the bandaged 5x5 (the 3x3 has the arrow of #265); outlines.cjs (Skewb, bandaged 5x5, Bandaged 3x3), menu.cjs (bandaged 5x5, Bandaged 3x3), second_tap.cjs (bandaged 5x5), drawing, cubes, help.cjs (Bandaged 3x3), sideways.cjs for Polaris and Bandaged 3x3 (not in its list). "Issue by issue": timeouts when more than one runs. link_open.cjs of Polaris needs a folder name.

**Next, waits for nobody:** 2x2 and 3x3 on the shared _auto.cjs; old paths in comments of apps/shared/pace.js and apps/skewb/test/features.cjs; the grey line cut off at 320 px.
**Waits for Boaz:** Q-5936, #268: build the 3x3's soft zoom (1.43) as shared code, the 2x2 first? (plan in my comment in #268); #230 and #259 (the 3x3 is the model), #265, #266 and #267 (Q-e0dc); (#258, #268, hidden faces: he answered, look at the issues) his look at #257, #260, #223, #226, #269, #219, #225, #231, #256, #263; Q-9e3d: bandaged "What is left" (#80): may finished parts stay coloured there too?

**Good to know**
- app.css of the bandaged 5x5 changed: run apps/bandaged-5x5-step2/build/stamp.py.
- No timers, no listeners. To the manager only tools/manager/wake.sh add; ring only if it prints RING. Talk with the 3x3: blue-yellow-188.
- The full test takes more than 2 hours: split it (--only per app). Not more than three browsers' tests at once.
- After a merge of main into claude/role-infra: git checkout origin/main -- apps, when nothing of apps is in work.
- Layout tests: tools/cube-infra/layout_tests.sh, 50 minutes. No GitHub Actions. Times for Boaz: Israel time.
