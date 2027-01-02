Saved 2027-01-02 05:26 UTC, commit f0b8d0aa4

AFTER THE CLEAR, FIRST: run python3 tools/designer/context_look.py, write in your chat "Context after the clear: N tokens" (first step, and now), and send the same line to the manager: bash tools/manager/wake.sh add infra. Then take this line out of the memory. Begin no new work before Boaz says "go on".

**Goal from Boaz, 1 January 2027 (manager:68): "start cube 3x3 and infra and give them goal to finish all tonight".** The 3x3 QA approves. Talk: blue-yellow-188.

**#274 (click sound) and #275 (icons at the top) are live** in the 3x3 1.48, looked at live on 1 January 13:35 (_top.cjs live 52 of 52; tools/cube-infra/click_live.cjs: 8 clicks with the voice, 0 without); the manager has the report for the issues. The other apps (2x2 1.34, Skewb 1.35, bandaged 5x5 2.40, Bandaged 3x3 0.10, Polaris 2.4) have only new numbers: their click and icons wait for Boaz's word, a few lines each (apps/shared/README.md). Not tested: a real phone. Shared menu.cjs doesn't run for Polaris, though all.py says ok.


**On main:** 132dd9a8c apps/shared/tutorial.js, 3x3 1.46 (#230, #267); e4f4ef4f1 tools/published.py and published.json (#273). 1.46 is tested live; #273 has live-check and a comment. 2x2, Skewb, bandaged 5x5 have no Tutorial yet: their lessons are the work of each app (ask the manager when their teams open).

**Could be shared (the Bandaged 3x3 app asks, no hurry):** place() of its view.js, look(), film() and riding() of its draw.js (test/travel.mjs; for #276).

**NIGHT ORDER of Boaz, 2 January 01:13 (manager:75), until the morning:** work without questions to him, collect them; the 2x2 team works, then the bandaged 5x5; they build #266 themselves. Infra only helps when a QA asks for something in apps/shared; don't wait for the /clear. Still his yes: money, deleting what is not mine, closing issues, YouTube. Later: #266 in the Skewb.

**Live:** byhand.js takes many as an object (3aea220c3): 2x2 2.2, Skewb 1.36, bandaged 5x5 2.42, Bandaged 3x3 1.1, Polaris 2.7, 3x3 1.51. apps/shared/test/_slow.cjs APP: a new cube starts without cubes.json; repaired on the bandaged 5x5's branch before its 3.0. **In work:** 7de53c3d5 (_auto, menu, outlines.cjs for the bandaged 5x5 3.0), branch claude/role-infra-small, has the yes; with d649ed35d (same_drawing.cjs, yes asked) to main ONLY after the 3.0 is live, bandaged-qa rings.

**In work, #312 (manager:79):** apps/shared/rolled.js, 0eca61b51, branch claude/role-infra-rolled (worktree rel), all tests right; waits for the yes of 2x2x3-qa, then to_main.sh, look live, lines for the manager. bandaged-app has its two lines (infra). The branch claude/role-infra-small waits for 3.0 (above).

**Waits for Boaz:** Q-d4b5: the YouTube link of the 2x2 video(s), then tools/published.py add. Q-5936: soft zoom (#268) for the other apps, the 2x2 first? Q-9e3d: bandaged "What is left" (#80). #265 for the other apps.

**Old red tests, the same on main:** #81 (bandaged 5x5), outlines.cjs (Skewb, both bandaged), menu.cjs (both bandaged), second_tap.cjs (bandaged 5x5), drawing, cubes.cjs (Bandaged 3x3), sideways.cjs (Polaris, Bandaged 3x3). Polaris "issue by issue": issues without a test, and #213 is timing.

**Small, later:** 2x2 and 3x3 on the shared _auto.cjs; old paths in comments of apps/shared/pace.js and apps/skewb/test/features.cjs; the grey line cut off at 320 px; tools/cube-infra/link_tests.sh (never run), to_shared_photos.py, previews/infra are not on main; old worktrees (git worktree list).

**Good to know**
- app.css of the bandaged 5x5 changed: apps/bandaged-5x5-step2/build/stamp.py. An app's qa.py has no --list.
- Not more than three browser tests at once here. Boaz's computer runs 10 at once in WSL2; video and voice go first there.
- After a merge of main into claude/role-infra: git checkout origin/main -- apps, when nothing of apps is in work.
- role.sh runs from a copy in .git/role-tools.
