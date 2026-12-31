Saved 2026-12-31 17:26 UTC, commit 72b044532

Saved 31 December 2026, about 17:58 Israel time, for a /clear at 75%. All is committed and pushed. (Older details: the README of the app, FOR-THE-GUIDE.md, the issues.)

**1.24 = 6f77f7be3 is LIVE:** the red flag is off the app. Open question to Boaz: does the flag of the GUIDE (guides/index.html) go too?

**NOW: photo reading (#236), BEGIN HERE after the clear.** Boaz took and sent the 6 photos of one mixed closed cube in this chat (31 December, 19:25); all are good. They are in git (branch claude/role-polaris-app, not on main yet): tools/polaris-cube/photos/mixed1-COLOUR-star-straight.jpg, 900 x 1200, no EXIF; the answer, read by eye, is in tools/polaris-cube/README.md. No code is written yet. Tell the QA (nothing about #236 was sent to it yet). Plan:
1. src/photos.js: 13 fields with the shapes of SIDES in src/hand.js, on the shared reader (apps/shared/net.js, fields + dark + noNet). The Polaris has no black lines, only thin seams, and white pieces on a white table: the model is apps/skewb/src/plastic.js (a finder by lines and even fields; its lines are the Skewb diamond, ours the star and the leaves). Test it on the 6 solved and 6 mixed photos.
2. src/assemble.js: any order, any way round. The stars change places, so a star does not say which side it is: the first photo is in front, 5! x 4^5 ways, cut early by the corners, then leaves (HOME, possible() in hand.js; apps/shared/assign.js for the cheapest places); colours with colourReader of apps/shared/light.js (fields 13, centre = the star). Several cubes fit: show all.
3. The page: Camera and Gallery in the row of the first screen, number and trash on each photo (#209), four dots, "Is this your cube?", canvas put back (#196), as in apps/skewb/src/app.js; "photos stay on your phone", ABOUT photos: true (#180); English and Hebrew; the rows "todo" of the photos in HOW-TO-MAKE-AN-APP.md.
4. Tests: real photos, other light, shine, any order; then the QA, then main.

**His private copy** ("Polaris app, test copy", artifact slug 973f705a-f414-447d-a5b6-247173307199, version 1798727621-819b) = infra's 1.22, without my 1.23. Its link never goes to git or GitHub. Update: python3 build/preview.py OUT, NODE_PATH=$(npm root -g) node test/preview_open.cjs OUT, list_files + sha256 to see what differs, publish_files with base_version. Then delete OUT.

**Waits for Boaz:** he hasn't said "good" to the arrows (#218), nor to #230, #233, #234, #208, #201 and the "All apps" lines of Polaris. The 6 solved sides are face-solved-COLOUR-straight.jpg in the same folder.

**The clock beside each answer** is now on main for all sessions (tools/show-time.py); the trial plugin is uninstalled here. Nothing to do.

**Tests.** python3 test/qa.py takes longer than 2 hours: --only=PATTERN or --but=FILE. Never --help: it starts the full run. script.mjs needs more than a minute: in the background. "Auto, its buttons" is red by a fault of the test (told infra). A new issue with the label polaris-app needs its check in test/comments.cjs and a line in apps/HOW-TO-MAKE-AN-APP.md (tools/app-page-check.py). live_walk.cjs needs about 25 minutes. Pictures of arrows: test/axis_look.cjs, test/arrow_pages.cjs.

**How he wants it.** Commit and push to the private branch before and after every small step. Short messages, the answer first, a tappable link, Israel time. Only he closes issues; no pull request. More voice clips than a few cents: ask first. Only infra changes apps/shared. bash tools/role.sh news at the start and before a turn ends; after talk.sh send, ring with send_message. New rule of 31 December: his words go to the manager (--boaz) only when a decision of his is needed or something must be passed on; else to the QA, or nowhere.
Practice: at most 2 to 4 browser tests at once; commands under a minute, longer ones in the background. No edit scripts in the scratch folder (the Stop hook): edit inline. After an automatic edit of index.html look at a phone upright and on its side.
