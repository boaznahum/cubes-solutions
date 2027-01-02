# Beginner 2x2: guided

A web page: six photos of a 2x2 (or one entered by hand, a scrambled or a ready one), then it guides to the solved cube with a realistic drawn cube, voice and subtitles. All of it runs in the browser: no server, no AI, the photos never leave the phone. How and why: `PLAN.md`. Begun as a copy of [`apps/beginner-3x3`](../beginner-3x3/README.md): what isn't told here is as it is there.

| File | What it does |
| --- | --- |
| `src/engine.js` | **the solution**: the guide's three steps and nothing else. The app and the stress test both use it. It gets no cube that it can turn |
| `src/page.js`, `src/recipe.js` | read the 9 cases from the guide's page (its `data-case` marks: `tools/2x2/marks.py`); a check fails when the words of a step change |
| `src/cube.js`, `src/legal.js` | the cube of 24 squares; can this cube be, and if not, why |
| `src/guide.js`, `src/way.js` | the steps for the reader and every sentence, for "Beginner" and "Advanced"; the change from one to the other |
| `src/lesson.js` | the Tutorial (#230, #267): the lessons, and the introduction of a new cube; their page and the way back to the step: `../shared/tutorial.js`. `#learn=moves.R2` opens one page. An id never changes |
| `src/view.js` | which hidden faces a page shows (they change only where a new piece or round begins), and the largest cube that leaves the buttons free (#258, #268, #271) |
| `src/signs.js` | tick, cross and lock on the corners in Steps 2 and 3; they travel with their corner and change only when a whole case is done (#266, #276) |
| `../shared/settings.js`, `click.js`, `top.js` | shared by all apps: the gear, the click of a turn, the icons at the top (#272, #274, #275) |
| `src/arrows.js` | the arrows before the first turn: what it will do |
| `src/render.js`, `src/draw.js` | the cube as the real one looks (WebGL): coloured plastic, no black border; its hidden faces and outlines |
| `src/look.js` | the numbers of that look, a copy of `guides/2x2/look.json`: `node build/look.mjs` writes it, `--check` compares |
| `src/app.js`, `src/voice.js`, `src/pace.js`, `src/lasting.js` | the page, the voice, all times of the guiding, the last cube on the private Claude page |
| `../shared/auto.js` | shared by all apps: the group in the corner under the cube: "Auto", the play mode (#211), and the speed, also for the voice (#212). The design is [../PLAY-MODE.md](../PLAY-MODE.md) |
| `src/he.js`, `src/words.js` | Hebrew: every sentence of the guiding, and all other texts of the page |
| `src/version.js`, `src/notes.js` | the version x.y, and its line in the menu |
| `src/link.js` | a link into the app (#219): `#ready=c08&step=1.3&way=advanced` opens the ready cube c08 at Step 1, its third corner. An id in `cubes.json` never changes; `node test/link.mjs list` shows every address |
| `src/moves.js` | the list "Moves" (#257): which letters stand in it, and the small picture of each. `node test/moves.mjs` compares them with the steps and the model |
| `cubes.json`, `src/bank.js` | the ready cubes (made by `build/bank.mjs`), together with all 9 cases |
| `src/photos.js` | one photo -> one face: this cube's numbers for the shared reader (`apps/shared/net.js`) |
| `src/assemble.js` | six faces, any order and any way round -> the cube, or a clear reason why not. No middle square says which face it is or in which light: the light is the one in which there are six colours, four squares each; the corners decide the places |
| `src/hand.js` | entered by hand (#189): the sides, how the cube is turned to each, and whether what is there so far can be a 2x2. The page itself: `apps/shared/byhand.js` |
| `voice/` | the 150 sentences, one clip each in English and in `voice/he/` in Hebrew (Umbriel, #175, #177). 76 of each are the 3x3 app's: same sentence, same file |

**Other than in the 3x3 app:** there is no middle square, so no face has a name of its own and the app never says "the red face". The two ways have the same moves but for Step 2: Beginner brings one corner to its place, holds it at the front right and counts the other three (none: they go round; only one: parity, the same moves twice, then count again); Advanced swaps two corners with one sequence of its own (`way` in `engine.js`; Boaz, 2026-12-27, #197). It always starts from white; Advanced goes on from a white layer that is done. How the cube is held at the start doesn't matter: the first step turns it, and shows and says that.

## The tests

| Command, in this folder | What it checks |
| --- | --- |
| `node test/page.mjs` | the guide has the 9 cases and the words that the app follows |
| `node test/places.mjs` | Step 2 for all arrangements of the corners, both ways |
| `python3 test/cube_model.py` | the cube turns like the guide's model |
| `python3 test/stress.py NAME 900`, and `broken` | the solution finishes random cubes in both ways, a referee looks after every case; spoiled pages are all caught |
| `python3 ../../tools/2x2/qa/all_positions.py` | the solution finishes every possible 2x2 |
| `node test/script.mjs 300` | the steps for the reader: every sentence true at its moment, outlines, arrows, change of way, "I'm lost" |
| `node test/hebrew.mjs`, `node build/bank.mjs check` | nothing is left in English; the ready cubes |
| `node test/assemble.mjs 300` | six faces with plain colours: the true cube is found, and as many as fit; a twisted corner, one face twice, a layer turned |
| `python3 test/make_photos.py DIR 0 14`, then `python3 test/photos.py DIR` (`uneven`, `shapes`, `mixed`) | realistic made-up photos (Blender: `pip install bpy`), read in other light, turned, small, blurred. After every change of the reader |
| `python3 test/photos.py sets` | the real photos: every set in `test/sets` (six photos and their answer), single sides, and half-turned layers, which must be refused |
| `python3 test/plain_numbers.py`, `python3 test/look_plain.py OUT.png PHOTO...` | the finder for a cube without black edges (`src/plain.js`): how far apart true and false sides are, in many sizes, turns and lights; where it sees the side in a photo |
| `python3 test/photos.py DIR order`, `node test/plain_same.mjs LIST`, `node test/photo_time.cjs [live] [4]` | the order of the photos doesn't matter; a faster finder finds the same as before; how long six photos take, also in a browser made slower |
| `node test/hold.mjs` | the photo in "Which one is your cube?" says how to hold the cube, or the page says that it does not |
| `node test/hand.mjs`, `node test/hand.cjs` | entered by hand: the check after each square (no false alarm, every fault caught), sides held any way round; the page as a reader uses it, also narrow, on its side, in Hebrew (`PART=1`, `2`, `3` at the same time). `look_hand.cjs OUTDIR` takes pictures |
| `node test/lesson.mjs`, `node test/tutorial.cjs [live]` (`PART=1`, `2`) | what the lessons say is true on their cube; each way back from a lesson leads to the same turn, the introduction and "Skip intro" (#230, #267). `look_lessons.cjs DIR` takes pictures |
| `node test/view.cjs`, `node test/zoom.cjs` | each outlined square is seen, the cube covers no button; the zoom is smooth, and a tap cuts it short (#258, #268, #271) |
| `node test/signs.mjs`, `node test/click.cjs`; `node ../shared/test/_settings.cjs 2x2`, `_top.cjs 2x2` | the signs on 110 cubes; the click; the gear; the icons. Pictures: `look_signs.cjs`, `look_arrows.cjs` |
| `node test/flash.cjs [live] [OUTDIR]` | the outline that a sentence names ("highlighted in pink", "in cyan") flashes until the sentence ends, and only that one; in both languages, voice on and off; Pause, reduced motion (#202) |
| `node test/auto.cjs [OUTDIR or -] [live]` (`ONLY='the end'`: the jobs with these words) | Auto and the speed (#211, #212): every state and button, the break at three speeds, the voice's speed, what ends and holds it, a whole solution with one tap, small and sideways screens, Hebrew |
| `node test/photo_page.cjs - ` | the photos on the page: the check, the question with the reader's own photo, a doubled photo |
| `node test/browser.cjs -` (`PART=1`, `2`, `3` at the same time) | the page on a phone: everything on one screen, Pause, reload, small and big screens |
| `bash test/pages.sh DIR` | the buttons ">>" and next step, the pace and the rolling text, a picture that the phone takes away |
| `node test/cube_look.cjs OUT.png [WIDTH]` | the cube alone: grey pieces, half turns, outlines, small, on white and in the dark; to compare it with the photos |
| `node test/look_step2.cjs DIR beginner\|advanced [he]` | pictures of every page of Step 2, to look at |
| `node test/look.cjs DIR [he]`, then `python3 test/sheet.py DIR OUT.png` | pictures of every kind of page, to look at |

The browser tests need `NODE_PATH=$(npm root -g)`.

**Everything at once:** `python3 test/qa.py [live] [--done]`: all tests, and one check for each issue (`test/comments.cjs`).

**A sentence of the voice changed or new,** in this folder:

1. `node build/voice_list.mjs > voice/sentences.txt`. A clip that the 3x3 app has: copy it. Then `python3 ../../tools/bandaged-5x5/video/voice_clips.py voice/sentences.txt voice` makes only what is missing. **They come out too quiet:** `python3 build/voice_level.py FILE.m4a ...` with the new ones brings them to the loudness of the Hebrew.
2. `python3 build/voice_check.py [--again]`: silent, cut off, too fast, too loud, another pitch; `--again` makes the wrong ones new. `python3 build/voice_listen.py` (needs `pip install pocketsphinx`): a speech recogniser hears each clip as its own sentence, but for "D." and "U.".
3. Hebrew: `node build/voice_list.mjs he > LIST.txt`, then `python3 build/voice_he_clips.py LIST.txt voice/he`. A few words get vowel points: `ONLY` in `src/he.js`. No recogniser hears them: only a person can say.
4. `node build/voice_list.mjs index`, then `node test/real_voice.cjs`: the clips through whole cubes.

**One cube to read:** `node test/solve.mjs 7` prints JSON: the start, what the engine answers, and for `beginner` and `advanced` every page with its sentences, outlines and moves. `node test/show.mjs beginner 7` is the same as short text. All sentences: `node build/voice_list.mjs | cut -f2`.
