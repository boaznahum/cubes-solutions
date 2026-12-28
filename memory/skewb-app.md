Saved 2026-12-28 07:35 UTC, commit 7a9880dc

**State:** Skewb app 1.14 is live (`7a9880dc`): by hand, a side may be held any way round and the sides come in any order (#203, commented there). Before it 1.13 (#188, #196). Nothing is in work, nothing waits to be pushed.

**What waits:** Boaz's review, only Boaz closes issues. Infra builds #156, #180, #162, #201 in the shared code: take them when they are on `main` and the QA says so. With #201 the Skewb wants the title "Enter your Skewb" / "הזינו את הסקיוב" and no "squares".

**By hand:** `src/hand.js`; the centres move, so any side comes first. The turns from there to "Is this your Skewb?" are kept as `way` in `skewb-hand`, so that a changed square finds its way back. A Skewb that can't be is not turned to another hold (`held2`): without a white centre `holding()` fails.

**By hand, all squares there (#203):** `skewbs()` in `hand.js` gives them to `together()` of `assemble.js`. Rarely more than one fits, at most 8 seen (`R' L y side L R' side L y`): then "Which one is your Skewb?" in its own words (`NONE.enHand`, `heHand`). `qa.py` says WRONG twice only because #202 isn't built here (2026-12-28).

**Not tested by anybody:** a real phone (camera, speed); how the Hebrew voice sounds: "סקיוב", "הפטיש", "הכוכב".

**How to push:** the QA approves one exact commit on the newest `main`; compare it with your own (`git patch-id`), then `git push origin COMMIT:main` as a command of its own, never forced. Then `test/hand.cjs live`, `test/picture_lost.cjs live`, `test/live.cjs`, `test/comments.cjs N live`, `tools/checks.sh`.

**How to test:** `NODE_PATH=$(npm root -g) python3 test/qa.py` in `apps/skewb`, in the background, about 10 minutes. All tests are in the README of the app.

**A sentence of the voice sounds wrong:** Boaz sends its number from `tools/skewb/voice/SENTENCES.md`; then a new clip as in the README, `build/voice_check.py`, `build/voice_listen.py`. Don't change numbers, and no words on the screen without the QA.

**Photos:** `src/plastic.js` finds a stickerless face by its eight lines; the shared reader calls it through `noNet`. A face of one colour alone, or cut by the photo's edge, still asks for the four dots.

**What misled:** the search for black lines finds 0 of 6 faces of the real Skewb. Coarser steps in `plastic.js` lost a hard photo. Tests that tap through pages open the page with the voice off: `open('', false)`. Without a graphics card one drawing takes about 0.1 s here.
