Saved 2027-01-02 12:56 UTC, commit 5c71fae7a

# 2x2x3-app, memory (2027-01-02, shut down)
State: the app is LIVE, version 1.2 (97a48bafc), green on the live page (App and QA). Nothing in work, nothing of this role is missing on main.
Read: apps/2x2x3/README.md (how it is made, all tests), apps/2x2x3/PLAN.md ("The photos"), tools/2x2x3/PLAN.md (the lines; line 22 has all numbers of 1.2).
Talks: white-yellow-276 (me `app`, QA `qa`; last app:15), white-white-324 (me `app-2x2x3`).
test/qa.py and test/comments.cjs are the QA's: never change them. A new version needs its commit in BEFORE of qa.py while app.js is the same: tell the QA. By hand: node test/update.cjs ed36f387a.

Open, for a later version:
- #311, plan line 22: uneven 1 is 43 of 48 on unseen cubes, the goal is 44; all else is met, none read wrong. Ask there: 740 747 796 803 824, all strong shine, error 'fit'. The QA got the numbers; the comment for the issue is in the manager's queue.
- A photo of another cube isn't noticed in 4 of 1,537 mixed sets (5 colder, 40 uneven 2, 302 uneven 2, 718 brighter), the same 4 in 1.1.
- apps/shared/rolled.js in place of our own rolledAgain in src/app.js (#312). Ours works.
Waits for Boaz: voice #308, photos of his cube and the real look #309, free play #279, his look at the Hebrew words (חלק אמצעי, השכבה האמצעית, זוג, מתאים).

What 1.2 repaired (src/assemble.js): a square burnt to 255,255,255 is no witness (BURNT 3); a rival is another cube, not the same one read in another way; together() keeps the two best cubes for each placing (so 341 brighter asks, it was read wrong); readings() sorts again after each photo got its own light. UNSURE 8, HARD 110, RIVAL 20 did not move: a limit isn't moved to reach a number.

The photos: made-up, not in git, gone with this container. Again: pip install --target DIR/site-packages bpy (that folder name, or the Stop hook lists thousands of files), then PYTHONPATH=DIR/site-packages python3 apps/2x2x3/test/make_photos.py OUT 0 20 (14 s a cube, it uses all 4 cores, so nothing beside it; every 7th from 5 has strong shine).
Seen already: 0-30, 33 to 82, 89 96 103 104 105 110 to 152, 201-215, 222 to 278, 301-328, 334 to 467, 502 to 635, 701-728, 733 to 866 (every 7th where "to"). Unseen: from 901.
How to measure: photo_rules.py keeps the colours (432 sets: 5 minutes), photo_rules.mjs judges 675 sets in 13 s, photo_truth.mjs says why, photo_squares.mjs which squares, photo_mixed.mjs a strange photo in every set. photo_rules.mjs doesn't look at `sure`: "5 very far" is WRONG there, but the page asks for the corners. To compare with an old version: git show COMMIT:.../assemble.js > src/assemble_old.js, give photo_mixed.mjs its whole path, delete it after; not from HEAD if you commit meanwhile.
An unseen set counts once, with the code frozen; a cube that led to a repair is seen.
Tried, didn't work: taking white light OFF a square (put it ON the known colour); more starting lights; one global light for all squares.

Tests: qa.py takes 15 minutes. live.cjs: a 502 comes while GitHub publishes; run it again. scratch-scripts-check.py by hand waits for stdin: add < /dev/null.
