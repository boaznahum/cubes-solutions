# Bandaged 5x5: guided

A web page: six photos of the cube in, then it guides through the steps of the guide, 1 to 6, from wherever the cube is, to the solved cube, with pictures, voice and subtitles. All of it runs in the browser: no server, no AI, the photos never leave the phone. How and why: `PLAN.md`. The plan for all steps of the guide: `PLAN-ALL-STEPS.md`.

| File | What it does |
| --- | --- |
| `src/engine.js` | **the solution**: the guide's recipe and nothing else. The app and the stress test both use it |
| `src/engine1.js` | **the solution of step 1**: the beginner 3x3 guide's cross and corners, yellow for white, every letter with a w |
| `src/guide1.js`, `src/he1.js` | step 1 for the reader, and its Hebrew. The cross turn by turn, each with its reason |
| `src/engine34.js` | **the solution of steps 3 and 4**, in the same way: it sees only colours, never a cube |
| `src/engine5.js` | **the solution of step 5**: the beginner 3x3 guide from its middle layer on, every letter with a w |
| `src/engine6.js` | **the solution of step 6** (6a, 6b with its parity, 6c), from the page's cases and `algs.json` |
| `src/page.js` | reads the cases from the guide's page itself, so a changed case is followed at once |
| `src/recipe.js` | the mark of the recipe's words; if they change, the check fails until someone has looked at `engine.js` |
| `src/cube.js` | the cube on the screen: turns, blocked turns, where the long tiles lie |
| `src/photos.js`, `src/assemble.js`, and [`apps/shared/`](../shared/README.md) | one photo -> one face (this cube's numbers for the shared reader); six faces, any order and any way round -> one cube. No light alone gives a real cube, because a lamp shines on some stickers (#139)? Then the nearest real cube, if the photos hardly need bending for it and no other cube is as near |
| `src/hand.js`, `src/hehand.js`, and [`apps/shared/byhand.js`](../shared/README.md) | "By hand" (#188): the six sides, held yellow first; where the long tiles lie, **from the colours alone** (each begins at a piece with yellow and leads away from its yellow square); **a side may be held any way round** (#203, "the same logic as taking from images"): while squares are missing only a colour that is there too often is a fault; all there: `cubes()` finds how each side was held, and "Which one is your cube?" asks when more than one cube fits; none fits: `check()` turns the sides as they fit best and says what is still wrong. So nothing is sure of a long tile before the end, and each square gets its own tap; its Hebrew. Pictures: `node test/hand_shots.cjs OUTDIR [he] [320x568]` |
| `src/guide.js` | the steps and every sentence, for "Step by step" and "Advanced" |
| `src/guide34.js` | the same for steps 3 and 4. A case is explained move by move the first time, then its moves flow |
| `src/render.js` | the realistic cube, drawn live with WebGL: measures and colours as in the realistic pictures of the guide; `draw.js` calls it (pictures: `node test/drawn_shots.cjs OUT.png`) |
| `src/plain.js` | the same cube, flat: only for a phone without WebGL (picture: `node test/drawn_shots.cjs OUT.png plain`) |
| `src/guide5.js`, `src/he5.js` | step 5, and its Hebrew. `pale`: the squares that don't matter now are drawn pale (`isPale`, used by `draw.js`); the long tiles and the yellow side are finished then and keep their colours (#232) |
| `src/guide6.js`, `src/he6.js` | step 6, and its Hebrew; `pale6`: the pale squares of 6a and 6b |
| `src/mine.js` | "My cubes": what is kept in the browser. Every cube from photos or with a name stays in the list; of the other ready ones the last five |
| `src/words.js`, `src/he.js` | the language: the code has its texts in English, and `he.js` has the Hebrew of each. The button עברית / English changes it, also while solving, and the choice is kept. On the first screen it is a word, while solving עב / EN beside the speaker. `?lang=he` opens the page in Hebrew at once |
| `src/notes.js` | what the menu says (`apps/shared/menu.js`): one line for each version, and "about" |
| `src/apart.js` | step 4, "Elsewhere on the front": the guide's short row apart: the setup, the case, the undo (#63) |
| `src/scramble.js` | "Scramble a cube": moves for a solved cube that its long tiles let through (#76) |
| `src/slot.js` | the cyan outline: stays from the explanation to the end of the row, and travels with the turns that take its place (#75) |
| `src/arrows.js` | the purple arrows before a turn (#14). Every row of moves has one: it shows where the piece goes, or which layer begins (#265). All moves of a row are on one page, after its words and arrows (#259) |
| `src/draw.js`, `src/voice.js`, `src/app.js` | the drawing, the voice, the page |
| `src/link.js` | a link into the app (#219): `#ready=c23&step=4.2&way=advanced` opens the ready cube c23 at Step 4, its second case; also `6b`, `5.middle.2`. An id in `cubes.json` never changes; `node test/link.mjs list` shows every address |
| `src/lesson.js`, `src/helesson.js` | the Tutorial (#230, #250): seven lessons and the goals of the six steps, played on the guiding's own page; the introduction of a new scrambled cube; the lesson that a button beside the cube opens during Steps 1, 2, 5 and 6b (#267). A link: `#learn=moves.R2`, or `#learn=moves&step=4`. Its page is [`apps/shared/tutorial.js`](../shared/tutorial.js). Pictures of all pages: `node test/lesson_look.cjs DIR [he]` |
| `src/view.js` | which hidden faces a page draws: only those that matter (#258, #268); and the largest cube that leaves the buttons free. A change of faces is a soft zoom (`look()` in `draw.js`, #271). Pictures: `node test/view_look.cjs DIR HASH` |
| `src/signs.js` | the tick, the cross and the lock on the pieces (#266); they travel with the piece (#276). The switch for them, and the click of a turn (#274), are in Settings (#272), from `apps/shared/` |
| `src/moves.js` | the list "Moves" (#257): which letters stand in it, and the small picture of each. `node test/moves.mjs` compares them with the steps and the model |
| `cubes.json`, `src/bank.js` | the ready cubes to choose from (made by `build/bank.py`: add a cube there); the app solves them live |
| `voice/sentences.txt` | every sentence, for the recorded voice (made by `build/voice_list.mjs`). A sentence without a clip is only a subtitle, never the phone's own voice, so make the clips before an update. Clips that aren't used any more stay for one update. Hebrew: `voice/he/`, the same way (`node build/voice_list.mjs he`); the clips with `python3 ../beginner-3x3/build/voice_he_clips.py LIST OUTDIR` (LIST: `file\|spoken words`, the first and third column), then `python3 build/voice_speed.py he`. Only a few vowel points (`ONLY` in he.js) |

## The buttons of the guiding page

- One row: to the start of the step (again, or at the start: the step before), back, pause, **Next**, to the next step. All but Next are symbols; the name of each is there for a screen reader (`#pause span` has the word that a tap does now).
- **All times are in `src/pace.js`** (#96), with the names of the common page. The voice off: the text rolls in `#rolled` (`line()`, `roll()` in app.js), Next works at any moment, the reader chooses slow, normal or fast in one button, also with the voice (#212), below Auto, the play mode (#211): `../PLAY-MODE.md`, test `../shared/test/_auto.cjs`. Test: `test/pace.cjs`; pictures: `test/pace_look.cjs OUTDIR`.
- Steps 1 and 5 open with the 3x3 (#93): `open3()` in guide5.js; `flash` in a sentence: these outlines flash while it is said. Pictures: `node test/three_shots.cjs OUT.png`.
- Step 6b has two parts, as in the guide (#86): `place.half` 1 or 2, seen in the line at the top. Pictures: `node test/parts6_shots.cjs OUT.png`.
- **The outline that a sentence names flashes until the sentence is over** (#202): `namedIn()` in app.js finds it in the words ("highlighted in pink", "the cyan outline"), `glow()` in draw.js draws it. In Hebrew too: the app finds it in the English sentence, which it always has. Not with reduce motion, and it waits on Pause. No English sentence ends in a colour. Test: `test/named.cjs [live] [OUTDIR]`, about 7 minutes.
- `>>` (`#fast`) is always there, beside Next (#84). A tap, at any moment, stops the voice and runs to the start of the next sub-step, over as many screens as it takes: the turns are seen at three times the speed, the rest is there at once. Pause stops it. Where a sub-step begins says `starts()` in `src/guide.js`: every round (one edge, one corner, one case) is one, and so are the opening of a step (`opens`) and its ending (`ends`). To read them: `node test/substeps.mjs show 6`; in the browser: `node test/fast.cjs`.
- `test/buttons.cjs` makes pictures of them, of the first screen and of "My cubes".

## A reload

- **A reload goes on with the cube,** at the same step, and waits for Next. The address carries it after `#` (`cube=`), so it works also where the browser keeps nothing. That part of an address is not sent to the server. Opened again without it: the first screen, with "Go on with your last cube".
- **After a push** a browser may still hold old files (GitHub Pages: 10 minutes), and old and new ones together don't start: no button, so the cube looked forgotten. `index.html` first asks for the newest of each file, then starts the app. A new file in `src/` must be imported as `from './name.js'`, or the loader doesn't see it (`test/update.cjs` tells).
- "Which one is your cube?" comes before it when the photos fit more than one cube (`fits` in `src/assemble.js`): one face at a time, at most four pictures. The app never chooses.
- "Advanced" and "Step by step" in the middle of a case: if it has been turned already, the case is finished as it began, and the other way begins with the next one. The cube on the page is always the one in the hand.
- "Save" on "Is this your cube?" puts the cube in "My cubes" before it is started. A colour put right afterwards changes that cube, it doesn't make a second one.
- Kept in the browser (`src/mine.js`): `bandaged-step2`, the last cube, and `bandaged-step2-cubes`, the list of "My cubes". A change of what is stored must still open a cube of the version before.

## Tests

```
node test/words_of.mjs                    # the guides' words that the app follows: which changed?
node test/page.mjs                        # does the app still follow the guide?
node test/lost.mjs                        # "I'm lost": from every look it offers, the rest leads to the end
node test/ways.mjs                        # the way changed in the middle of a solve: what was played stays, and the rest starts from the same cube
NODE_PATH=$(npm root -g) node test/ways.cjs [live]                       # the same, as a reader does it, also after a reload
node test/hebrew.mjs                      # is there Hebrew for every text, and can every sentence be spoken?
node test/bank.mjs                        # the ready cubes: solved, and together they use every case
python3 test/cube_model.py                # the app's cube = the guide's model.py
python3 test/stress.py SEED N OUT.txt     # the solution on N random cubes; a referee checks after every case (big runs: the watcher)
python3 test/stress.py broken             # is that test strict? Spoiled pages must be caught
python3 test/stress1.py SEED N OUT.txt    # the same for step 1, from full scrambles, and `broken` too
python3 build/bank.py later SEED N 0 | node test/words1.mjs   # step 1: is every sentence true for the cube at that moment? `broken`: is that check strict?
python3 test/stress34.py SEED N OUT.txt   # the same for steps 3 and 4, and `broken` too
python3 test/stress5.py SEED N OUT.txt    # the same for step 5, and `broken` too
python3 test/stress6.py SEED N OUT.txt    # the same for step 6, and `broken` too
node test/words5.mjs 60                    # step 5: is every sentence true for the cube at that moment? `broken`: is that check strict?
node test/like3.mjs                       # step 5 is played as in the beginner 3x3 app: the same rows, outlines and arrows. After a change of step 5 here or of `guide.js` there
node test/lit_shots.cjs OUT.png [he] [small] [live]      # pictures of the opening of step 5
python3 test/photos.py DIR sets            # AFTER EVERY CHANGE of the photo reader: are all sets of photos still read, also in other light? (the sets: below)
python3 test/photos.py DIR or six photos  # the photo reader on made-up photos (DIR: from tools/bandaged-5x5/video/tap_page_photos.py), or what it reads in six photos
node test/stickers.mjs DIR/faces.json [N] # stickers in wrong places: what the page says, and is a good cube blamed? (faces.json: photos.py DIR sets writes it)
node test/squares.mjs DIR/faces.json [N]  # how often is one of the 150 squares wrong, in which light, and does the page notice?
node test/ways_round.mjs [N]              # six photos, each any way round: is the one real cube put together? Also how often the photos fit more than one cube
NODE_PATH=$(npm root -g) node test/browser.cjs [OUTDIR] [six photos]     # the whole page, phone size (PART=1..6: a part)
NODE_PATH=$(npm root -g) node test/hebrew.cjs [OUTDIR]                   # the page in Hebrew: right to left, no English left, the moves not turned round
NODE_PATH=$(npm root -g) node test/update.cjs [COMMIT]                   # after a push: a browser with the old files still starts, with the cube at the same step
NODE_PATH=$(npm root -g) node test/live.cjs [here] [OUTDIR]              # the page on the site, on four screens: opens, fits, survives quick taps and three reloads
NODE_PATH=$(npm root -g) node test/steps.cjs [live] [OUTDIR]             # every ready cube to its end, both ways; a reload and "I'm lost"; small screens. PART=1, 2, 3 for a part
NODE_PATH=$(npm root -g) node test/photo_sets.cjs DIR [live]             # the sets of photos through the whole page
NODE_PATH=$(npm root -g) node test/comments.cjs [live] [issues] [N ...]  # Boaz's comments (the GitHub issues): FIXED or OPEN, one test for each issue
NODE_PATH=$(npm root -g) python3 test/crude_fixes.py [N ...]             # can those tests say FIXED? On copies of the app with a crude fix
NODE_PATH=$(npm root -g) node test/sound.cjs [OUTDIR]                    # the speaker: off at once, the step goes on, the choice holds; the camera button on phones; who sees the language button
NODE_PATH=$(npm root -g) node test/mend.cjs [OUTDIR]                     # "Is this your cube?": a wrong square is put right with a tap, also from step 4; all 150 squares on the smallest phone
node test/hand_turned.mjs [N]              # by hand, each side held any way round (#203): no right cube refused
node test/hand.mjs [N] [show]             # entered by hand: no false alarm, the long tiles, every kind of mistake; show: every reason, in both languages
NODE_PATH=$(npm root -g) node test/hand.cjs [live]                       # the same on the page, as a reader does it
NODE_PATH=$(npm root -g) node test/picture_lost.cjs [live]               # the phone empties every canvas in the background: is each picture back, point for point (#196)?
NODE_PATH=$(npm root -g) node test/which.cjs [OUT.png]                   # "Which one is your cube?": the right cube starts, also with a square read wrong and with two such faces
NODE_PATH=$(npm root -g) node test/save_shots.cjs OUT.png                # pictures of "Save" on "Is this your cube?", English and Hebrew
NODE_PATH=$(npm root -g) node test/heights.cjs                            # the cube never moves: every title and sentence, on eight screens, in both languages
NODE_PATH=$(npm root -g) node test/mine.cjs [OUTDIR]                     # "My cubes": names, removing, the same cube twice, a colour put right, nothing kept, damaged data
NODE_PATH=$(npm root -g) node test/skip.cjs [OUTDIR]                     # the button straight to the next step, five screens; the line it stands on is never cut
NODE_PATH=$(npm root -g) node test/one_voice.cjs [OUTDIR]                # only the recorded voice: the list of clips late, slow, never there, or with holes
NODE_PATH=$(npm root -g) node test/list.cjs [OUTDIR]                     # seven screen sizes: the newest case is always seen above the buttons
NODE_PATH=$(npm root -g) node test/turning.cjs SHEET.png [CUBE] [CASE]    # a sheet of pictures: the pink outline while a case is turned (both counted from 0)
node test/light.mjs [six photos, raw]      # the same photos in other light: warm, cold, dark, bright
```

GitHub runs those that need no browser and no photos after every change of the guide or the app (`.github/workflows/bandaged-5x5-step2-app.yml`).

## QA: everything at once

```
python3 test/qa.py --photos DIR [--quick] [--done]
```

It says which version is on the site and if it is new since the last QA (`test/qa_last.json`; `--done` writes it), runs every test above (about 4 minutes), and looks at the site itself. `--quick`: only the site. How the issues work: `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`, section 1.

- **A new issue needs a test:** `NO TEST` says so, and `CHANGED` when its title changed. Add it to `TESTS` in `test/comments.cjs`, by its number, and a crude fix in `test/crude_fixes.py`: the test must say OPEN on the app of today and FIXED on that copy.
- `TO MARK`: fixed on the site: give it the label `live-check`. `NOT TRUE`: it has that label, or is closed, and it isn't fixed. `READ`: Boaz wrote last.
- **A new step of the guide:** its stress test goes in `STEPS` in `test/qa.py`. A test file that qa.py doesn't run is named: `NOT IN QA`.

## The sets of photos

After every change of the photo reader all sets must still be read: `python3 test/photos.py DIR sets`, about a minute.

| Folder | What | From |
|---|---|---|
| `DIR/drawn` | 11 made-up cubes | `python3 tools/bandaged-5x5/video/tap_page_photos.py DIR/drawn 12` (always the same ones) |
| `DIR/real/2026-12-22` | Boaz's cube | Drive, folder "Photos of the cube": `python3 test/real_set.py FOLDER DIR`. Never in git, never public |

A new set of his: add what each photo shows, read by eye, to `SETS` in `test/real_set.py`.

## When step 2 changes

- **A case, its outlines or moves:** nothing to do. New titles or moves: `node build/voice_list.mjs > voice/sentences.txt`, make the missing clips, `node build/voice_list.mjs index`. Then `python3 build/voice_speed.py` shows the clips that are spoken too fast.
- **A new or changed text:** its Hebrew in `src/he.js` (`test/hebrew.mjs` says what is missing), and its clip in both languages.
- **`test/bank.mjs` fails:** a ready cube is solved with other cases now. Look if its name still fits, and put the new cases in `build/bank.py`.
- **The recipe's words:** `test/page.mjs` fails and prints them. Change `src/engine.js` if needed, then `src/recipe.js`.

## When step 3 or 4 changes

- **A case's moves or condition:** nothing to do: the page gives the moves, `algs.json` where the piece is. If the two don't agree, the app stops after step 2 and says so, and `test/page.mjs` fails.
- **The recipe's words:** as for step 2, with `src/engine34.js`.

## When step 5 or the beginner 3x3 guide changes

- Step 5 sends the reader to the 3x3 guide, so the app reads both pages: the cases and moves come from `guides/beginner-3x3/index.html`, and every row of moves must stand in step 5 of the bandaged page too (`readFive` in `src/page.js`). If not, the app stops after step 4 and says so.
- **The words of either page:** `test/page.mjs` fails and prints them. Change `src/engine5.js` if needed, then `src/recipe.js`.
- **Step by step** has one sequence for the white cross, **Advanced** the two of the guide (`simple` in `src/page.js`).

## When step 6 changes

- **A case's moves or condition:** nothing to do, as for steps 3 and 4 (`readSix` in `src/page.js`). If the page and `algs.json` don't agree, the app stops after step 5 and says so.
- **The words of 6a, 6b or 6c:** `test/page.mjs` fails and prints them. Change `src/engine6.js` if needed, then `src/recipe.js`.
- In part 2 of 6b, `src/guide6.js` plays a case in three parts: three moves, the moves of a part 1 case, the three moves back. `test/page.mjs` checks that every case there is built like that.

To see the work: `build/words.mjs` prints the guiding of a cube as text, `test/look.cjs` makes pictures of its screens.

**After each change of `app.css`:** `python3 build/stamp.py`. It writes the number of the file into the page's link, so that a new page never gets the old looks. A new symbol in a button has its width, height and `currentColor` in the page itself, for the same reason.

`python3 build/preview.py OUTDIR` makes a copy that stands alone, for a private artifact.

To try it here: `python3 -m http.server` in the repository, then open `/apps/bandaged-5x5-step2/`.
