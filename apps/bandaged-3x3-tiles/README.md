# Bicube (bandaged) 3x3: the app

Under construction (#247 to #249). The common page for all apps: [`how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md`](../../how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md).

- **Everything about the cube comes from the guide** when the page opens: `cube.json` and `look.json` in `guides/bandaged-3x3-tiles/`. The method is in `src/engine.js`: the three steps of the page since 0.4, and Jaap Scherphuis's way as Advanced; its tables are those of `model.py`, and `test/same_solution.py` compares them and plays all shapes and exchanges there. The sentences are in `src/guide.js`, in the page's words; `words.json` is not read any more.
- **A letter is a place:** after step 1 the drawn cube is really turned (`y' x'`), so U is orange from then on, also in the engine.
- **Beginner or Advanced** at any moment: the pages up to here stay, the rest comes from the other way (`pagesOf` in `src/parts.js`). A cube kept by a version before 0.22 begins at its first page (`METHOD`).
- **A page plays by itself** (0.5): a sentence, its outline flashes, the arrow of the first turn, the turns. The buttons, Auto and the speeds are those of all apps (`../shared/bar.js`, `auto.js`). The voice (#251): `build/sentences.mjs` knows every sentence, `build/voice_list.mjs` the files, `voice/` and `voice/he/` have them; a changed word needs a new clip: `voice.on` is false, and a sentence waits as long as it takes to read it.
- **The Tutorial** (0.6): five lessons in `src/lesson.js`, played on the page of the guiding, and buttons to ready cubes. A link to one page: `#learn=moves&step=Up` (U'), `#learn=loop&step=loop1`. Each sentence has its own outlines and its own pieces in colour.
- **The light blue outline** (#280) is a place: `src/slot.js` says with which turns it goes; `test/places.mjs`: after the last turn the piece stands in it. To look at it: `tools/bandaged-3x3-tiles/outline_shots.cjs`.
- **Its words are the guide's** (#282): `test/words.mjs` compares names, places, sequences and sentences with the guide's page. The guide changed: run it, and look at the sentences that it names.
- **The introduction** (#230): a new cube that begins with step 1 gets the lesson "The puzzle" first; "Skip intro" or its end leads to step 1 (`introduce()` in `src/app.js`). Step 2 says "2 of 4 home" (#281, `homes()` in `src/guide.js`).
- **A click for each turn of a layer** (#274, `../shared/click.js`), none for the whole cube; its switch is in Settings. **Icons at the top** (#275, `../shared/top.js`): I'm lost, Start again, Back, Home, Settings.
- **Only the hidden faces that matter** (#258, #268): `src/view.js`; all three in step 1 and where the reader compares, later only what shows the corner and its place, none on the solved cube. The cube is as large as the buttons allow, and it grows and shrinks softly (#271: `look()` and `film()` in `src/draw.js`, as in the 3x3 app).
- **Arrows before the moves** (#265, #259, #260): with "Goal" one from the corner to its place (`goes()` in `src/arrows.js`, `flight()` in `src/guide.js`), with "What to do" the first turn; a turn of the whole cube has an axis and a ring (`../shared/solid.js`). All of them on one sheet: `tools/bandaged-3x3-tiles/arrow_shots.cjs`.
- **Small signs on the corners** (#266), in steps 2 and 3: `signs()` in `src/guide.js`; a cross: not home yet, a tick: it came home on this page, a lock: finished. None on a grey corner or in step 1. While a row is played they ride with their corner (#276: `riding()` in `src/draw.js`, `carried()` in `src/guide.js`). The gear in the menu turns them off (#272).
- **A lesson beside the cube** (#267): `helpOn()` in `src/app.js` says which one; the way out and back is `../shared/tutorial.js`; `test/help.cjs`.
- **A link from the guide** (#219): `#ready=ygr-ubl&step=2.1` opens this ready cube where step 2.1 begins; `src/link.js`, the ids are in `cubes.json`.
- **Reading photos:** not square by square. `src/real.js` knows all 1,108,800 cubes and finds the one nearest to the six photos. No two look alike (`test/all_cubes.mjs`), so there is no page "Which one is your cube?".
- **Ready cubes:** `cubes.json`, one for each case of the method. `node build/bank.mjs` makes it again.

| Test | What |
|---|---|
| `python3 test/qa.py` | all of these at once, and one test for each issue |
| `test/same_as_guide.py`, `test/same_solution.py` | the cube, its blocked turns and the solution, against `model.py` |
| `node test/texts.cjs` | every sentence on six screens, both languages: does it fit? 12 seconds |
| `node test/guiding.cjs [OUT]` | the row of buttons, Auto, speeds, "I'm lost", a reload in the middle, links; `ONLY=3`: one part. 80 seconds |
| `node test/lessons.mjs` | the lessons: every turn possible, every place as the sentence says. 1 second |
| `node test/lessons.cjs [OUT]` | the Tutorial in a browser: every button, every lesson to its end, room for every sentence. 40 seconds |
| `node test/kept.mjs` | what a step has finished is never grey later: 60 cubes, both ways. 1 second |
| `python3 test/same_face.py` | "the same face" is said for a face taken twice, never for six different ones, also under a lamp. 1 minute |
| `test/photos.py`, `test/read_squares.mjs`, `test/wrong_photos.mjs` (parts 0 to 3) | real photos, made-up ones, photos that don't fit |
| `test/mend.mjs`, `test/scramble.mjs`, `test/all_cubes.mjs` | a square put right, scrambles, no two cubes alike |
| `NODE_PATH=$(npm root -g) node test/pages.cjs [OUT] [WIDTH]` | the whole app in a browser, five sizes, both languages |
