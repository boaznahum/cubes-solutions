Saved 2026-12-28 19:04 UTC, commit 3b641c08

# Memory of 2x2-app (2026-12-28, 19:05 UTC, at the shutdown of all sessions, Boaz's order)

## In work: 1.16, parity needs no new sequence (#167, #197). Built, tested, NOT live
- **Commit `477b9ccb`** on `claude/role-2x2-app`: app and guide together (the guide's `880ae399` is in it, approved). The QA has said yes to its content (18:18 UTC). Later commits on the branch only merge main.
- **It waits for #140** (infra, shared drawing, `54be90b4`, takes app number 1.15): the QA says when that is on `main`; before that nobody pushes to `apps/`.
- **Next steps:** merge main; the next free version number (1.16, or higher if taken) in `src/version.js` and `src/notes.js`; short checks (`page.mjs`, `marks.py --check`, `model.py`, `app-version-check.py`, `script.mjs 200`, `comments.cjs 187 197 202`, and `flash.cjs`, because #140 changes the drawing); that commit to the QA; its yes; push to main; live look (`comments.cjs live 187 197`); then #167/#197: a short comment, and tell guide and video. Neither part may go live alone: `src/recipe.js` knows the guide's new words (`places: 'af67b921'`).
- **What it says** (`noNew`, `twice`, `alsoNext`, `nothingNew` in `src/guide.js`, on the page of the parity moves, beginner only): "Parity needs no new sequence." / "Do the three-corner cycle, then U2, then the same cycle again, and U' at the end." / "You use the same cycle next, when none of the three is in its place." / "And if you know our 3x3 guide, you know it already. So there is nothing new to memorize." The first two are two sentences, because one was too long for its box at 320 px.
- **Tests on 477b9ccb, all good:** 15 issue checks, guiding 1 and 2, pace, Next, fast, small phones, real clips. Not run: whole `qa.py` (guiding part 3, photos, by hand).

## Boaz's words in this chat, 2026-12-28 (they stand in the talk too)
- "only one fit is same as parity !!!!": parity is one case, never shown as two. There are two algorithms: Boaz's own (cycle, U2, cycle, U'; Drive "2x2 corner swap my method") for beginners, Rubik's (Mini guide, page 25; Drive "2x2 swap two corners") for Advanced. The moves stay.
- "more important !!! Why it is simpler [...] explain both in app guide and video [...] one knows to solve 3x3 need no new algorithm to memorize"
- "Not only from 3x3 but also be used in next .. I'm waiting"
- **Open question to Boaz, asked in this chat, not answered:** does "used in next" mean the next step of the 2x2 (2d; so it is built) or bigger cubes later? "The step": write "step, go" in talk blue-blue-773 for the video. Bigger cubes: write Boaz's words there; then that one sentence changes in guide, app (two new clips) and film. `hw` makes the film of part 3 (`6ccf16f8`) and puts nothing in Drive before the answer.

## Later, the QA has said yes
- The two ready cubes get other names: "Parity" and "Parity, then three corners go round" (`cubes.json`, `build/bank.mjs`, `src/words.js`, the test of #187 in `comments.cjs`). In a version after 1.16.

## Live: 1.14 (`c7eb1bfc`)
- **1.14** the named outline flashes in Hebrew too (#202): `namedIn` looks at the English sentence, words are translated only when shown. `test/flash.cjs`: both languages, voice on and off, Pause. Line in #202 is up to date.
- "Choose a cube" keeps its Back below: Boaz said no to a change (#204).
- **1.13** the outline that a sentence names flashes (#202): "highlighted in pink" or "in cyan" does it (`src/app.js`, `flash()` in `src/draw.js`). #202 in `comments.cjs` runs alone, because beside the others this machine draws only one picture a second.
- **1.12** Back at the top of "My cubes", beside the heading (#204).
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

## Waits for Boaz
- Boaz's look at #202 (1.14) and #204 (1.12), and at the older issues with `live-check`.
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
- **For a small change of sentences:** `bash tools/2x2/app_test/after_words.sh OUTDIR`, about 8 minutes, in the background; then `real_voice.cjs 1 8`.
- `voice_listen.py` needs `pip install pocketsphinx`; it misses "D.", "R.", "U.", "B2." (old clips, not a fault). A clip near a limit can turn red when others are added: `voice_level.py FILE` or a new take.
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

## The state of this session
- Background: only `role.sh listen` (ends after 110 quiet minutes: start it again). No scheduled tasks. Nothing needed is only in the container.
- Talks: blue-blue-773 (cube), white-white-324 (hw). Session ids: `bash tools/role.sh list 2x2`. Don't write to the manager.
