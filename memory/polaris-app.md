Saved 2027-01-02 14:48 UTC, commit 2b09ea32

Saved 2 January 2027. **Polaris app 2.9 is LIVE** (main 0288352a, approved by the QA). Nothing in work, nothing of the app that is not on main.

2.9: a picture on a screen that was not open also comes back after the background (#196): draw.js size() keeps the size it had (wide, high), free.js draws its two small pictures also while "Turn it" is closed. Test: test/picture_lost.cjs (ONLY=guide, lists, mix, hand, photos, turn), limit 200 values by at most 24: a new WebGL canvas of another size rounds differently (tools/polaris-cube/picture_diff.cjs). 2.7 and 2.8 came from others (#312).
#316: the Polaris never said "home gate"; "the source", "המקור" in Step 3 stays (QA). Free play (#279) is NOT built: Boaz, 1 January: "Excluded playing with the cube"; only if he asks again (branch claude/polaris-free-play: play_solve.mjs; designs/free-play).

**Next, only when the QA gives it:** the big lamp in photos (as in #255): read each field also where it shines least (underShine in apps/beginner-3x3/src/assemble.js). Lessons stay as they are (Boaz). MOST = 4 in "Which one is yours?" stays (QA). Small: in "My cubes" Back scrolls away in a long list.

**Waits for a person:** a real phone with 2.9; the click by ear; two voice clips in Step 3, above all the Hebrew one ("The first four corners have their own leaves now..."). Open, any time: Boaz's "good" to #217, #221, #218, #230, #233, #234, #208, #201.

**Tests:** python3 test/qa.py took 1 h 59 min, two at a time: just under the two-hour limit of a background command; --only=PATTERN, or --but=FILE to go on after a cut. Never --help: it starts the full run. "issue by issue" shows only its last 14 lines: run comments.cjs with the issue numbers in two halves side by side (13 minutes). live_walk.cjs needs more than 30 minutes: give it 110. "common page" was red only for the Redi Barrel. Without a graphics card a picture takes a second: discs() of site.cjs; never four browsers with the real drawing at once. test/photos_all.sh 2 [seed]: photos in every light, 75 s. #202 is red only on a busy computer.
**Limits of the photos:** lamp on two middle stars: about half right. Big lamp over most of every side: 9 of 16, never a wrong one without a warning; up to 25 s.
"refusing to merge unrelated histories" in a new session = the shallow clone: git fetch --deepen=300 origin main claude/role-polaris-app.
To infra, no hurry: find.js repeats much of skewb's plastic.js, album.js much of the Skewb's and 3x3's app.js.

**His private copy** "Polaris app, test copy" is 1.22, old. Its link never goes to git. Updating it needs the extra `pages` (ask Boaz).

**How he wants it.** Short messages, answer first, Israel time. Only he closes issues, only the manager writes to them; no pull request. More voice clips than a few cents: ask first. Only infra changes apps/shared. No timers or listeners. No scripts in the scratch folder. Nobody messages the manager: wake.sh add, no ring.
