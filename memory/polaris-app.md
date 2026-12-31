Saved 2026-12-31 17:44 UTC, commit fc951509f

Saved 31 December 2026, 19:45 Israel time, for a /clear at 75%. All is committed and pushed on claude/role-polaris-app (fc951509f), main merged. (Older details: the README of the app, FOR-THE-GUIDE.md, the issues.)

**1.24 is LIVE.** Open question to Boaz: the red flag is off the app; does the flag of the GUIDE (guides/index.html) go too?

**NOW: photo reading (#236), version 2.0, on my branch, NOT live, the QA was not told yet.** It works from the six photos to the guiding.
- src/find.js finds the side (20 lines, no black net); src/photos.js: 13 fields; src/assemble.js: any order, any way round, the nearest real cube; src/album.js: the photos on the first screen, the four dots, the line at the bottom; src/app.js "from six photos": "Is this your cube?", "Which one is your cube?" (more than one fits: all shown, up to 4). "No, change it" opens the page by hand, filled with what was read. "Turn it" now stands beside "My cubes", because Camera and Gallery came into the row.
- Tests: test/photos.mjs [N] [WORD] [seed] (reader; run its kinds side by side, each about a minute: real | "real, dark" | "real, a lamp" | "drawn, shine" ...), test/photo_page.cjs [OUT] (the whole page, about 40 s, all right).
- Measured: his 6 mixed and 6 solved photos are read right, 12 of 12 orders; in other light, very dark, uneven, shiny, tilted: always the right cube; finder 119 of 120 tilted ones within 6 %. Only "drawn, shine on two centres" fails now and then: new photos asked, or another cube WITH a warning; never a wrong cube without a word so far. That test line is therefore red: judge if its limit (75 %) should be lower for this kind, and say it openly.

**Still to do, in this order:**
1. Pink frames: also on his good photos 3 fields (5 pieces) are "hard to read" (pale corners, top right). Perhaps too careful; hard() in assemble.js.
2. "Is this your cube?" with photos: the two cubes are small on a phone 375 x 667; look at 320 x 568, 360 x 640, 844 x 390 too (fitCheck idea in the 3x3), also the first screen, #which and #none, in both languages. #which was never seen in a browser yet: try a cube of 3 to 5 turns.
3. Voice: one sentence new, "This is the cube from your photos.", English and Hebrew, no clip yet (0.00 dollars; build/voice_list.mjs en | he, then index). Check "Never two voices".
4. All other tests of the app: they know the old first screen (4 buttons in the row, #free moved, "The app shows you each move."), ABOUT without photos: false. python3 test/qa.py --only=PATTERN, add the two new tests to qa.py; test/comments.cjs check for #236 and #209.
5. apps/polaris-cube/README.md (new files), rows "todo" of the photos in apps/HOW-TO-MAKE-AN-APP.md (tools/app-page-check.py), tools/polaris-cube/README.md.
6. Then the QA (talk, ring), after its approval main, then the issue: working -> live-check.
To infra, no hurry: find.js repeats much of apps/skewb/src/plastic.js, and album.js much of the Skewb's and 3x3's app.js; both could go to apps/shared.

**His private copy** ("Polaris app, test copy", artifact slug 973f705a-f414-447d-a5b6-247173307199, version 1798727621-819b) = 1.22. Its link never goes to git or GitHub. Update: python3 build/preview.py OUT, NODE_PATH=$(npm root -g) node test/preview_open.cjs OUT, list_files + sha256 to see what differs, publish_files with base_version. Then delete OUT.

**Waits for Boaz:** he hasn't said "good" to the arrows (#218), nor to #230, #233, #234, #208, #201 and the "All apps" lines of Polaris.

**Tests.** python3 test/qa.py takes longer than 2 hours: --only=PATTERN or --but=FILE. Never --help: it starts the full run. script.mjs needs more than a minute: in the background. "Auto, its buttons" is red by a fault of the test (told infra). live_walk.cjs needs about 25 minutes.

**How he wants it.** Commit and push to the private branch before and after every small step. Short messages, the answer first, a tappable link, Israel time. Only he closes issues; no pull request. More voice clips than a few cents: ask first. Only infra changes apps/shared. bash tools/role.sh news at the start and before a turn ends; after talk.sh send, ring with send_message. His words go to the manager (--boaz) only when a decision of his is needed or something must be passed on; else to the QA, or nowhere.
Practice: commands under a minute, slow tests split and side by side (at most 4), longer ones in the background. Tell him in a few words now and then what you do. No edit scripts in the scratch folder (the Stop hook): edit inline. After an automatic edit of index.html look at a phone upright and on its side.
