Saved 2026-12-31 15:26 UTC, commit 1962c2736

Saved 31 December 2026, about 17:15 Israel time, before a /clear at 60%. All is committed and pushed; nothing half done. (Older details: the README of the app, FOR-THE-GUIDE.md, the issues.)

**State.** 1.21 is LIVE. Boaz typed "Stay on Sonnet" at the start, later he set /model claude-opus-5-6 himself: Opus, medium, is right.

**NEXT, my 1.23** (branch claude/role-polaris-app, 1962c2736, which has the guide of b9278b172 too; told the QA, answers to qa:257 and qa:260):
- 79e6d4439 the guide's new words taken in by from_guide.py; a1cd27aa4 cubes p14 to p20 for the guide's links ("example": true, not in the list), page ids gaps and stays, "This is an example." on the page a link opens (#220, #219); 39570c164 a test.
- Missing: VERSION 1.23 and its line in src/notes.js. WAIT until infra's 1.22 (#226, the "?" help, claude/role-infra) is on main; infra guessed about 19:00 on 31 December (infra:23). Then: merge main, 1.23, notes line (English, Hebrew, one line at 320 px), tools/app-version-check.py, tools/app-page-check.py, test/comments.cjs, send the QA the commit. Push to main only after the QA's approval of that commit.
- The guide's links (claude/role-polaris-guide, 5d6992016) must not go on main before 1.23. Their test: merge both branches in a worktree, there node tools/polaris-cube/app_links.cjs OUT (ok, 46 links).
- After 1.22 is on main: comments.cjs 226 must look at the "?"; the Polaris's own line of the help goes in ABOUT, help: [...] (apps/shared/README.md).
- Not run on this: the full qa.py.

**Boaz asks often "is the help button live?"** Check main and the site's src/version.js, answer with the time. His words of 31 December: "Publish when the tests are green", and he meant "The help button": infra publishes it itself, the manager was told.

**His private copy** ("Polaris app, test copy", artifact slug 973f705a-f414-447d-a5b6-247173307199, version 1798727621-819b) = infra's 1.22 with the "?", without my 1.23. Its link never goes to git or GitHub. Update: python3 build/preview.py OUT, NODE_PATH=$(npm root -g) node test/preview_open.cjs OUT, list_files + sha256 to see what differs, publish_files with base_version. Then delete OUT.

**Waits for Boaz:** he hasn't said "good" to the arrows (#218), nor to #230, #233, #234, #208, #201 and the "All apps" lines of Polaris. #236, photos of a scrambled cube: an open issue, not begun; told him what is needed: 6 photos a set, first one solved and one mixed cube, then 2 or 3 in other light.

**The clock beside each answer** is now on main for all sessions (tools/show-time.py); the trial plugin is uninstalled here. Nothing to do.

**Tests.** python3 test/qa.py takes longer than 2 hours: --only=PATTERN or --but=FILE. Never --help: it starts the full run. script.mjs needs more than a minute: in the background. "Auto, its buttons" is red by a fault of the test (told infra). A new issue with the label polaris-app needs its check in test/comments.cjs and a line in apps/HOW-TO-MAKE-AN-APP.md (tools/app-page-check.py). live_walk.cjs needs about 25 minutes. Pictures of arrows: test/axis_look.cjs, test/arrow_pages.cjs.

**How he wants it.** Commit and push to the private branch before and after every small step. Short messages, the answer first, a tappable link, Israel time. Only he closes issues; no pull request. More voice clips than a few cents: ask first. Only infra changes apps/shared. bash tools/role.sh news at the start and before a turn ends; after talk.sh send, ring with send_message. New rule of 31 December: his words go to the manager (--boaz) only when a decision of his is needed or something must be passed on; else to the QA, or nowhere.
Practice: at most 2 to 4 browser tests at once; commands under a minute, longer ones in the background. No edit scripts in the scratch folder (the Stop hook): edit inline. After an automatic edit of index.html look at a phone upright and on its side.
