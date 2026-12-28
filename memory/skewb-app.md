Saved 2026-12-28 19:43 UTC, commit 8231228a

**State:** Skewb app 1.18 is live (`060f79d1`): the named outline flashes in Hebrew too (#202; Boaz: "Of course"). Before it 1.17 the flashing in English and "By hand" in the Skewb's words (#201), 1.16 Back at the top of "My Skewbs" (#204), 1.15 the pink outline (#156, by infra), 1.14 sides held any way round (#203). `qa.py live` was all right. Nothing is in work, nothing waits to be pushed, no scheduled tasks.

**Ended again on 2026-12-28,** on Boaz's word (through the manager and the QA). In that session, begun 19:14 UTC, nothing was built, tested or running. #147, #148 and #152 got a new comment: live in 1.18, the flag "Under construction" is gone.

**What waits:**
- **Push nothing under `apps/` to `main` until #140 is live** (infra's shared drawing, `54be90b4`); the QA says when the way is free (its message of 18:09 UTC). #140 changes the drawing of all apps, so the Skewb may need a new test after it.
- Boaz's review of #188, #196, #202, #204, and #146 to #152, #160, #163, #178, #183 (look at each issue: closed ones are done); only Boaz closes issues. #204, Back also in "Choose a cube": Boaz said no, nothing to build.

**The flashing (#202):** `namedIn` in `src/app.js` reads the English sentence; the page translates it only when it is shown. So a Hebrew sentence must name the same colour (ורוד, תכלת): `test/hebrew.mjs` checks it. `test/flash.cjs [en] [he] [=WORD]`: 160 s for one language, `=reduce` runs one case alone in about 80 s. Never looked at with the voice on; the shortest Hebrew clip, 1.95 s, has room for one whole flash.

**By hand:** `src/hand.js`; the centres move, so any side comes first. The turns from there to "Is this your Skewb?" are kept as `way` in `skewb-hand`, so that a changed square finds its way back. A Skewb that can't be is not turned to another hold (`held2`): without a white centre `holding()` fails.

**By hand, all squares there (#203):** `skewbs()` in `hand.js` gives them to `together()` of `assemble.js`. Rarely more than one fits, at most 8 seen (`R' L y side L R' side L y`): then "Which one is your Skewb?" in its own words (`NONE.enHand`, `heHand`).

**Not tested by anybody:** a real phone (camera, speed); how the Hebrew voice sounds: "סקיוב", "הפטיש", "הכוכב".

**How to push:** the QA approves one exact commit; merge the newest `main`, compare `apps/skewb` and `apps/shared` with the approved commit (a difference: tell the QA first), then `git push origin HEAD:main` as a command of its own, never forced. Then `qa.py live`, `tools/checks.sh`, your line in the issue.

**How to test:** `NODE_PATH=$(npm root -g) python3 test/qa.py` in `apps/skewb`, in the background, 8 to 10 minutes. "common page" can be WRONG because of cells of other apps. "The page after a jump" failed once for the QA under load and passed alone. All tests are in the README of the app.

**A changed sentence:** `bash tools/cube-infra/new_clips.sh skewb` makes the missing clips; delete the old ones, then `voice_check.py`, `voice_listen.py` (`pip install pocketsphinx`), `sentences_page.mjs`, `test/narrow.cjs 320 568` (too long for its box?). A few slow new clips move the usual speed, and old quick ones become WRONG: make the slow ones again.

**Never edit the app while `qa.py` runs:** it reads the files of the checkout. Build the next version in a `git worktree` in the scratch folder, commit it soon (the Stop hook wants it).

**A sentence of the voice sounds wrong:** Boaz sends its number from `tools/skewb/voice/SENTENCES.md`; then a new clip as in the README, `build/voice_check.py`, `build/voice_listen.py`. Don't change numbers, and no words on the screen without the QA.

**Photos:** `src/plastic.js` finds a stickerless face by its eight lines; the shared reader calls it through `noNet`. A face of one colour alone, or cut by the photo's edge, still asks for the four dots.

**The listener** ends by itself after 110 quiet minutes (exit 1): start it again. In `white-white-324` most messages are for `hw`, not for you.

**What misled:** the search for black lines finds 0 of 6 faces of the real Skewb. Coarser steps in `plastic.js` lost a hard photo. Tests that tap through pages open the page with the voice off: `open('', false)`. Without a graphics card one drawing takes about 0.1 s here. An outline that goes while another of its colour comes looks like a flash if only one of them is measured: take the brightest.
