Saved 2027-01-01 00:21 UTC, commit 0ce57b2b

PAUSED (guide:23 and guide:25, 1 January; Boaz typed in the Guide's chat: "Do tell the video wait for it", "Tell it wait for the fix"): no script and no film until the Guide writes that the guide is fixed and LIVE on the site. Then merge main, take the text from that version, and go on below. Waiting costs nothing: end the turn.

Role bandaged-3x3-tiles-video. Opus, medium. QA: bandaged-3x3-tiles-qa (talk red-blue-458, I am "video").

ORDER NOW: qa:38 (1 January). Boaz, typed in the QA's chat: "You can start the video". V1 (#252): script and drawn film of the story, then the steps. Send the QA script and stills before anything long. No voice yet (after Gate 2); realistic films are V2. Build it so that a changed step is redone alone.
Follow the guide on claude/role-bandaged-3x3-tiles-guide, commit a425ecc9 (merged into my branch; the page on the site is the OLD method). words.json is old: the page is right. Boaz's words: each sub-step Now, goal, what to do; only forward; no numbers for places; "corner", "centre", "face"; a letter is a place; a turn of the whole cube is drawn.

WHERE I AM, in tools/bandaged-3x3-tiles/video/ (committed on my branch, not on main):
- cube.py: now on the guide's model.py and figures.py (colours, blocks, both holds). "c" = whole cube round the single corner, white on top -> orange on top (same as y' x').
- solve.py wrote solve.txt: one solve, 10 turns for step 1 (1.1 to 1.4), c, then 63 (2.1 to 2.4, 3); every sub-step has something to do.
- make.py: goals with shadow faces; new commands move (moves not written), hold orange/white, outline tile SIDE BLOCK, play 2.1 (no merge until the goal is reached); --silent = film without voice, sentences as long as guessed.
- part1-story.txt: first draft, --check passes, 2:38 guessed.
NEXT:
1. check.py: parts 1 and 2 pass (model, 69 turns). Part 3 fails: the made-up solve in scripts() ("start U R' / 1.1 R / 1.2 U' / 2.1 loop / 2.2 loop back") has a blocked turn, R' after U. Choose free turns. Then parts 3 and 4 and the BAD scripts have never run with the new commands.
2. python3 stills.py part1-story.txt OUTDIR: it ran, nobody has LOOKED at the sheets. Look at: size of the cube with three faces, left face against the logo, split goal with faces, words of the moves beside the bottom face, arrows.
3. README.md is old: commands, cube.py no longer a stand-in, solve.py, the parts.
4. Then send the QA the script and stills in the talk, and ring it. After its word: the silent film of the story, then the step scripts. My idea for the parts: 1 story, 2 step 1, 3 new hold and the loop, 4 to 7 steps 2.1 to 2.4 each alone, 8 step 3; joined later.
Not yet tried: a film through ffmpeg, the voice. Slow commands in parts, under a minute. tools/scratch-scripts-check.py by hand: with </dev/null.
