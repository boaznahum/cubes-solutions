# The app for all steps: the plan

Boaz, 2026-12-25: "I want the application for all steps", first priority, first a plan. The issues: label `bandaged-app` on GitHub.

## Does it fit in a web page? Yes

It stays as it is today: everything in the browser, no server, no AI, the photos never leave the phone.

- **The guide is enough.** A program that uses only the guide's sequences solves full scrambles, none stuck.
- **Six photos are enough,** also of a full scramble, in any order and any way round: in 100 of 100 cubes only one cube fits (`tools/bandaged-5x5/whole_app_numbers.py`). `src/assemble.js` puts any cube together already, not only one with the yellow layer done.
- **It is long:** about 480 turns.

| Step | Turns, mean | In the app |
|---|---|---|
| 1. Yellow layer | 48 | new; the solution of the 3x3 app (cross, corners), every letter with w, yellow instead of white |
| 2. Long tiles up | 22 | done |
| 3. Long tiles home | 13 | new: 4 swaps, and two swaps at once |
| 4. Yellow centres | 56 | new: 7 cases (4 to remember, 3 with the front turned first) |
| 5. Finish the 3x3 | 108 | new; the solution of the 3x3 app (middle layer to the last corners), every letter with w, the cube turned over |
| 6a. Side edges | 30 | new: 2 cases |
| 6b. White edges | 57 | new: 8 cases, 4 with a set-up, parity |
| 6c. Last centres | 150 | new: 5 cases, repeated many times |

## What is hard

1. **The photos must be right to the last square.** For steps 1 to 3 the corners, edge middles and long tiles are enough. From step 4 on every small square counts, and one wrong colour leads to a wrong move much later. So:
   - "Is this your cube?" shows the squares that are not sure, and a tap puts a colour right (issue 16 becomes part of this).
   - At the start of each step: "Does your cube look like this?", and new photos if not. A mistake is found after one step, not after 400 turns.
2. **It must not be boring.** 6c is one idea about 18 times. The first time each move has its own Next; when a case comes again, its moves flow and the app waits at the end, as in the 3x3 app.
3. **Steps 4, 6b, its parity and 6c were never tried on Boaz's own cube,** only in the computer (`TEST-RESULTS.md`). The app is how he tries them.
4. **The reader may stop.** The cube is kept at its step; that works already.

## How it is built

- **One solution, one place.** Files like `src/engine.js` (step 2) and `src/engine34.js` (steps 3 and 4): they get the cases from the guide's page and what a reader sees, never a cube, so they can't search or cheat. The app and the stress test use the same file.
- **Cases** come from the guide's page itself (its `data-alg` marks, `algs.json` for where the piece is), so a change in the guide is followed. Steps 1 and 5 read the 3x3 guide's page, with Boaz's simple rules for step by step: one swap, one corner cycle.
- **The app finds the step to start with:** the first one whose goal isn't reached. A scrambled cube starts at 1, a cube with the yellow layer done at 2, as today.
- **The same look:** step by step and advanced, orange for the piece, cyan for its place, all squares in their real colours, so that the reader can compare, "I'm lost", ready cubes for each step.
- **The same address** until all is there. Then `apps/bandaged-5x5/`, and the old address leads to it.

## The order: each stage goes on the site when it is ready

| Stage | What | Why now |
|---|---|---|
| A (live) | Steps 3 and 4 | they follow step 2; the yellow side is finished |
| B (live) | Step 5 | the solution exists in the 3x3 app; the cube turned over is new |
| C (live) | Steps 6a, 6b, 6c | from here on the app solves the cube to the end |
| D (live) | Step 1, and the start from a full scramble | the 3x3 app's solution again; the photos of a full scramble need the most testing |

In each stage: the solution and its stress test, then the guiding with subtitles, Boaz tries it on the site, then the recorded voice in English. Hebrew after the English words are final. The watcher runs the big tests (1000 cubes and more).

**After it:** the arrows (issue 14), stickers in wrong places (15), light (19).
