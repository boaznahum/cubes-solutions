Saved 2026-12-31 17:17 UTC, commit 6f77f7be3

Saved 31 December 2026, about 17:58 Israel time, for a /clear at 75%. All is committed and pushed. (Older details: the README of the app, FOR-THE-GUIDE.md, the issues.)

**State.** My 1.23 = 23e98980b is PUSHED to main (31 December, about 18:15), approved by the QA (qa:263), all 16 tests green, scratch cleaned. Boaz knows 1.22, the green "?", is live.
**1.23 is LIVE since 18:08,** files compared; the QA knows (app:120) and may let the guide's links (#220) go on main; Boaz was told. Nothing in work: wait for the QA.
**1.24 = 6f77f7be3 is LIVE:** the red flag is off the app. Asked Boaz: does the flag of the GUIDE (guides/index.html) go too, and does photo reading (#236) begin now? No answer yet. Nothing else in work.

**His private copy** ("Polaris app, test copy", artifact slug 973f705a-f414-447d-a5b6-247173307199, version 1798727621-819b) = infra's 1.22, without my 1.23. Its link never goes to git or GitHub. Update: python3 build/preview.py OUT, NODE_PATH=$(npm root -g) node test/preview_open.cjs OUT, list_files + sha256 to see what differs, publish_files with base_version. Then delete OUT.

**Waits for Boaz:** he hasn't said "good" to the arrows (#218), nor to #230, #233, #234, #208, #201 and the "All apps" lines of Polaris. #236, photos of a scrambled cube: not begun. Boaz, 31 December: "But I already provided when you asked me to create the realistic images": right, all 6 SOLVED sides, straight from the front, are in tools/polaris-cube/photos/face-solved-COLOUR-straight.jpg (900 x 1200). They are enough to begin: the net of the 13 pieces, the six colours, and made-up mixed sides put together from them. Not there (looked in git and in Drive, Polaris Cube): a whole set of 6 straight photos of one MIXED closed cube; the mixed ones are slanted, single and cut out. One such set only for the last test. Asked him whether to begin; no answer yet.

**The clock beside each answer** is now on main for all sessions (tools/show-time.py); the trial plugin is uninstalled here. Nothing to do.

**Tests.** python3 test/qa.py takes longer than 2 hours: --only=PATTERN or --but=FILE. Never --help: it starts the full run. script.mjs needs more than a minute: in the background. "Auto, its buttons" is red by a fault of the test (told infra). A new issue with the label polaris-app needs its check in test/comments.cjs and a line in apps/HOW-TO-MAKE-AN-APP.md (tools/app-page-check.py). live_walk.cjs needs about 25 minutes. Pictures of arrows: test/axis_look.cjs, test/arrow_pages.cjs.

**How he wants it.** Commit and push to the private branch before and after every small step. Short messages, the answer first, a tappable link, Israel time. Only he closes issues; no pull request. More voice clips than a few cents: ask first. Only infra changes apps/shared. bash tools/role.sh news at the start and before a turn ends; after talk.sh send, ring with send_message. New rule of 31 December: his words go to the manager (--boaz) only when a decision of his is needed or something must be passed on; else to the QA, or nowhere.
Practice: at most 2 to 4 browser tests at once; commands under a minute, longer ones in the background. No edit scripts in the scratch folder (the Stop hook): edit inline. After an automatic edit of index.html look at a phone upright and on its side.
