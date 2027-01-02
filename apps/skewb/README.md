# Skewb: guided

A web page: a scrambled or a ready Skewb, then it guides to the solved one with a realistic drawn Skewb and subtitles, in English and Hebrew. All of it runs in the browser. It reads photos of the Skewb and says every step with a recorded voice. The choices it takes: `PLAN.md`. Copied from `../beginner-3x3`, same names of files and ids.

| File | What it does |
| --- | --- |
| `src/engine.js` | **the solution**: the guide's four steps and nothing else. It gets no Skewb that it can turn; it says one thing to do |
| `src/page.js` | reads the 10 cases from the guide's page (its `data-case` marks, written by `tools/skewb/marks.py`) |
| `src/recipe.js` | a mark of each step's words; if they change, a check fails until someone has looked at `engine.js` |
| `src/hand.js` | "By hand" (#188): the squares of each side, the turns between the sides, and the check after each tap. A side may be held any way round, and the sides may come in any order (#203): while squares are missing only a colour too often or a centre twice is a fault; all there, `skewbs()` gives them to `together()` of `assemble.js`, as six photos. The page itself: `apps/shared/byhand.js` |
| `src/cube.js`, `src/legal.js` | the Skewb: 30 squares, `U` a centre, `UURF` the U side of corner URF; the names of the colours |
| `src/guide.js`, `src/way.js` | the steps for the reader, "Beginner" and "Advanced"; the change between them |
| `src/say.js`, `src/tell.js`, `src/he.js`, `src/words.js` | every sentence of the guiding, of the lessons; their Hebrew; all other texts of the page |
| `src/lesson.js` | the Tutorial (#230, #267): the introduction of a new Skewb, and the lessons; "Which way to hold it?" and "The star algorithm" are pages of the guiding itself. Its frame: `apps/shared/tutorial.js`. A link to a page: `#learn=moves.R` |
| `src/view.js` | which hidden faces a page draws, and how large the Skewb is between the buttons (#258, #268); the zoom between two views: `look()` in `src/draw.js` (#271) |
| `src/signs.js` | the tick, the cross and the lock in Steps 2 and 4, which turn with their pieces (#266, #276) |
| `src/render.js`, `src/draw.js`, `src/arrows.js` | the realistic Skewb (WebGL), hidden faces, outlines, arrows |
| `src/app.js`, `src/pace.js`, `src/lasting.js` | the page, with the voice of `apps/shared/voice.js` ; the times that are other than in `apps/shared/pace.js`; keeping on the private page |
| `src/version.js` | the version, x.y: `python3 tools/app-version-check.py` |
| `src/link.js` | a link into the app (#219): `#ready=c05&step=1.3&way=advanced` opens the ready Skewb c05 at Step 1, its third corner. An id in `cubes.json` never changes; `node test/link.mjs list` shows every address |
| `src/moves.js` | the list "Moves" (#257): which letters stand in it, and the small picture of each. `node test/moves.mjs` compares them with the steps and the model |
| `cubes.json`, `src/bank.js`, `build/bank.mjs` | the ready Skewbs; together they use all 10 cases |
| `build/preview.py` | a copy that stands alone, to try it as a private page |

## The voice (#150)

112 clips in each language, `voice/` and `voice/he/`: Umbriel, one for every sentence. A sentence changed or new, in this folder:

1. `node build/voice_list.mjs en > LIST.txt`, then `python3 ../../tools/bandaged-5x5/video/voice_clips.py LIST.txt voice`. Only what is missing is made.
2. `node build/voice_list.mjs he > LIST.txt`, then `python3 build/voice_he_clips.py LIST.txt voice/he`. A few words get vowel points: `ONLY` in `src/he.js`.
3. `python3 build/voice_check.py`: every sentence has a clip, no clip is left over, silent, cut off, clipped, too fast, too high or too loud. It names old clips without a sentence: delete them. `--again` makes the wrong ones new. New clips that are slow move the usual speed, and old good ones look too quick: make the slow new ones again, `tools/skewb/voice/again.py`.
4. `python3 build/voice_listen.py`: a speech recogniser hears each English clip as its own sentence. Hebrew: only a person can say.
5. `node build/voice_list.mjs > voice/sentences.txt`, `node build/voice_list.mjs index`, `node ../../tools/skewb/voice/sentences_page.mjs`, and a new version.
6. `node test/real_voice.cjs`: the clips themselves, through whole Skewbs.

**The outline flashes while its sentence is said (#202):** a sentence with "highlighted in pink" or "highlighted in cyan" in its English words does it (`namedIn` in `src/app.js`, `flash()` in `src/draw.js`, the times in `src/pace.js`). In Hebrew too since 1.18: the page works with the English sentence and translates it only when it is shown, so a Hebrew sentence must name the same colour (ורוד, תכלת); `test/flash.cjs he` looks at that.

## Tests

| Command, in this folder | What it looks at |
| --- | --- |
| `python3 test/qa.py [live] [--done]` | **everything at once,** about 80 seconds; `live` when the app is on the site |
| `node test/comments.cjs [live] [issues] [148]` | one test for each issue, in a browser: FIXED or OPEN. Needs `NODE_PATH=$(npm root -g)`, as all `.cjs` |
| `node test/features.cjs [live] [WORD]` | the features of the common list that no other test looks at: My Skewbs, the way changed anywhere, small phones, `>>`, the pace, outlines |
| `node ../shared/test/_auto.cjs skewb [OUTDIR or -] [live]` (`ONLY='the end'`: the parts with these words) | Auto and the speed, also with the voice (#211, #212, [../PLAY-MODE.md](../PLAY-MODE.md)): every state and button, the break, whole solutions with one tap, all screens, Hebrew |
| `node test/update.cjs`, `node test/early.cjs` | an update while the page is open; a tap before the app is ready, on a slow connection |
| `node test/live.cjs [here]` | four screens, 240 quick taps, a reload |
| `python3 ../../tools/skewb/marks.py --check`, `node test/page.mjs`, `node test/links.mjs` | the marks, the guide's words, the links into the guide |
| `node test/lesson.mjs`, `node test/tutorial.cjs [OUTDIR]` | what the lessons say; in a browser: the introduction, the Tutorial, and from a turn in each step to its lesson and back, by every way |
| `node test/signs.mjs` | the signs are true on all ready Skewbs, and stay on their squares |
| `node test/view.cjs [OUTDIR]`, `node test/zoom.cjs` | larger than in 1.36 on every phone, nothing cut in any turn, every outlined square seen; no jump between two views |
| `node test/old_row.cjs` | a place in the middle of a row, kept by 1.36, is found again |
| `node ../shared/test/outlines.cjs skewb` | the outlines stay while the moves are played (#280) |
| `node test/pages_look.cjs`, `node test/mid_turn.cjs`, `node test/arrows_look.cjs` | no tests: pictures of any page, of the middle of turns, of the arrows home |
| `python3 test/cube_model.py` | the Skewb turns like `guides/skewb/model.py` |
| `python3 test/stress.py a 3000`, `... broken` | random Skewbs with a referee after every case; 22 spoiled pages must all be found |
| `node test/script.mjs 1500`, `node test/hebrew.mjs` | both ways, every sentence is said; every text has its Hebrew |
| `node build/bank.mjs check` | the ready Skewbs use every case |
| `node test/buttons.cjs [390 760]` | ⏮ ⏭, a reload, a lost picture, Advanced, "I'm lost", My Skewbs, in a browser |
| `node test/turns.cjs [1000] [3] [fast]` | one tap on Next for each page, 1000 ms after it came: is every turn drawn to its end, with 5 pictures or more? |
| `node test/read_photos.mjs [N] [WORD] [SEED] [plastic]` | drawn photos in every light -> the faces -> the Skewb; `plastic`: a stickerless one, its corners tapped by hand. All of it: 5 minutes |
| `node test/photo_page.cjs [OUTDIR]` | the photos in the whole page, as a reader does it, also with the four dots |
| `node test/plastic.mjs [N] [SEED] [all]` | a stickerless face found without a dot (`src/plastic.js`): the real photos, also from other places and in other light, drawn ones, and photos without a face |
| `node test/real_scrambled.mjs` | the six photos of the real scrambled Skewb -> the Skewb that a person sees, in any order |
| `node test/real_page.cjs [OUTDIR] [live]` | the same six in the whole page on a phone, without a dot, and guided to the end |
| `node test/speed.mjs` | how long the search for the six faces takes |
| `node test/second_tap.cjs`, `node test/jump.cjs` | voice off: a second tap on Next goes at once to the next page, and that page begins right, whatever the reader does next |
| `node test/narrow.cjs [width] [height]` | every sentence whole in its box and every title in one line, on narrow phones |
| `node test/real_photos.mjs` | the six real photos of a solved Skewb, corners by hand, and scrambled ones made of the same real fields |
| `node test/twice.mjs [N] [plastic]` | one face photographed twice: is it noticed? |
| `node tools/skewb/voice/sentences_page.mjs [--check]` (from the root) | `SENTENCES.md`: every sentence of the voice, for Boaz to read; `--check`: is it still what the app says? |
| `node test/voice_button.cjs [OUTDIR]` | the speaker at the top: every sentence, off and on, while loading, clips missing; with made-up clips |
| `node test/one_voice.cjs` | never the phone's own voice; the list of clips never comes, or clips fail |
| `node test/real_voice.cjs [Skewbs] [how fast]` | the recorded clips through whole Skewbs, both languages and ways |
| `node test/hand.mjs [N]` | by hand: no false alarm on random Skewbs, sides held any way round, every kind of fault is named, the same answer as the check of the photos, all in Hebrew |
| `node test/hand.cjs [live]` | by hand as a reader does it: mistakes, sides held any way round, more than one Skewb fits, undo, reloads, a square changed on "Is this your Skewb?", a browser that keeps nothing, small phones |
| `node test/hand_look.cjs OUTDIR` | pictures of it, to look at |
| `node test/picture_lost.cjs [live]` | every canvas emptied in the background: does each picture come back, point for point? (#196) |
| `node test/flash.cjs [en] [he] [live] [OUTDIR]` | the outline that a sentence names flashes until the sentence ends, and only that one; Pause, Hebrew, reduced motion (#202) |
| `node test/legal.mjs` | can this Skewb be? |
| `node test/real_look.cjs COMMIT OUT.png [dark]` | the drawing of an older commit above the one of now |
| `node test/assemble.mjs` | six made-up photos -> the Skewb (`src/assemble.js`): any order, unclear colours, squares read wrong, Skewbs that can't be |
| `python3 test/photos_model.py` | the same with photos that `guides/skewb/model.py` makes: it would show a mirrored face |
| `node --max-old-space-size=6000 test/photo_fit.mjs 200` | how many Skewbs fit the same six photos, taken in any order (for #149) |
| `node test/star_shot.cjs OUT.png 5` | the star algorithm on a phone: first page, half round, last page |
| `node test/row_look.cjs OUT.png 3 5 advanced` | a film strip of one page while its turns run |
| `node test/motion.cjs skewb 1000 [3]` | how many turns a reader sees who taps Next every 1000 ms, and the time between two pictures; also for `beginner-3x3` |
| `node test/preview_look.cjs OUTDIR` | the copy that `build/preview.py` makes starts and guides |
| `node test/page_look.cjs OUTDIR [390 760] [he]` | the whole app in a browser, with pictures. Needs `NODE_PATH=$(npm root -g)` |
