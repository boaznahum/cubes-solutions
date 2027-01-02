# Beginner 3x3: guided

A web page: six photos of a 3x3 in (or one entered by hand, a scrambled or a ready cube), then it guides to the solved cube with a realistic drawn cube, voice and subtitles. All of it runs in the browser: no server, no AI, the photos never leave the phone. How and why: `PLAN.md`.

| File | What it does |
| --- | --- |
| `src/engine.js` | **the solution**: the guide's six steps and nothing else. The app and the stress test both use it. It gets no cube that it can turn |
| `src/page.js` | reads the 32 cases from the guide's page itself (its `data-case` marks, put there by `tools/beginner-3x3/marks.py`), so changed moves are followed at once |
| `src/simple.js` | the beginner mode, one sequence for one job: nothing is turned on the back in the white cross (the whole cube turns first); white corners are taken down only at the front right; the yellow cross has one sequence, that of the L, for the dot, the line and the L (#278) |
| `src/look.js` | how the real cube looks, a copy of `guides/beginner-3x3/look.json`: `node build/look.mjs` writes it, `--check` compares |
| `src/recipe.js` | a mark of each step's words; if they change, a check fails until someone has looked at `engine.js` |
| `src/hand.js` | entered by hand (#190): the sides, how the cube is turned to each, and whether what is there so far can be a 3x3. The page itself: `apps/shared/byhand.js` |
| `src/cube.js`, `src/legal.js` | the cube on the screen; can this cube be, and if not, why |
| `src/photos.js`, `src/tiles.js`, `src/assemble.js`, and [`apps/shared/`](../shared/README.md) | one photo -> one face (`photos.js`: this cube's numbers for the shared reader, a cube with black lines; `tiles.js`: without stickers, or with a white body); six faces, any order and any way round -> the nearest real cube, or which photo to take again; first in one light for all six, and if that gives no clean cube, each photo in a light of its own (issue 108) |
| `src/guide.js` | the steps for the reader and every sentence, for "Beginner" and "Advanced" |
| `src/lesson.js` | the lessons of the Tutorial (#230): pages as in `guide.js`, all in one course; `#learn=moves.R2` opens one. "Read the moves" and "The cube looks broken" open in a step too (#267) |
| `../shared/tutorial.js` | the page "Tutorial", the small button beside the cube, the way out of a step and back to the same turn: shared, nothing of the 3x3 is in it |
| `src/signs.js` | the small signs on the last layer, steps 4 to 6 (#266): which piece gets a tick, a cross or a lock. Their picture is `../shared/signs.js`; they travel with their piece, and change only when the last layer is whole again (#276); "Settings" in the menu turns them off (#272) |
| `src/arrows.js` | the arrows before the first turn of an algorithm: what it will do. `play()` in `guide.js` gives them to a step. The yellow cross (4a): `ways()` gives the three edges that move in pink, and for each the way of its yellow (`go`), with a round sign if it turns over (`turnsOver()`), the same for a dot, an L and a line; `after()` in `app.js` puts the small cube with the result beside it |
| `../shared/auto.js` | shared by all apps: the group in the corner under the cube: "Auto", the play mode (#211), and the speed, also for the voice (#212); their words and looks, the break between pages, the phone's screen stays on. The design is [../PLAY-MODE.md](../PLAY-MODE.md) |
| `src/render.js`, `src/draw.js` | the real GAN cube (WebGL): coloured plastic, no black border; its hidden faces and outlines |
| `src/view.js` | which hidden faces a page of the guiding draws (only those where an outline is; they change only where a new piece or case begins, `BEGINS`), and the largest cube that leaves "Auto" and "Moves" free (#258, #268) |
| `src/voice.js`, `src/app.js` | the voice, the page |
| `src/play.js`, `src/touch.js` | "Play with the cube" (#279): the page with the buttons, the finger on a layer and beside the cube, Undo, Scramble, Reset, what is kept (`beginner-3x3-play`); touch.js: only its numbers. Nothing of the 3x3 is in them, so infra can move them to `../shared/`. What this cube gives them, the pencil in the guiding, "Turn it" on the first screen and the question after Back (`#played`: the solution goes on at the first step that isn't solved) are in `app.js`. The design: `how-to-create-a-cube/designs/free-play/` |
| `src/pace.js` | **all times of the guiding** (Boaz, issue 95): change a number there and it is changed for every reader |
| `src/version.js` | **the version**, x.y, shown at the top (Boaz, issue 98). Every push that changes the app needs a higher one: `python3 tools/app-version-check.py` |
| `src/notes.js` | what the menu says (`apps/shared/menu.js`): one line for each version, and "about" |
| `src/colours.js` | the start colour of Advanced, and the guide's words and pictures in other colours |
| `src/link.js` | a link into the app (#219): `#ready=c06&step=2.3&way=advanced` opens the ready cube c06 at Step 2, its third corner. An id in `cubes.json` never changes; `node test/link.mjs list` shows every address |
| `src/lasting.js` | the last cube and My cubes on the private Claude page: kept in that page's own store too. On the site it does nothing |
| `src/he.js`, `src/words.js` | Hebrew: every sentence of the guiding, and all other texts of the page |
| `cubes.json`, `src/bank.js` | the ready cubes (made by `build/bank.mjs`) |
| `voice/` | the recorded sentences, the same voice as the bandaged 5x5 app (Umbriel). `sentences.txt` lists them all (`build/voice_list.mjs`); a sentence without its clip is only a subtitle; `build/voice_speed.py` finds clips that are too fast |

## My cubes

- **My cubes** (Boaz, 2026-12-25) is one button on the first screen, also when there is no cube yet: the last five cubes without a name, the newest first, and those with a name. Starting another cube never deletes one before that (issue 46); the newest one from photos stays also after five others. The same cube started again is not a second row. Each goes on where it was; a solved one begins again. A name keeps a cube; the pencil changes the name, the trash deletes this cube after one question (issue 43).
- **"Save"** at "Is this your cube?" (issue 51) puts the cube in My cubes with a name, also when it is never started; ✅ on the button. A colour that is put right after that is still the same cube.
- **A reload goes on with the cube.** The address carries it after `#` (`cube=` while guiding, `check=` at "Is this your cube?"), so it works also where the browser keeps nothing. That part of an address is not sent to the server.
- **After a push** a browser may still hold old files (GitHub Pages: 10 minutes), and old and new ones together don't start: no button, so the cube looked forgotten. `index.html` first asks for the newest of each file, then starts the app. A new file in `src/` must be imported as `from './name.js'`, or the loader doesn't see it.
- Kept in the browser: `beginner-3x3` (the last cube), `beginner-3x3-recent` (those without a name), `beginner-3x3-mine` (those with a name), `beginner-3x3-photos` (only read: the version before issue 46), `beginner-3x3-sound` (the voice on or off, for every cube), `beginner-3x3-pace` (slow, normal, fast), `beginner-3x3-lang`, `beginner-3x3-hand` (what is entered by hand, until the guiding starts with it). A change of what is stored must still open the cubes of the version before: `test/last.cjs` has one.

## Hebrew

The code keeps its English texts; `T()` in `words.js` turns one into Hebrew when it is shown. The page goes from right to left, the moves stay left to right. A button on the first screen and one beside the speaker while guiding (עב / EN) change the language; the step stays and is said again. For everyone since 2026-12-25 (Boaz); the app starts in English and remembers the choice.

- **A new or changed English text needs its Hebrew:** a sentence in `src/he.js`, anything else in `src/words.js`. `node test/hebrew.mjs` finds what is missing.
- Write a sentence with all its vowel points, so that masculine and feminine are plain (edge צלע, corner פינה, face פאה and layer שכבה are she; centre מרכז, cross צלב and place מקום are he). The reader is addressed in the plural.
- **The voice gets only a few points** (Boaz, 2026-12-25: all of them "sound awful", a few "is the best"): `ONLY` in `he.js`, for words that can be read in two ways.
- New clips: `node build/voice_list.mjs he > voice/he/order.txt` lists what is missing; `build/voice_he_clips.py` makes them, here in the cloud (the environment has the key) or on Boaz's computer (`video-creation-hw-server`); then `node build/voice_list.mjs index` and `python3 build/voice_speed.py he`.

## The simple rules

Boaz, 2026-12-25 (`../PROMPT-beginner-3x3-simple-rules.md`), in both modes: one way to do one job.

1. **White cross:** turn the top so that the place comes to the edge, put the edge in, turn the top back. No `E`, `M` or `S`. One turn on each screen, its reason first. The cyan place travels with the top, and in steps 2 and 3 with the turns that carry it; while another layer turns it stands still.
2. **Side colours of the yellow cross:** only the swap of front and left, `R U R' U R U2 R' U`.
3. **Yellow corners to their places:** only `U R U' L' U R' U' L`. Look again; if needed, the same once more. Never the reverse.

**The two modes differ in four things.** Beginner gives the reasons in every step, and in Step 1 it waits after each turn the first time that a case comes (a row of moves is on one page, after the arrows that say what it will do: #259); Advanced says less and flows to the end of a case. And for the yellow cross (4a) Beginner uses one sequence, Advanced the guide's two. A white corner that is wrong on top: Beginner always brings it to the front right first, then `R' D' R`; Advanced takes it down where it is. The fourth is where to start:

**Where to start** (Boaz, 2026-12-25: "only in advanced mode"). Beginner always starts from white. Advanced starts from what is done already, in any colour: a whole layer (then it goes on with step 3); if there is none, a cross (step 2); if there is none, white. White wins between two that are equal. Done means that the sides fit too. The first words say it: "The yellow layer is done already. We start from it." A change to Beginner in the middle keeps the start colour. The start is looked at again whenever Advanced is entered: a new cube, the last cube opened again, "Start again", and the button Advanced in steps 1 and 2.

`src/colours.js` does it. The solution (`engine.js`) knows only white and yellow, as the guide: the cube is given to it in other colours, and the real ones are put back in what is said and drawn.

## A whole solve for a script

`node test/solve.mjs "R U F2 D'"` (the cube after these turns; or a number: a random cube; or `-`: 54 squares as JSON on standard input) prints JSON: `start` (the squares) and for `beginner` and `advanced`:

- `hold`: the turns of the whole cube before the first step; `moves`: all turns after them; `solved`; `crossTurns`
- `steps`: `{stage, title, waits, acts}`. Each act is `{say}` or `{say, turn}`: the sentence, then the turn. `waits`: the page waits for Next
- `breaks`: what goes against the three rules (`test/rules.mjs`); `[]` = nothing

## Tests

```
node test/page.mjs                        # does the app still follow the guide?
node test/script.mjs [N]                  # the reader's steps, both ways: solved, by the simple rules, outlines where the words say, "I'm lost", changing the way
node test/script.mjs 1 beginner           # prints all steps of one cube: read them after a change of the words
node test/hebrew.mjs                      # every text has its Hebrew
node test/hand.mjs                        # entered by hand: no false alarm on 500 cubes, every kind of fault is caught and said, also in Hebrew
NODE_PATH=$(npm root -g) node test/hand.cjs                       # the page "Enter your cube" as a reader uses it: undo, a reload, Back, narrow, on its side, both languages
NODE_PATH=$(npm root -g) node test/look_hand.cjs OUTDIR           # pictures of it, a sheet for each phone
node test/link.mjs                        # the links into the app: every id is still there with the same cube, each step opens its page, and so does every link of the guide
node test/legal.mjs                       # real cubes pass, impossible ones are found
node build/bank.mjs check                 # the ready cubes need every case
python3 test/cube_model.py                # the app's cube = the guide's model.py
python3 test/stress.py SEED N             # the solution on N random cubes, both ways; a referee checks after every case (1000 and more: the watcher)
python3 test/stress.py broken             # is that test strict? Spoiled pages must be caught
python3 test/photos.py DIR sets           # AFTER EVERY CHANGE of the photo reader: are all sets of photos still read? (the sets: below)
python3 test/make_photos.py DIR [A B] [stickerless]     # realistic made-up photos (Blender: pip install bpy pillow), about a minute a cube
node test/signs.mjs                       # the signs against 200 solutions
node test/settings.cjs [live] [OUTDIR]    # the signs on the page, and their switch in the menu
node test/touch.mjs                       # play with the cube (#279), the numbers: which layer a finger means, from every side; the letters follow the eye
[PART=touch|same|changed|ways|sizes] [SLOW=6] node test/play.cjs [live]   # the same in the browser, with real touches: nothing changed = the same page; changed = the first step that isn't solved, and it ends solved; reload, the phone's Back, sizes. Five parts side by side, a minute. SLOW: a phone so many times slower
node test/play_look.cjs OUTDIR            # pictures of it, on five phones
node test/lesson.mjs                      # the Tutorial: is what each page says true on its cube? Hebrew, ids
[PART=1|2] node test/tutorial.cjs [live]  # the Tutorial in the browser: every way back from a lesson to the same turn of the step, >>, links, four sizes
node test/tutorial_look.cjs OUTDIR        # pictures of it, on three phones
node test/texts_fit.cjs [live]            # every sentence and title, both languages, four phones: does it fit its box with the voice on? (a minute)
node test/lines_cut.cjs [live] [PICTURES]  # small phones, page by page: text below the edge, covered buttons (20 minutes, in the background)
python3 test/photos.py DIR [mixed|shapes] # the photo reader on one set, in six kinds of light; mixed cubes; turned, small, far, blurred
python3 test/photos.py DIR/black uneven   # each of the six photos in another strong light: no wrong cube may be accepted. 2026-12-25: stickerless and the GAN all right; of the black ones the two bright cubes ask for new photos, and two good cubes are blamed (0 and 6)
python3 test/photos.py DIR faces made-up > test/faces.json   # only when the made-up sets or the reading of a square (src/photos.js) change: the colours read there, for shine, uneven and turned.mjs in test/qa.py
python3 test/photos.py DIR/black uneven faces > test/uneven.json   # only when the made-up sets change: the colours read there, for issue 108 in test/comments.cjs
node test/wrong_photos.mjs [ASSEMBLE.js]    # one face twice, a face of another cube, in uneven light: does the page always say something? and how long a reading takes; 15 seconds
NODE_PATH=$(npm root -g) node test/browser.cjs DIR/0 [OUTDIR]     # the whole page, phone size (PART=1..4: a part; "-" for DIR: no photos)
NODE_PATH=$(npm root -g) node test/voice_play.cjs OUTDIR          # the recorded clips really play (OUTDIR: from build/preview.py)
NODE_PATH=$(npm root -g) node test/last.cjs [OUTDIR]              # My cubes, names, a reload: no cube is lost, also where the browser keeps nothing
NODE_PATH=$(npm root -g) node test/reload.cjs                    # a reload in the middle of a page: the same turn, the same cube (#223)
NODE_PATH=$(npm root -g) node test/lost_back.cjs [live]           # "I'm lost" in the middle of a page, and Back: it waits there, silent, also a page that only talks (#223)
node test/view.mjs [N]                                              # the hidden faces change only with a new piece, every outline is seen, the cube is under no button (#258, #268)
node test/moves.mjs [N]                                             # the list "Moves" has every letter of the method, each arrow goes its way (#257, #260)
NODE_PATH=$(npm root -g) node test/sideways.cjs [OUTDIR]          # a phone on its side, and Back on every page (#263, #231)
NODE_PATH=$(npm root -g) node test/update.cjs [COMMIT]            # after a new version is pushed: a browser with the old files still starts, with the cube
NODE_PATH=$(npm root -g) node test/click.cjs                      # the click of a turning layer (#274): one for each turn, none for the whole cube, none when switched off
NODE_PATH=$(npm root -g) node test/one_voice.cjs                  # only the recorded voice, never the phone's own, also when the clips come late or never
NODE_PATH=$(npm root -g) node test/start.cjs [OUTDIR]             # Advanced starts from what is done already, Beginner from white
NODE_PATH=$(npm root -g) node test/hebrew_page.cjs [OUTDIR]       # the page in Hebrew: right to left, nothing left in English, every sentence has room
NODE_PATH=$(npm root -g) node test/arrows.cjs [OUTDIR]            # the arrows come before the first turn and are gone when it begins, in both modes (script.mjs: they are true) (about 100 s: run it alone)
NODE_PATH=$(npm root -g) node build/arrows.cjs OUTDIR [NAME]      # pictures of all the arrows, as the app draws them
NODE_PATH=$(npm root -g) node test/comments.cjs [live] [issues] [NUMBER ...]      # Boaz's comments (the GitHub issues): FIXED or OPEN, one test for each issue
python3 test/photos.py DIR faces > FACES.json && node test/stickers.mjs FACES.json      # stickers in wrong places are announced, and no good cube is blamed; half a minute (FACES.json: about ten)
node test/uneven.mjs test/faces.json      # each photo in another strong light: at least 90 of 100 cubes are read right, and how often another cube is shown without a word (issue 108); a minute
node test/turned.mjs test/faces.json      # a layer turned between the photos, a face of another cube, moved stickers in uneven light: is a cube that nobody holds ever shown? two minutes
node test/shine.mjs test/faces.json       # a lamp shines on 1 to 12 stickers, or on a centre: how often is the cube read right, and is a wrong one ever shown without a word (issue 134)? A second file, ASSEMBLE.js, compares another version; a minute
node test/colours_seen.cjs OUT.json DIR..   # reads sets of photos in the browser in 13 lights; then  node test/colours_seen.mjs OUT.json : is each cube right, are all that fit offered, and is a wrong one ever shown (issue 134)? A second file, ASSEMBLE.js, compares another version; two minutes. In test/qa.py: the sets in test/sets
NODE_PATH=$(npm root -g) [SIZE=320,568] node test/photo_page.cjs [OUTDIR] [he] [sets=DIR]   # the photos' numbers and trash, the texts name photos by number (issue 209); every page up to "Yes, start" fits a small phone (issue 210); half a minute
NODE_PATH=$(npm root -g) node test/which.cjs [OUTDIR]     # photos that fit more than one cube: who taps the picture that is the same comes to their own cube; pictures of each question
NODE_PATH=$(npm root -g) node test/early.cjs [ADDRESS] [KBIT PER SECOND]   # a tap before the app has started, on a slow connection, is done when it is there
NODE_PATH=$(npm root -g) node test/bar_look.cjs OUTDIR            # pictures of the six buttons on each size of phone, while it talks and while it waits
NODE_PATH=$(npm root -g) node test/look_check.cjs DIR/black/0 OUTDIR [he]   # pictures: reading the photos, the sand clock, Save
NODE_PATH=$(npm root -g) node test/light.cjs DIR/black [OUTDIR]   # photos in very different light: a good cube that is blamed hears that the light may be the reason
node test/ways.mjs [TRIES] [SEED]                                  # changes between Beginner and Advanced (src/way.js): the page goes on from the cube in the hand; and where the steps begin anew (cubes for first.cjs)
NODE_PATH=$(npm root -g) node test/ways_look.cjs OUTDIR [he]       # pictures of such a change in the middle of a row of moves
NODE_PATH=$(npm root -g) node test/ways.cjs OUTDIR [six photos]    # pictures of the first screen, with the five ways to a cube
NODE_PATH=$(npm root -g) node test/first.cjs [OUTDIR]             # the button back: to the start of the step, then to the step before
[ONLY='the end'] NODE_PATH=$(npm root -g) node test/auto.cjs [OUTDIR or -] [address]   # Auto, the play mode, and the speed (#211, #212, ../PLAY-MODE.md): every state and button, the break at four speeds, what ends and holds it, a whole solution with one tap, small and sideways screens, Hebrew
NODE_PATH=$(npm root -g) node test/fast.cjs [OUTDIR or -] [address]   # fast forward: silent and three times as fast to the start of the next sub-step, and nothing waits on the way; how fast the machine draws doesn't count
python3 ../../tools/beginner-3x3/app_test/broken.py                    # the app broken on purpose, one address for each fault: 157 and fast.cjs must complain
NODE_PATH=$(npm root -g) node test/skip.cjs [OUTDIR]              # the button to the next of the six steps, in both ways, on five screens
NODE_PATH=$(npm root -g) node test/sound.cjs [OUTDIR]             # the speaker at the top: off at once, the step goes on, the choice holds; the language in the middle; the camera button on phones
NODE_PATH=$(npm root -g) node test/pace.cjs                       # the voice is off: the text rolls, Next at any moment, scrolling back, the four speeds; the voice off and on in the middle
NODE_PATH=$(npm root -g) node ../../tools/beginner-3x3/app_test/flash_look.cjs DIR OUTDIR   # the outline flashes until its sentence ends, and only the one that is named (DIR: from build/preview.py); a minute
NODE_PATH=$(npm root -g) node test/picture_lost.cjs               # the phone takes the drawn picture away (page in the background): the cube is still there, the same, also in the middle of a turn (issue 100)
NODE_PATH=$(npm root -g) node test/pace_look.cjs OUTDIR           # pictures of it on six screens
NODE_PATH=$(npm root -g) node test/view_look.cjs OUTDIR [live]     # pictures of each step with its hidden faces, on three phones
NODE_PATH=$(npm root -g) node test/screens_look.cjs OUTDIR [live]  # pictures of the first screen and the guiding, 390 px English and 320 px Hebrew
NODE_PATH=$(npm root -g) node test/cube_look.cjs OUT.png [WIDTH]  # the cube alone: grey pieces, layers on their way, outlines, small, on white and in the dark
NODE_PATH=$(npm root -g) node test/cube_zoom.cjs OUT.png          # a corner of it many times bigger: specks and cracks
NODE_PATH=$(npm root -g) node test/look_beside.cjs SAMPLE.png OUT.png   # the app's cube beside the guide's sample (issue 186)
NODE_PATH=$(npm root -g) node test/look_cases.cjs OUT.png          # white in an outline, orange in a pink outline, arrows over the round edge pieces, light and dark
NODE_PATH=$(npm root -g) node test/frame_time.cjs [live]          # how long one frame of a turn takes, here or on the site
NODE_PATH=$(npm root -g) node test/version_look.cjs OUTDIR [three] [NUMBER]   # the version number in the first line: pictures, and the room between its words on four widths; WRONG when two texts touch
NODE_PATH=$(npm root -g) node test/photo_sets.cjs DIR [live]      # the sets of photos through the whole page: the right cube, or no false one
NODE_PATH=$(npm root -g) node test/live.cjs [here] [OUTDIR]       # the page on the site, on four screens: opens, fits, survives quick taps and a reload
node test/photo_fit.mjs truth.json ...    # can the photos of a set be one real cube? If not: was a layer turned between two photos?
```

To read what the app says in one case of the white cross: `node test/show_case.mjs BR R`.

GitHub runs the first nine after every change of the guide or the app (`.github/workflows/beginner-3x3-app.yml`). To try the app before it is on the site: `python3 build/preview.py OUTDIR`.

## QA: everything at once

Boaz, 2026-12-25: test the app whenever he asks, see if there is a new version on the site, and check that every issue of his is fixed.

```
python3 test/qa.py --photos DIR [--quick] [--done]
```

Before a push, on a copy that later work does not disturb: `test/run_one.sh` (its first lines say how).

It says which version is on the site and if it is new since the last QA (`test/qa_last.json`; `--done` writes it), runs every test above, three at a time (about 4 minutes), and looks at the site itself. `--quick`: only the site.

- **DIR:** the sets of photos, below. The issues it reads by itself (`gh api`), those with the label `3x3-app`; how they work: `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`, section 1.
- **A new issue needs a test:** `NO TEST` says so, and `CHANGED` when its title changed. Add it to `TESTS` in `test/comments.cjs`, by its number. Before you trust it, see it say OPEN on the app of today and FIXED on a copy where you made the change in a crude way.
- `NO STATUS`: an open issue must have exactly one of `todo`, `working`, `blocked`, `live-check`. The tests look at the app as a new phone at the normal address: what is hidden is not live.
- `TO MARK`: fixed on the site: give it the label `live-check`. `NOT TRUE`: it has that label, or is closed, and it isn't fixed. `READ`: Boaz wrote last.

## When the guide changes

- **Moves of a case:** nothing to do, but `python3 tools/beginner-3x3/marks.py --check` must pass.
- **Words of a step:** `test/page.mjs` fails and prints them. Change `src/engine.js` if needed, then `src/recipe.js`.
- **Entered by hand, a side may be held any way round** (Boaz, #203: "the same logic as taking from images"): while squares are missing the page only says when a colour is there too often. All there: `cubes()` in `src/hand.js` gives them to the reader of the photos (`assemble.js`), which finds how each side was held, and asks when more than one cube fits. No cube fits: `possible()` says what is wrong with them as entered.
- **A sentence of the app:** it is in `SAY` in `src/guide.js`, and needs a new clip.
- **The outline flashes while its sentence is said** (Boaz, #202): a sentence with "highlighted in pink" or "highlighted in cyan" in its English words makes that outline flash until it ends, in Hebrew too (`flashing` in `src/app.js`, `flash()` in `src/draw.js`, the times in `src/pace.js`). Not on a phone that is set to reduce motion.

## The sets of photos

**After every change of the photo reader all sets must still be read** (Boaz, 2026-12-25): `python3 test/photos.py DIR sets`, about a minute. It looks at:

| Folder | What | From |
|---|---|---|
| `DIR/black/N` | made-up cubes with black lines | `python3 test/make_photos.py DIR/black 0 9` (always the same ones) |
| `DIR/plain/N` | made-up cubes without stickers | `python3 test/make_photos.py DIR/plain 0 3 stickerless` |
| `DIR/real/NAME` | Boaz's own cubes: `gan` (no stickers), `white` (white body, marks, a hand in the photo) | Drive, `My-Videos-ai/3x3/Photos of the cubes`: not in git |
| `test/sets/NAME`, in the repository | **every set of Boaz's that was once read wrong** (Boaz, 2026-12-26): `white-shine` (the white cube, a lamp shines on some stickers, #134; as from the iPhone, with its colour profile, without EXIF), `black-shine` (the black cube, a lamp on most stickers, also the middle ones, #255) | read always, also without DIR: `node test/photo_sets.cjs` |

- A set that is read wrong: agree with Boaz on the right cube, then its six photos go in a new folder of `test/sets`, `1.jpg` to `6.jpg`, 1200 px wide, without EXIF, with a `truth.json`: `seen` = the nine letters of each photo, row by row, read by eye; `fits` = are they one real cube; `cubes` = how many real cubes have these six faces, if more than one (`node test/photo_fit.mjs truth.json` counts them). `node test/glare.cjs FOLDER` says which stickers are read wrong, and the colour seen there. The photos of `white` are not one real cube: there every square must be read right, and the page must say that the photos don't fit.
- The made-up "bright" cubes (4 and 9) have burnt-out colours: there the page may ask for new photos.
