Saved 2027-01-02 09:55 UTC, commit 0e8f8892d

# 2x2x3-app, memory (2027-01-02, shut down)
State: the app is LIVE, version 1.1 (616e573fe). Nothing in work, nothing of this role is missing on main.
Read: apps/2x2x3/README.md (how it is made, all tests), apps/2x2x3/PLAN.md (the choices; "The photos"), tools/2x2x3/PLAN.md (the lines).
Talks: white-yellow-276 (me `app`, QA `qa`; last app:12), white-white-324 (me `app-2x2x3`).
test/qa.py and test/comments.cjs are the QA's: never change them.

Open, for a later version:
- #311, plan line 22: "brighter" is 21 of 24 on unseen cubes (goal 90 of 100); all else is met. UNSURE stays 8, HARD 110, RIVAL 20 (src/assemble.js). A limit isn't moved to reach a number.
- apps/shared/rolled.js in place of our own rolledAgain in src/app.js (#312). Ours works.
Waits for Boaz: voice #308, photos of his cube and the real look #309, free play #279, his look at the Hebrew words (חלק אמצעי, השכבה האמצעית, זוג, מתאים).

The photos: made-up, not in git, gone with this container. Again: pip install --target DIR bpy, then PYTHONPATH=DIR python3 apps/2x2x3/test/make_photos.py OUT 0 20 (13 s a cube; the number makes the cube, every 7th from 5 has strong shine).
Seen already: 0-30, 33 40 47 54 61 68 75 82, 89 96 103 104 105 110 117 124 131 138 145 152. Measured once, kept aside, also used up now: 201-215, 222 to 278 every 7th. Unseen: from 301.
How to try a rule in seconds: tools/2x2x3/photo_rules.py keeps the colours, photo_rules.mjs judges, photo_truth.mjs says why, photo_mixed.mjs puts a strange photo in every set.
Tried, didn't work: taking white light OFF a square (wrong where a channel is full; put it ON the known colour); more starting lights (4 or 12: the same). Judging all squares by one global light: orange becomes red in a dark photo.
Cube 12 (the strongest shine) asks more than in 1.0. Cubes that ask in ordinary light: ASKS in test/photos.py.

Tests: turned.cjs takes 75 s. update.cjs needs a COMMIT (ed36f387a = 1.0) while app.js is the same. live.cjs: a 502 comes while GitHub publishes; run it again.
