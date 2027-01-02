Saved 2027-01-02 09:55 UTC, commit 776def046

Saved 2 January 2027, for the shutdown of all six Polaris sessions (Boaz in the manager's chat, through the QA).

**Polaris app 2.6 is LIVE.** Nothing in work, nothing of the app that is not on main. 2.5: Back above the ready cubes (#256), the 8 corners flash in Step 1 (#284), "Part 1 of 2" in Step 3 (plan line 10). 2.6: the click (#274), icons at the top with the gear (#275), smooth zoom (#271), the locks stay on their stars during the ten moves (#276).

**Side branch claude/polaris-free-play:** one file, apps/polaris-cube/test/play_solve.mjs: can the app solve every cube that can be played? 200 of 200, both ways; a run of 1,200 was cut off without a result. Free play (#279) itself is NOT built: Boaz, 1 January: "Excluded playing with the cube". Only if he asks again: designs/free-play says that the Polaris has the buttons and the view already ("Turn it", src/free.js); missing are the pencil in the guiding, and Back with its question.

**Next, only when the QA gives it:** the big lamp in photos (as in #255): read each field also where it shines least (underShine in apps/beginner-3x3/src/assemble.js). Lessons stay as they are (Boaz: "Keep lessons as now"). MOST = 4 in "Which one is yours?" stays (QA). Small: in "My cubes" Back is in the top line and scrolls away in a long list; #256 was only about the ready cubes.

**Waits for a person:** a real phone with 2.6; the click by ear; two voice clips in Step 3, above all the Hebrew one ("The first four corners have their own leaves now..."; it comes in about 1 solve of 11). Open, any time: Boaz's "good" to #217, #221, #218, #230, #233, #234, #208, #201.

**Tests:** python3 test/qa.py is longer than 2 hours: --only=PATTERN, or --but=FILE to go on after a cut. Never --help: it starts the full run. guide.cjs runs in parts (intro steps lessons walk buttons lost mixed), three at once; "walk" alone needs 10 to 15 minutes. New: test/new_26.cjs (ONLY=icons, click, zoom, locks), fours.mjs, fours_look.cjs, like_2x2.cjs. Without a graphics card a picture takes a second: discs() of site.cjs; never four browsers with the real drawing at once. test/photos_all.sh 2 [seed]: photos in every light, 75 s. #202 is red only on a busy computer.
**Limits of the photos:** lamp on two middle stars: about half right. Big lamp over most of every side: 9 of 16, never a wrong one without a warning; up to 25 s.
"refusing to merge unrelated histories" in a new session = the shallow clone: git fetch --deepen=300 origin main claude/role-polaris-app.
To infra, no hurry: find.js repeats much of skewb's plastic.js, album.js much of the Skewb's and 3x3's app.js.

**His private copy** "Polaris app, test copy" is 1.22, old. Its link never goes to git. Updating it needs the extra `pages` (ask Boaz).

**How he wants it.** Short messages, answer first, Israel time. Only he closes issues, only the manager writes to them; no pull request. More voice clips than a few cents: ask first. Only infra changes apps/shared. No timers or listeners. No scripts in the scratch folder.
