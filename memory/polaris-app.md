Saved 2027-01-01 12:36 UTC, commit 77bb2fd83

Saved 1 January 2027, for the shutdown that Boaz ordered (through the manager and the QA). The /clear asked for before never came, so the context after a clear was not measured.

**Polaris app 2.0 is LIVE** (photos). Nothing in work, nothing that is not on main. The start test (qa:283) is done: numbers to the Designer (white-white-324:app-polaris:3), report to the QA (app:127). No new work until Boaz gives some, through the QA.

**Next, only when the QA gives it:** the next version takes #256 (Back at the top in the list of ready cubes). Later the big lamp (as in #255): read each field also where it shines least, as the 3x3 1.38 does (underShine in apps/beginner-3x3/src/assemble.js). Then the "todo" rows of Polaris in HOW-TO-MAKE-AN-APP.md: "Advanced starts from what is done already", "part 1 of 2", "One way to do one job", "A part that is solved like another cube says so first". The sentence about photos in the guide (guides/polaris-cube/index.html line 31) is the guide session's job. Many "All apps" issues (#257 to #272) carry polaris-app too: the QA says when.

**Tests:** python3 test/qa.py is longer than 2 hours: --only=PATTERN, or --but=FILE to go on after a cut. Never --help: it starts the full run. All green on 31 December. #202 is red only on a busy computer. test/photos_all.sh 2 [seed] = photos in every light, 75 s.
**Limits:** lamp on two middle stars: about half right. Big lamp over most of every side: 9 of 16 right, in the tests never a wrong one without a warning; up to 25 s.
To infra, no hurry: find.js repeats much of skewb's plastic.js, album.js much of the Skewb's and 3x3's app.js.
**Git:** "refusing to merge unrelated histories" in a new session = the shallow clone: git fetch --deepen=300 origin main claude/role-polaris-app.

**His private copy** ("Polaris app, test copy", artifact slug 973f705a-f414-447d-a5b6-247173307199, version 1798727621-819b) = 1.22. Its link never goes to git or GitHub. Update needs the extra `pages` (ask Boaz): python3 build/preview.py OUT, NODE_PATH=$(npm root -g) node test/preview_open.cjs OUT, list_files + sha256, publish_files with base_version, delete OUT.

**Waits for Boaz:** nothing that stops work. The red flag of the guide is gone from guides/index.html. Open, any time: his "good" to #217, #221, #218, #230, #233, #234, #208, #201, and the Polaris line of #209. He hasn't said whether he tried the photos with a real cube.

**Issues:** only the manager writes to GitHub issues now; my text goes to its queue.

**How he wants it.** Short messages, answer first, Israel time. Only he closes issues; no pull request. More voice clips than a few cents: ask first. Only infra changes apps/shared. No timers or listeners. No scripts in the scratch folder.
