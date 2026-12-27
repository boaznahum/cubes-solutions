Saved 2026-12-27 14:21 UTC, commit 6841a3d5

**State:** Skewb app 1.12 is live and tested by the QA. Nothing is in work, nothing waits to be pushed. All of the app is on `main`; only on the branch of the role: old review pictures and a few helper scripts in `tools/skewb/`.

**What waits:** Boaz's review. #146 to #152, #160, #163, #178, #183 have `live-check`; only Boaz closes them. The comments come through the QA (role `skewb-qa`).

**Not tested by anybody:**
- a real phone (camera, speed)
- how the Hebrew voice sounds: "סקיוב", "הפטיש", "הכוכב". No Hebrew speech recogniser was reachable here. English: `build/voice_listen.py` heard all 97 clips right.

**How to push:** the QA approves one exact commit, on the newest `main`. Then `git push origin COMMIT:main` as a command of its own, never forced. Boaz typed in the session of the app, 2026-12-27: "You may always push to main after the QA has approved, without asking me. This is my standing yes for this whole session." It was for that session. Once the permission check refused such a push (1.10): not worked round, told the QA, Boaz allowed it. Then the live page: `test/live.cjs`, `test/real_page.cjs live`, `test/comments.cjs N live`.

**How to test:** `python3 test/qa.py` in `apps/skewb`, in the background, about 10 minutes, with `NODE_PATH=$(npm root -g)`. "common page" is often wrong through lines of other apps. All tests are in the README of the app.

**A sentence of the voice sounds wrong:** Boaz sends its number from `tools/skewb/voice/SENTENCES.md`; then a new clip as in the README, `build/voice_check.py`, `build/voice_listen.py`. Don't change numbers, and no words on the screen without the QA.

**Photos:** `src/plastic.js` finds a stickerless face by its eight lines; the shared reader calls it through `noNet`. Boaz's six photos of the scrambled Skewb: `tools/skewb/photos/scrambled-*.jpg`. A face of one colour alone, or cut by the photo's edge, still asks for the four dots.

**What didn't work, or misled:**
- The search for black lines found 0 of 6 faces of the real Skewb.
- Coarser steps in `plastic.js` were quicker but lost a hard photo; more starting points mended it.
- The voice is on for a new reader, and Next is off while it speaks. Tests that tap through pages open the page with the voice off: `open('', false)` in `test/site.cjs`.
- Without a graphics card one drawing takes about 0.1 s here: don't take that for a delay of the app.
