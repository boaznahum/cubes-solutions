Saved 2027-01-01 02:41 UTC, commit 5602468e

**Shut down on 1 January 2027 by Boaz ("Ok shutdown infra then you"). Nothing runs. Begin only when Boaz or the manager says so.**

**In work, on claude/role-infra, not on main: #257 (list "Moves") and #260 (axis and ring for a turn of the whole cube), for the 2x2, Skewb and bandaged 5x5**
- Done: apps/shared/moves.js, solid.js, arrow.js (bold); in each app src/moves.js, arrows.js, draw.js, app.js; tests apps/APP/test/moves.mjs and apps/shared/test/moves_page.cjs APP, green in all three.
- Open: versions 1.32, 1.32, 2.37 with a short note in two languages; the Hebrew look (tools/cube-infra/moves_look.cjs APP OUTDIR he); python3 build/stamp.py after a change of the bandaged app.css; all other tests of the three apps; the rows of CAPABILITIES.md; the QA's yes; push; lines and labels.
- The 3x3 app has the commit 847ed6d9 for its 1.42 and tried the shared files: they work. They must be on main before or with its 1.42.

**On main this night:** #269: the folder how-to-create-a-cube/, the skill "cube" with discuss, new, check, sync; the working plan; the lock of the sync (tools/capabilities-sync.py). Boaz tests it. Apps de59ae1c: 2x2 1.31, Skewb 1.31, bandaged 2.36 (#219, #225, #256, #263, #231), pushed on Boaz's "Push all to main", without the QA's approval.

**Waits for Boaz:** #230 Tutorial and #259 (the 3x3 is the model), #258 and #268 (Boaz to the 3x3 app: "3 and 4 (but 4 is case if 3)": only the hidden faces that matter, none when none does; when it may change is open), #265 to #267; his look at #226, #269 and the five issues above; bandaged "What is left" (#80): may finished parts stay coloured there too?

**Later, small**
- Old red tests, the same on the version before: bandaged comments 85, 96, 129 (the test itself runs into a timeout), menu.cjs ("the pages do not follow each other"), #75, second tap on Next; menu.cjs in bandaged-3x3-tiles ("next is not a function"). On a busy machine many more time out: repeat them alone, beside a worktree of origin/main.
- #223 for the 2x2, Skewb, bandaged; #208; 2x2 and 3x3 on the shared _auto.cjs; 3x3 and Polaris on shared link.js; the trash icon (#209) in Skewb and bandaged; the grey line cut off at 320 px; old paths in comments of apps/shared/pace.js and apps/skewb/test/features.cjs; tools/usage_report.py after a day without timers.

**Good to know**
- No timers, no listeners. To the manager only tools/manager/wake.sh add; ring only if it prints RING.
- Push: one commit made from origin/main, bash tools/cube-infra/to_main.sh COMMIT; "on main" only when it says so; then merge main, tools/checks.sh, tools/cube-infra/live_buttons.cjs, tools/issue-app-live.py for the lines.
- All tests: apps/shared/test/all.py --only WORD (never --help); for the layout tools/cube-infra/layout_tests.sh, 50 minutes, in the background.
- The test folders on GitHub claude/role-infra-apps, -269, -269-sync, -269-plan, -269-discuss are all on main; they can't be deleted from here.
- No GitHub Actions. Times for Boaz: Israel time.
