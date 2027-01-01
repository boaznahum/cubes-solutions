Saved 2027-01-01 08:38 UTC, commit ba6716d52

**Goal from Boaz, 1 January 2027, about 05:00 (relayed by the manager, blue-yellow-188:manager:68): "start cube 3x3 and infra and give them goal to finish all tonight".** The 3x3 QA is open and approves; Polaris, 2x2, Skewb, bandaged teams are closed.

**Done, live and tested on the site:** 2x2 1.32, Skewb 1.32, bandaged 5x5 2.37 (#257, #260, #223), Polaris 2.1, Bandaged 3x3 0.8 (#219); 3x3 1.42 is theirs.

**#209 is live** in Skewb 1.33 and bandaged 5x5 2.38 (c7417ad9a), tested live, all told. Nothing in work.

**In work: #272 and #266** (Boaz in the 3x3 chat, blue-yellow-188:app:141: signs smaller, yes; infra adds a settings icon, a switch for the signs, on by default). Branch claude/role-infra-settings (on main of 09:50; worktree in the scratchpad, folder set): apps/shared/settings.js, signs.js, menu.js; Polaris 2.2 is the first; 2x2 1.33, Bandaged 3x3 0.9, bandaged 5x5 2.39, Skewb 1.34 only 'Small improvements inside', with the shared photos.js and the repaired test of #75. The 3x3's version number is NOT bumped: app-version-check names it; agree with the 3x3 QA (1.43 first, or with it). Test: apps/shared/test/_settings.cjs, all right but the 3x3 line (test only, repaired, run again).
The 3x3 app builds the Tutorial page and the way to a lesson and back first (#230, #267), I take it to apps/shared afterwards; it knows the names of #272 and #266 (infra talk, answers app:141, 143, 145). Tests running: t0, t1, t2.log in the scratchpad.
e28a4d468 has the QA's yes (qa:291) and goes up INSIDE the 3x3 app's push of 1.45 (2fa25be69): I don't push it. Still owed: one line "infra is green" to the 3x3 app when t1.log (Polaris tests) and the Polaris issue by issue are right. Test only: 069241ce0, branch claude/role-infra-settings-test, pushed after them if they don't take it. When live: _settings.cjs live, tools/issue-app-live.py "polaris app" polaris 272, tell the manager; then src/tutorial.js of the 3x3 into apps/shared (#230, #267), then #273.

Not on main and not told to the QA: tools/cube-infra/link_tests.sh (never run), to_shared_photos.py, previews/infra.

**Old red tests, the same on main:** #81 of the bandaged 5x5 (the 3x3 has the arrow of #265); outlines.cjs (Skewb, bandaged 5x5, Bandaged 3x3), menu.cjs (bandaged 5x5, Bandaged 3x3), second_tap.cjs (bandaged 5x5), drawing, cubes, help.cjs (Bandaged 3x3), sideways.cjs for Polaris and Bandaged 3x3 (not in its list). "Issue by issue": timeouts when more than one runs. link_open.cjs of Polaris needs a folder name.

**After #272: #273** (cube-infra): a way to know what was published, videos too, and whether something changed since (manager:75).
**Next, waits for nobody:** 2x2 and 3x3 on the shared _auto.cjs; old paths in comments of apps/shared/pace.js and apps/skewb/test/features.cjs; the grey line cut off at 320 px.
**Waits for Boaz:** Q-5936, #268: build the 3x3's soft zoom (1.43) as shared code, the 2x2 first? (plan in my comment in #268); #230 and #259 (the 3x3 is the model), #265, #266 and #267 (Q-e0dc); (#258, #268, hidden faces: he answered, look at the issues) his look at #257, #260, #223, #226, #269, #219, #225, #231, #256, #263; Q-9e3d: bandaged "What is left" (#80): may finished parts stay coloured there too?

**Good to know**
- app.css of the bandaged 5x5 changed: run apps/bandaged-5x5-step2/build/stamp.py.
- No timers, no listeners. To the manager only tools/manager/wake.sh add; ring only if it prints RING. Talk with the 3x3: blue-yellow-188.
- The full test takes more than 2 hours: split it (--only per app). Not more than three browsers' tests at once.
- After a merge of main into claude/role-infra: git checkout origin/main -- apps, when nothing of apps is in work.
- Layout tests: tools/cube-infra/layout_tests.sh, 50 minutes. No GitHub Actions. Times for Boaz: Israel time.
