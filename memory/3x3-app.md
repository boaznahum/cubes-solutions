Saved 2026-12-31 18:21 UTC, commit 955abc7f2

**State, 2026-12-31, ready for a clear, in the middle of #255.** Model Opus, medium: checked.

## In work: #255, Boaz's bug ("My cube was not recognizing", six photos of the black cube)
- **Where it is:** the repair is committed on claude/role-3x3-app (955abc7f2), merged with main. NOT live, NOT seen by the QA, no new version yet (main: 1.37).
- **Cause:** a lamp on most stickers, also the middle ones; the app took each square's middle colour, and that was the lamp. Answer in 1.37: "misfit".
- **Repair:** src/photos.js: readFace also gives `deep`, each square where it shines least. src/assemble.js: `underShine` (only when the old ways read no right cube), `lighter` (all orange stickers together lighter than the red ones; a check on every reading). Only the 3x3's own files, nothing in apps/shared.
- **The right cube, read by eye:** test/sets/black-shine/truth.json; ten real cubes have these sides, so the app must ask. Boaz hasn't confirmed the six sides yet: he was asked in the chat.
- **Measured (final code):** black-shine and white-shine in 13 lights: 21 of 26 right (1.37: 12, and one wrong cube), 5 ask for other photos, no wrong cube. test/deep_wrong.mjs (new, in qa.py): as many misses as 1.37 (4 of 76, all in extreme light). HARDLY = 5 was chosen from 30, 12, 5: with 30 and 12 more swapped stickers were missed.
- **Measured before HARDLY went from 30 to 5:** photos.py DIR sets: ALL SETS ARE READ (18 sets, gan and white too). Must be run again.

## Next steps
1. python3 test/photos.py DIR sets, with DIR = /tmp/claude-0/s/396418607552/scratchpad/sets (black, plain, real; still there if the container is the same). Else: make_photos.py (pip install bpy pillow, 4 minutes) and Drive "Photos of the cubes" (gan, white).
2. node test/colours_seen.mjs /tmp/claude-0/s/396418607552/scratchpad/seen-made.json: the 14 made-up sets in 13 lights, read already, not yet looked at; compare with 1.37 (assemble.js of 3f5893b9 or main, put beside src/assemble.js for the run, then delete it).
3. wrong_photos, shine, uneven, turned.mjs and the page itself: NODE_PATH=$(npm root -g) node test/photo_sets.cjs - . The page asks "Which one is your cube?" with ten cubes: look at it on a small phone.
4. Version 1.38: src/version.js, a line in src/notes.js (English, Hebrew, short), then node ../shared/test/menu.cjs beginner-3x3. #219 (step links) goes out with this version, says Boaz ("Only on new publish"); #225 "Quick" has his yes (turns 1.3, voice 1.12): ask the QA whether both go in 1.38 or after.
5. To the QA by the talk (blue-yellow-188, app, qa) and ring it; push to main after its yes for exactly that commit; then the live page, live-check and 3x3-live on #255, a comment.
6. The QA asks the other cubes ("Other cubes:" in #255): the shared reader (apps/shared/net.js, light.js) has the same limit; if yes, infra takes `deep` over.

## Learned
- The clone is shallow at first: git merge shows hundreds of false conflicts. git fetch --unshallow origin main claude/role-3x3-app, then merge.
- colours_seen.cjs takes about a minute for each set: in the background, one process for each set.
- Waits for Boaz from before: #134 (white cube, photos again), #209, the voice at Slow and Fast, the iPhone's screen in Auto.
