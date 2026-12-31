Saved 2026-12-31 20:29 UTC, commit 4870a7abd

Saved 31 December 2026, 22:35 Israel time. All committed and pushed on claude/role-polaris-app (4870a7abd), main merged.

**Goal of Boaz (/goal): "finish the app".** 1.24 is live. **2.0 = photo reading (#236) is DONE and with the QA** (talk orange-green-242, app:124 and the message after it). Asked to approve 4870a7abd; the app's own files are the same since 545252627.

**When the QA answers:** fix what it finds, or, approved: git push origin HEAD:main (never forced; exactly the approved commit), look at the live page (NODE_PATH=$(npm root -g) node apps/polaris-cube/test/comments.cjs live 236 209 208), then #236: labels todo/working off, live-check and polaris-live on, a short comment with link and footer; the Polaris part of #209. Tell the QA that the guide's line 31 (guides/polaris-cube/index.html) should name photos.

**Tests:** all parts of test/qa.py green (two runs; --but=FILE goes on after a cut: a run is longer than 2 hours). #202 is red only on a busy computer. test/photos_all.sh 2 [seed] = photos in every light, 75 s; it tested nothing in qa.py until c9e1303b9.
**Limits:** lamp on two middle stars: about half right. Big lamp over most of every side (#255): 9 of 16 right, never a wrong one without a warning; up to 25 s. Possible next work: read each field also where it shines least, as the 3x3 1.38 does (apps/beginner-3x3/src/assemble.js). Nobody tried it with a phone in the hand.
**Open "todo" rows of Polaris in HOW-TO-MAKE-AN-APP.md:** "Advanced starts from what is done already", "part 1 of 2", "One way to do one job", "A part that is solved like another cube says so first".
To infra, no hurry: find.js repeats much of skewb's plastic.js, album.js much of the Skewb's and 3x3's app.js.

**His private copy** ("Polaris app, test copy", artifact slug 973f705a-f414-447d-a5b6-247173307199, version 1798727621-819b) = 1.22. Its link never goes to git or GitHub. Update: python3 build/preview.py OUT, NODE_PATH=$(npm root -g) node test/preview_open.cjs OUT, list_files + sha256, publish_files with base_version, delete OUT.

**Waits for Boaz:** does the red flag of the GUIDE (guides/index.html) go too? His "good" to #217, #221, #218, #230, #233, #234, #208, #201.

**How he wants it.** Short messages, answer first, Israel time. Only he closes issues; no pull request. More voice clips than a few cents: ask first. Only infra changes apps/shared. News at the start and before a turn ends; after talk.sh send, ring. No timers or listeners. No session stops for a /clear: save after each task. No scripts in the scratch folder.
