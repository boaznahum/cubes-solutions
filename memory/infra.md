Saved 2027-01-01 10:44 UTC, commit 88a9e1e82

AFTER THE CLEAR, FIRST: run python3 tools/designer/context_look.py, write in your chat "Context after the clear: N tokens" (first step, and now), and send the same line to the manager: bash tools/manager/wake.sh add infra. Then take this line out of the memory. Begin no new work before Boaz says "go on".

**Goal from Boaz, 1 January 2027 (manager:68): "start cube 3x3 and infra and give them goal to finish all tonight".** The 3x3 QA approves. Talk: blue-yellow-188.

**In work, #274, the click sound** (Boaz through app:159: "Make sure that the infra guy does its part"): b353bbedb, branch claude/role-infra-click, worktree rel: apps/shared/click.js, the list in settings.js, Polaris 2.3, test _click.cjs (56 ok). The 3x3 app builds on it and pushes it inside its next version; the QA's yes is asked (infra:89). Then: live look; what #274 must say goes to the manager's queue (only the manager writes to issues). A real phone is not tested. The QA reviews it with the app's commit, after Boaz's clear there (qa:304). Polaris: _settings.cjs, help.cjs and page.cjs all right. Shared menu.cjs doesn't run for Polaris, though all.py says ok.

**#275, icons at the top** in place of "I'm lost", "Start again", "Back", "Home", and the settings gear beside them; the 3x3 first (Boaz through app:166: start when the issue is open; it is). The picture is in my chat, made by tools/cube-infra/top_icons_look.cjs (claude/role-infra). **Waits for Boaz: Q-eea7, are these the right icons?** Then I build apps/shared/top.js, `top({ lost, again, back, home, settings })`: keeps the elements and their onclick, names for a screen reader, the gear opens Settings; 48 x 48, at 320 pixels 42 wide. The app puts it in and changes its texts and help.

**Short-start:** points 1 to 5 and the extras are live. Open: all.py prints each right test.

**Small, from the Designer (manager:86):** 1. tools/app-page-check.py (PAGE, "text") and tools/cube-check.py (line 76) also read how-to-create-a-cube/ISSUES.md when it is there; push, tell the Designer (white-white-324). 2. tools/talk.sh put(): more tries with a random pause; role.sh says loudly when a memory was NOT saved.

**1.45 is live with #272** (Polaris 2.2), tested live, issue line set. The 18 tests on Boaz's computer: all right (hw:148).

**On main:** 132dd9a8c apps/shared/tutorial.js, 3x3 1.46 (#230, #267); e4f4ef4f1 tools/published.py and published.json (#273). 1.46 is tested live; #273 has live-check and a comment. 2x2, Skewb, bandaged 5x5 have no Tutorial yet: their lessons are the work of each app (ask the manager when their teams open).

**Next:** the signs (#266) with the switch of #272 in the 2x2, Skewb, both bandaged apps: infra builds them, the teams stay closed (manager:78).

**Waits for Boaz:** Q-d4b5: the YouTube link of the 2x2 video(s), then tools/published.py add. Q-5936: soft zoom (#268) for the other apps, the 2x2 first? Q-9e3d: bandaged "What is left" (#80). #265 for the other apps.

**Old red tests, the same on main:** #81 (bandaged 5x5), outlines.cjs (Skewb, both bandaged), menu.cjs (both bandaged), second_tap.cjs (bandaged 5x5), drawing, cubes, help.cjs (Bandaged 3x3), sideways.cjs (Polaris, Bandaged 3x3). Polaris "issue by issue": issues without a test, and #213 is timing.

**Small, later:** 2x2 and 3x3 on the shared _auto.cjs; old paths in comments of apps/shared/pace.js and apps/skewb/test/features.cjs; the grey line cut off at 320 px; tools/cube-infra/link_tests.sh (never run), to_shared_photos.py, previews/infra are not on main; old worktrees (git worktree list).

**Good to know**
- app.css of the bandaged 5x5 changed: apps/bandaged-5x5-step2/build/stamp.py. An app's qa.py has no --list.
- Not more than three browser tests at once here. Boaz's computer runs 10 at once in WSL2; video and voice go first there.
- After a merge of main into claude/role-infra: git checkout origin/main -- apps, when nothing of apps is in work.
- role.sh runs from a copy in .git/role-tools.
