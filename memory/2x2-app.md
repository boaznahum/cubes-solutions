Saved 2026-12-27 17:57 UTC, commit 7ce7cc7f

# Memory of 2x2-app (ready to shut down, 2026-12-27, about 18:00 UTC)

## Live: 1.7 (`0c82d604`), `qa.py live`: 38 good, all right
- **1.4** two swapped corners are called parity (#187); a louder English voice.
- **1.5** enter the cube by hand, colour by colour (#189, `src/hand.js`, `apps/shared/byhand.js`).
- **1.6** photos of a cube without black edges (#174, `src/plain.js`); pictures and photos come back when the phone has emptied the canvases (#196).
- **1.7** those photos about four times faster; a colour put right on "Is this your cube?" stays after Back and a reload, and Undo takes it back (#189).

## In work
- Nothing. No branch has anything that is not on `main`.

## Waits for Boaz
- A try with six new photos of the real cube on a real phone. #174, #187, #189 are on `live-check`. What comes out of it is this role's work.
- Hebrew clips made again: highest peak under -1 dB then (one is at 0.03 dB). Nobody asks Boaz to listen to Hebrew.

## The two photo readers (`src/photos.js`)
- First the shared reader of black lines (`apps/shared/net.js`). Not sure? Then `src/plain.js`: small dark spots may be the hole in the middle; round each a square in all sizes and turns; the best ones are moved until they fit.
- Was a photo of this cube surely found by `plain.js` and not by the lines? Then the next ones are tried that way first.
- Sure means: the hole > .85 always (half-turned layers reach .66 when the rest fits), and either all else perfect, or the cross between the pieces seen.
- **A change must keep:** nothing wrong; not one set less right than below; the order of the photos doesn't matter (`photos.py DIR order`); half-turned layers refused; the real photos right (`photos.py sets`, `plain_numbers.py`: 167 of 168, 0 of 24).
- **Sets right / asked:** no black edges, cubes 0 to 14: light 88/2, uneven 39/6, shapes 90/15, mixed 14 noticed + 1 true cube. White table, 0 to 9: 60/0, 29/1, 60/10, mixed 10. Black edges, 0 to 14: 74/16, 33/12, 90/15, mixed 15.
- "Right" can still mean that the reader must show corners first: the last line of `photos.py` gives both numbers.
- **Seconds** for the six real photos, live: 2.5; 6.2 four times slower (1.6: 5.8 and 23.4). `photo_time.cjs live`.

## Tests
- `NODE_PATH=$(npm root -g) python3 test/qa.py`: 10 to 15 minutes, in a worktree of its own, in the background. `qa.py live`: about 12, only when the site shows the new version.
- "Next, tapped twice" and "faster" depend on time: nothing else heavy beside them; when wrong, alone again.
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
