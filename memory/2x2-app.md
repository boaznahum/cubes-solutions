Saved 2026-12-28 10:04 UTC, commit 068abd09

# Memory of 2x2-app (2026-12-28, 10:10 UTC, at the shutdown)

## Live: 1.13 (`39b22321`)
- **1.13** the outline that a sentence names flashes (#202): "highlighted in pink" or "in cyan" in the English words does it (`namedIn`, `FLASHES` in `src/app.js`, `flash()` in `src/draw.js`). Hebrew off until Boaz says so. `test/flash.cjs`; #202 in `comments.cjs` runs alone, because beside the others this machine draws only one picture a second.
- **1.12** Back at the top of "My cubes", beside the heading (#204). "Choose a cube" keeps its Back below: the QA has asked whether it moves too.
- **1.11** the outline is pink (#156), from infra.
- **1.10** By hand, a side may be held any way round, in any order (#203): `cubes()` in `src/hand.js` gives the six sides to `exactly()` in `src/assemble.js`. About 1 cube in 10 fits in more than one way, also when held as in the picture: the app asks, with a side as entered in place of the photo. While squares are missing: only a colour too often is a fault. No cube fits: `nearest()` names the fewest wrong squares.
- The clone of a new session is shallow, and a merge of main then shows false conflicts: `git fetch --shallow-since=2026-12-26 origin main claude/role-2x2-app` first.
- `qa.py`, last whole run (`9c3fd578`): 37 of 39. Red: #202 beside the others (since then it runs alone, and all 15 issue checks are good), and the 3x3 cell for #202 on the common page, not ours: the QA said leave it.
- `hand.cjs`: PART=1, 2, 3 at the same time. A page that doesn't load: `tools/2x2/app_test/page_errors.cjs`.
- **1.8** Step 2 after Boaz's way (#197): one corner to its place (the least turn of `U`, then the least turn of the cube), held at the front right; count the other three: none: the cycle, once or twice; only one: parity, then count again. No turn of the whole cube after the hold. Went live together with the guide. Advanced is as before.
- **1.9** "We look at the others like that too." in place of "... all four ..., and count".
- **1.4** two swapped corners are called parity (#187); a louder English voice.
- **1.5** enter the cube by hand, colour by colour (#189, `src/hand.js`, `apps/shared/byhand.js`).
- **1.6** photos of a cube without black edges (#174, `src/plain.js`); pictures and photos come back when the phone has emptied the canvases (#196).
- **1.7** those photos about four times faster; a colour put right on "Is this your cube?" stays after Back and a reload, and Undo takes it back (#189).

## In work
- Nothing. The QA (#197, #198) has the labels. The Guide's names: `places`, `places-parity` (both at UFR), `places-swap`.

## Waits for Boaz
- His look at #202 (1.13) and #204 (1.12), and at the older issues with `live-check`.
- "Choose a cube": does its Back move to the top too, as in "My cubes"? The QA asks. Yes: a small change in `index.html`, and the check of #204.
- Nobody has listened to the 8 new English clips of 1.13; the speech recogniser hears them all right.
- A try with six new photos of the real cube on a real phone. #174, #187, #189 are on `live-check`. What comes out of it is this role's work.
- Nobody has heard the ten new Hebrew clips of 1.8 and 1.9. Hebrew clips made again: highest peak under -1 dB then (one is at 0.03 dB). Nobody asks Boaz to listen to Hebrew.

## After an answer of Boaz
- **The English videos (#167):** a yes to making them again is the Video's work; nothing in the app changes. Another wish for Step 2: first the Guide's page and names, then the app, both in one push.
- **The try on a real phone (#174):** all good: nothing to do, only Boaz closes the issue. Something not read: ask through the QA for the six photos, put them as a new set in `test/sets` with their answer, then change the reader (next part says what a change must keep).
- **A Hebrew clip sounds wrong:** a word gets its points in `ONLY` in `src/he.js`, or a new take: delete the clip, `voice_he_clips.py`, `voice_check.py`.

## The two photo readers (`src/photos.js`)
- First the shared reader of black lines (`apps/shared/net.js`). Not sure? Then `src/plain.js`: small dark spots may be the hole in the middle; round each a square in all sizes and turns; the best ones are moved until they fit.
- Was a photo of this cube surely found by `plain.js` and not by the lines? Then the next ones are tried that way first.
- Sure means: the hole > .85 always (half-turned layers reach .66 when the rest fits), and either all else perfect, or the cross between the pieces seen.
- **A change must keep:** nothing wrong; not one set less right than below; the order of the photos doesn't matter (`photos.py DIR order`); half-turned layers refused; the real photos right (`photos.py sets`, `plain_numbers.py`: 167 of 168, 0 of 24).
- **Sets right / asked:** no black edges, cubes 0 to 14: light 88/2, uneven 39/6, shapes 90/15, mixed 14 noticed + 1 true cube. White table, 0 to 9: 60/0, 29/1, 60/10, mixed 10. Black edges, 0 to 14: 74/16, 33/12, 90/15, mixed 15.
- "Right" can still mean that the reader must show corners first: the last line of `photos.py` gives both numbers.
- **Seconds** for the six real photos, live: 2.5; 6.2 four times slower (1.6: 5.8 and 23.4). `photo_time.cjs live`.

## Tests
- `NODE_PATH=$(npm root -g) python3 test/qa.py`: 39 tests, 10 to 15 minutes, in a worktree of its own, in the background. `qa.py live` only when the site shows the new version; for a small version the QA wants only the live files, Step 2 and #177 (Boaz is short of tokens).
- "Next, tapped twice" and "faster" depend on time: nothing else heavy beside them; when wrong, alone again. "guiding, part 3" takes about 5 minutes.
- **A new clip: `build/voice_check.py` before the commit goes to the QA** (1.9: spoken too fast). `voice_level.py` wants bare file names.
- **Ready cubes are known by number in many tests** (`ready(p, n)`, `nth(n)`, `for (const k of [7, 8, 9])` in `browser.cjs`). There are ten; a new one in the middle moves all numbers after it.
- #177 was red once in a live run, a page error without its text; good in every run since. The test prints the error now: if it comes again, send the text to the QA.
- The whole photo table: 25 to 45 minutes, not beside `qa.py`.

## Page and app
- The cases come from the guide's page when the app opens (`src/page.js`, `data-case` marks from `tools/2x2/marks.py`). The words of the steps are known to `src/recipe.js`: when the Guide changes them, `test/page.mjs` fails and the app says "The guide has changed". Then page and app go live in one push.

## Only in the container, and how to make it again
- Drawn photos: `make_photos.py DIR 0 14`, about 2 minutes a cube; `DIR 0 9 white` for the white table.
- With black edges: the same command on commit `203a0101`, before the cube got the look of the real one.

## Tried, and no good
- Hole > .5 as the limit: 6 of 24 half-turned photos were accepted.
- Asking always for the cross: strong light burns the lines away, 34 of 90 sets needed corners; now 21.
- Workers for the photos: not needed, clumsy arithmetic was the reason.
- "By hand" beside "My cubes": Boaz's rule #39 to #41, all ways in one row.

## Learned
- Read the talk and fetch right before each push. Push to `main` only the plain way, from the main folder, after the QA's yes to that commit.
- Is a text on the first screen changed? Read the row "All ways to start a cube" on the common page first.
- After every page that can change the cube, try Back and a reload.
