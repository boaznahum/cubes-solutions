Saved 2027-01-01 09:10 UTC, commit 15782171a

**Goal from Boaz, 1 January 2027 (manager:68): "start cube 3x3 and infra and give them goal to finish all tonight".** The 3x3 QA approves. Talk: blue-yellow-188.

**First: short-start** (manager:77, Boaz: "I want to test it on a new session", the Polaris team). how-to-create-a-cube/designs/short-start/IMPLEMENTATION.md, "The scripts".
- Point 1 is on main (34221c419), the manager knows and starts the Polaris team.
- Points 2 and 4: 15782171a waits for the QA's yes (infra:80), then to_main.sh.
- Point 3: on main only the newest 5 messages at a first look (d22d17af3); the design wants: since the role's last step (runs/ID.md), newest first, at most 2,000 characters. Careful: the hook writes the last step before each message. Point 5: a hook that cuts long output, tests print only what failed. Both open.

**1.45 of the 3x3 app** holds my e28a4d468 (#272 settings, #266 signs, Polaris 2.2, photos.js). "infra is green" sent (infra:78); the 3x3 app pushes, not me. Test only: 069241ce0 (branch claude/role-infra-settings-test), push it after them if they don't take it. When live: _settings.cjs live, tools/checks.sh, tools/issue-app-live.py "polaris app" polaris 272 "2.2, menu, Settings", tell the manager.
The same last 18 Polaris tests run on Boaz's computer (order white-white-324:infra:5, "read, I begin" 10:53): look at hw's answer: git show origin/claude/step2-video-inbox:talks/white-white-324/hw.md. Tell Boaz the result.

**Then:** src/tutorial.js of the 3x3 into apps/shared, with "Skip intro" (#230, #267); #273: what was published, videos too (the 3x3 main video only, Q-1d1b), and did it change since.

**Waits for Boaz:** Q-517c (asked in my chat, 11:04): switch off about 27 unused tools in THIS session only, .claude/settings.local.json, list in manager:76; compare with tools/designer/context_look.py before and after a new start; not before his yes here. Q-5936: soft zoom (#268) for the other apps, the 2x2 first? Q-9e3d: bandaged "What is left" (#80). #265 for the other apps.

**Old red tests, the same on main:** #81 (bandaged 5x5), outlines.cjs (Skewb, both bandaged), menu.cjs (both bandaged), second_tap.cjs (bandaged 5x5), drawing, cubes, help.cjs (Bandaged 3x3), sideways.cjs (Polaris, Bandaged 3x3). Polaris "issue by issue": issues without a test, and #213 is timing.

**Small, later:** 2x2 and 3x3 on the shared _auto.cjs; old paths in comments of apps/shared/pace.js and apps/skewb/test/features.cjs; the grey line cut off at 320 px; tools/cube-infra/link_tests.sh (never run), to_shared_photos.py, previews/infra are not on main; old worktrees (git worktree list).

**Good to know**
- app.css of the bandaged 5x5 changed: apps/bandaged-5x5-step2/build/stamp.py. An app's qa.py has no --list.
- Not more than three browser tests at once here. Boaz's computer runs 10 at once in WSL2; video and voice go first there.
- After a merge of main into claude/role-infra: git checkout origin/main -- apps, when nothing of apps is in work.
- role.sh runs from a copy in .git/role-tools.
