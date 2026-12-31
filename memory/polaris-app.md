Saved 2026-12-31 15:59 UTC, commit 23e98980b

Saved 31 December 2026, about 17:58 Israel time, for a /clear at 75%. All is committed and pushed. (Older details: the README of the app, FOR-THE-GUIDE.md, the issues.)

**State.** 1.22 with the green "?" is LIVE since 17:53 (infra, 9e01f84a), Boaz was told. Opus, medium, is right.

**NOW, my 1.23 = 23e98980b** on claude/role-polaris-app (main 9e01f84a merged): the guide's words (from_guide.py), cubes p14 to p20 for the guide's links, page ids gaps and stays, "This is an example.", three own lines in the help, the release line, comments.cjs 226. The QA has the commit (answer to qa:262).
- **Tests were running at 17:57** in the background, 4 at a time; each writes /tmp/claude-0/s/265002702096/scratchpad/o/NAME, its last line is "exit N": links, open, comments, page, keep, hand, script, glink, titles, said, leaves_kept, steps_kept, lesson, keys, live, player. A file missing or without "exit": run it again (app_links.cjs: in a worktree of claude/role-polaris-guide with my branch merged in; link_open.cjs needs the folder of build/preview.py). All green: tell the QA; red: look, fix.
- **Then:** the QA HAS APPROVED 23e98980b (qa:263), to push as soon as my tests are green (a merge of main on top is fine; other code: a new approval): git push origin HEAD:main (never forced), look at the live page, labels and lines of #219, #220, #226, tell the QA. Only after that may the guide's links (claude/role-polaris-guide) go on main: say so to the QA.
- Clean up after the tests: git worktree remove --force /tmp/claude-0/s/265002702096/scratchpad/g, and delete out, o, links beside it (the Stop hook speaks of out: it is only the built copy).

**His private copy** ("Polaris app, test copy", artifact slug 973f705a-f414-447d-a5b6-247173307199, version 1798727621-819b) = infra's 1.22, without my 1.23. Its link never goes to git or GitHub. Update: python3 build/preview.py OUT, NODE_PATH=$(npm root -g) node test/preview_open.cjs OUT, list_files + sha256 to see what differs, publish_files with base_version. Then delete OUT.

**Waits for Boaz:** he hasn't said "good" to the arrows (#218), nor to #230, #233, #234, #208, #201 and the "All apps" lines of Polaris. #236, photos of a scrambled cube: an open issue, not begun; told him what is needed: 6 photos a set, first one solved and one mixed cube, then 2 or 3 in other light.

**The clock beside each answer** is now on main for all sessions (tools/show-time.py); the trial plugin is uninstalled here. Nothing to do.

**Tests.** python3 test/qa.py takes longer than 2 hours: --only=PATTERN or --but=FILE. Never --help: it starts the full run. script.mjs needs more than a minute: in the background. "Auto, its buttons" is red by a fault of the test (told infra). A new issue with the label polaris-app needs its check in test/comments.cjs and a line in apps/HOW-TO-MAKE-AN-APP.md (tools/app-page-check.py). live_walk.cjs needs about 25 minutes. Pictures of arrows: test/axis_look.cjs, test/arrow_pages.cjs.

**How he wants it.** Commit and push to the private branch before and after every small step. Short messages, the answer first, a tappable link, Israel time. Only he closes issues; no pull request. More voice clips than a few cents: ask first. Only infra changes apps/shared. bash tools/role.sh news at the start and before a turn ends; after talk.sh send, ring with send_message. New rule of 31 December: his words go to the manager (--boaz) only when a decision of his is needed or something must be passed on; else to the QA, or nowhere.
Practice: at most 2 to 4 browser tests at once; commands under a minute, longer ones in the background. No edit scripts in the scratch folder (the Stop hook): edit inline. After an automatic edit of index.html look at a phone upright and on its side.
