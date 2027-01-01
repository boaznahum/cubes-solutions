Saved 2027-01-01 09:18 UTC, commit 30e254373

**Goal from Boaz, 1 January 2027 (manager:68): "start cube 3x3 and infra and give them goal to finish all tonight".** The 3x3 QA approves. Talk: blue-yellow-188.

**First: short-start** (manager:77, Boaz: "I want to test it on a new session", the Polaris team). how-to-create-a-cube/designs/short-start/IMPLEMENTATION.md, "The scripts".
- Point 1 is on main (34221c419), the manager knows and starts the Polaris team.
- Points 2, 3, 4 are on main (9be1854b4 and the next).
- Point 5: the setting bashOutputMaxChars does it; I try 8000 in my .claude/settings.local.json (ignored by .git/info/exclude). For all: one line in settings.json, only after the Polaris test and the answer of the manager. Open: all.py prints each right test.

**1.45 is live with #272** (Polaris 2.2), tested live, issue line set. The 18 tests on Boaz's computer: all right (hw:148).

**In work, branch claude/role-infra-tutorial** (worktree in the scratchpad, folder rel), on main 70215bd25: d48d677b0 apps/shared/tutorial.js moved from the 3x3, 3x3 1.46 (#230, #267); 6ffbc5b17 tools/published.py and published.json (#273), and help.cjs counts the line Settings. Tests: u3.log in the scratchpad (3x3: start, menu and more); then ask the 3x3 QA's yes for both, to_main.sh each, live check, tell the 3x3 app. Then the other apps: 2x2, Skewb, bandaged 5x5 have no Tutorial; their lessons are the work of each app (#230: ask the manager when their teams open).

**Waits for Boaz:** Q-d4b5: the YouTube link of the 2x2 video(s), then tools/published.py add. Q-517c (asked in my chat, 11:04): switch off about 27 unused tools in THIS session only, .claude/settings.local.json, list in manager:76; compare with tools/designer/context_look.py before and after a new start; not before his yes here. Q-5936: soft zoom (#268) for the other apps, the 2x2 first? Q-9e3d: bandaged "What is left" (#80). #265 for the other apps.

**Old red tests, the same on main:** #81 (bandaged 5x5), outlines.cjs (Skewb, both bandaged), menu.cjs (both bandaged), second_tap.cjs (bandaged 5x5), drawing, cubes, help.cjs (Bandaged 3x3), sideways.cjs (Polaris, Bandaged 3x3). Polaris "issue by issue": issues without a test, and #213 is timing.

**Small, later:** 2x2 and 3x3 on the shared _auto.cjs; old paths in comments of apps/shared/pace.js and apps/skewb/test/features.cjs; the grey line cut off at 320 px; tools/cube-infra/link_tests.sh (never run), to_shared_photos.py, previews/infra are not on main; old worktrees (git worktree list).

**Good to know**
- app.css of the bandaged 5x5 changed: apps/bandaged-5x5-step2/build/stamp.py. An app's qa.py has no --list.
- Not more than three browser tests at once here. Boaz's computer runs 10 at once in WSL2; video and voice go first there.
- After a merge of main into claude/role-infra: git checkout origin/main -- apps, when nothing of apps is in work.
- role.sh runs from a copy in .git/role-tools.
