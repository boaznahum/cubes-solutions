Saved 2026-12-31 08:10 UTC, commit 5b2b08dbe

Saved 31 December 2026, before the /clear that Boaz asked for ("Prepare to clear"). (Older details: the README of the app, FOR-THE-GUIDE.md, the issues.)

**State. 1.19 is LIVE** (5b2b08dbe on main, 31 December, about 10:00). Boaz said "Publish" without waiting for the QA, whose chat waited for a /clear; the QA knows (app:106) and tests the live app afterwards. The guide on the site still has the old letters and Step 3 (#227, #235): the Guide's work.
Nothing is half done here. Red: _auto.cjs "the buttons in Auto" for the Polaris, a fault of the test (told the QA, for infra); every button was tried by hand and is right.

**His private copy** ("Polaris app, test copy", artifact slug 973f705a-f414-447d-a5b6-247173307199, version 1798703067-19d4) = fce763185. Its link never goes to git or GitHub. Update: `python3 build/preview.py OUT`, `NODE_PATH=$(npm root -g) node test/preview_open.cjs OUT`, list_files + sha256 to see what differs, publish_files with base_version. Then delete OUT (the Stop hook).

**What 1.19 has.** Letters R L B F r f (Right URF, Left ULF, Back ULB, Front DLF; F never needed); Step 2 explained first; Step 3 always `B' r B` from Right to Front, last corner `B' r B r B' r B`; hidden faces (his choice C); one introduction of 16 pages, every move played, "Skip intro"; the page Tutorial has everything in order, the first screen is clean; "Moves" closes with "Back to your step", Back, the phone's Back, a tap; Back beside Home from apps/shared/back.js; the shared Pause; a fourth speed; the voice complete in both languages (348 sentences).

**Tests.** `python3 test/qa.py` takes longer than the 2 hours of a background command here: use `--but=FILE` (not what an earlier output calls ok) or `--only=PATTERN`. All parts pass but "Auto, its buttons", red with the 40 s wait (1 line) and with infra's 90 s (24 lines): toBreak looks for pages with one turn at their end, and the Polaris has only 3 of them in 80, so it runs on to the solved cube, where Auto is off (my reading, app:106 for infra). Not run again on the last commit: "buttons", "by hand", "guiding" on 390 and 320 upright. A new issue with the label polaris-app needs its check in test/comments.cjs.

**Waits for Boaz:** help #226: in the menu (my suggestion) or a "?" button. His comments on the copy. Open besides: photos #154/#209, arrows #218 (y still has the old flat one; he likes the straight arrow, "the perpendicular vector is good, keep it").
**Waits for the guide:** letters, Step 3, order of the introduction (#235: which side is the front right after the pieces), links #220 (`#learn=moves&step=R`, `Rp`; `#ready=p08&step=2.1`). All in FOR-THE-GUIDE.md.

**How he wants it.** Commit and push to the private branch before and after every small step. Short messages, the answer first, a tappable link, Israel time. Only he closes issues; no pull request. More voice clips than a few cents: ask first. Only infra changes apps/shared. No listener any more (31 December): `bash tools/role.sh news` at the start and before a turn ends; after talk.sh send, ring with send_message.
Practice: at most 2 to 4 browser tests at once, this computer has no graphics card (a picture takes a second); commands about a minute, longer ones in the background. After an automatic edit of index.html look at both a phone upright and on its side: once a cut-off CSS rule narrowed the sideways page and only _auto.cjs noticed.
