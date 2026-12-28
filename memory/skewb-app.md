Saved 2026-12-28 09:15 UTC, commit 3c0002f1

**State:** Skewb app 1.17 is live (`3c0002f1`): the named outline flashes, new English sentences (#202), "By hand" in the Skewb's words (#201). Before it 1.16 Back at the top of "My Skewbs" (#204), 1.15 the pink outline (#156, by infra), 1.14 sides held any way round (#203). Nothing is in work, nothing waits to be pushed.

**What waits:** Boaz's review of #188, #196, #201, #202, #203, #204; only Boaz closes issues. #202: the 3x3's flashing is still a trial, so its look may change for all apps. Flashing in Hebrew is off until Boaz says so: `FLASHES` in `src/app.js`.

**By hand:** `src/hand.js`; the centres move, so any side comes first. The turns from there to "Is this your Skewb?" are kept as `way` in `skewb-hand`, so that a changed square finds its way back. A Skewb that can't be is not turned to another hold (`held2`): without a white centre `holding()` fails.

**By hand, all squares there (#203):** `skewbs()` in `hand.js` gives them to `together()` of `assemble.js`. Rarely more than one fits, at most 8 seen (`R' L y side L R' side L y`): then "Which one is your Skewb?" in its own words (`NONE.enHand`, `heHand`).

**Not tested by anybody:** a real phone (camera, speed); how the Hebrew voice sounds: "סקיוב", "הפטיש", "הכוכב".

**How to push:** the QA approves one exact commit on the newest `main`; compare it with your own (`git patch-id`), then `git push origin COMMIT:main` as a command of its own, never forced. Then `test/hand.cjs live`, `test/picture_lost.cjs live`, `test/live.cjs`, `test/comments.cjs N live`, `tools/checks.sh`.

**How to test:** `NODE_PATH=$(npm root -g) python3 test/qa.py` in `apps/skewb`, in the background, about 10 minutes. All tests are in the README of the app.

**A changed sentence:** `bash tools/cube-infra/new_clips.sh skewb` makes the missing clips; delete the old ones, then `voice_check.py`, `voice_listen.py` (`pip install pocketsphinx`), `sentences_page.mjs`, `test/narrow.cjs 320 568` (too long for its box?). A few slow new clips move the usual speed, and old quick ones become WRONG: make the slow ones again.

**Never edit the app while `qa.py` runs:** it reads the files of the checkout. Build the next version in a `git worktree` in the scratch folder, commit it soon (the Stop hook wants it).

**A sentence of the voice sounds wrong:** Boaz sends its number from `tools/skewb/voice/SENTENCES.md`; then a new clip as in the README, `build/voice_check.py`, `build/voice_listen.py`. Don't change numbers, and no words on the screen without the QA.

**Photos:** `src/plastic.js` finds a stickerless face by its eight lines; the shared reader calls it through `noNet`. A face of one colour alone, or cut by the photo's edge, still asks for the four dots.

**What misled:** the search for black lines finds 0 of 6 faces of the real Skewb. Coarser steps in `plastic.js` lost a hard photo. Tests that tap through pages open the page with the voice off: `open('', false)`. Without a graphics card one drawing takes about 0.1 s here.
