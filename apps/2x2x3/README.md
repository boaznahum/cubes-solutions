# Beginner 2x2x3: guided

A web page: six photos of a 2x2x3 (or one entered by hand, a scrambled or a ready one), then it guides to the solved cube with a drawn cube, arrows and subtitles. All of it runs in the browser: no server, no AI, the photos never leave the phone. How and why: `PLAN.md`. The guide: [`guides/2x2x3`](../../guides/2x2x3/). Begun as a copy of [`apps/2x2`](../2x2/README.md): what isn't told here is as it is there.

| File | What it does |
| --- | --- |
| `src/engine.js` | **the solution**: the guide's three steps and nothing else. The app and the stress test both use it |
| `src/page.js`, `src/recipe.js` | read the cases from the guide's page (its `data-case` marks); a check fails when the words of a step change |
| `src/cube.js`, `src/legal.js` | the cube of 32 squares: `U` `D` `E` by a quarter, the sides by a half; can this cube be, and if not, why |
| `src/guide.js`, `src/way.js` | the steps for the reader and every sentence, for "Beginner" and "Advanced"; the change from one to the other |
| `src/lesson.js` | the Tutorial; `#learn=moves.R2` opens one page. An id never changes |
| `src/view.js`, `src/look.js` | which hidden faces a page shows, the largest cube that leaves the buttons free; the sizes and colours of the cube |
| `src/signs.js` | tick, cross and lock on the pieces |
| `src/arrows.js` | the arrows before the first turn |
| `src/render.js`, `src/draw.js` | the cube as the real one looks (WebGL), its hidden faces and outlines |
| `src/he.js`, `src/words.js` | Hebrew: every sentence of the guiding, and all other texts |
| `src/link.js` | a link into the app: `#ready=c08&step=1.3&way=advanced`. `node test/link.mjs list` shows every address |
| `src/moves.js` | the list "Moves" |
| `cubes.json`, `src/bank.js` | the ten ready cubes (made by `build/bank.mjs`): together they use every case |
| `src/photos.js` | one photo -> one face. Three kinds of net: 2x2, 2x3 that stands, 2x3 that lies |
| `src/assemble.js` | six faces, any order and any way round -> the cube, all that fit, or a clear reason why not |
| `src/hand.js` | entered by hand: the sides, and whether what is there so far can be a 2x2x3 |
| `src/version.js`, `src/notes.js` | the version x.y, and its line in the menu |

**No voice yet** (#308): `SPEAKS` in `src/app.js` is false, and the button at the top only mutes the click.

## The tests

The browser tests need `NODE_PATH=$(npm root -g)`.

| Command, in this folder | What it checks |
| --- | --- |
| `python3 test/stress.py`, and `broken` | every one of the 241,920 positions is solved in both ways, a referee looks after every case; spoiled pages and engines are all found |
| `python3 test/cube_model.py`, `node test/page.mjs` | the cube turns like the guide's model; the guide has the cases and the words that the app follows |
| `node test/script.mjs` | 800 solutions: every sentence true at its moment, outlines, arrows, the change of way, "I'm lost" |
| `node test/hebrew.mjs`, `node build/bank.mjs check` | nothing is left in English; the ready cubes |
| `node test/lesson.mjs`, `signs.mjs`, `moves.mjs`, `link.mjs`, `read.mjs` | the lessons are true on their cube; the signs; the list "Moves"; the links; the light in the photos |
| `node test/assemble.mjs 300`, `node test/hand.mjs` | six faces with plain colours: the true cube is found, and each fault is told; the check after each square entered by hand |
| `python3 test/make_photos.py DIR 0 20`, then `python3 test/photos.py DIR [uneven\|shapes\|mixed] [FIRST LAST]` | realistic made-up photos (Blender: `pip install bpy`), read in other light, turned, small, blurred, with reflections. After every change of the reader. In seconds, from kept colours: `tools/2x2x3/photo_rules.py`, `.mjs`; `photo_truth.mjs`: why is a set wrong; `photo_squares.mjs`: which squares do it; `photo_mixed.mjs`: a strange photo in every set |
| `node test/hand.cjs`, `tutorial.cjs`, `browser.cjs -` (each with `PART=1`, `2` ...: the parts at the same time) | the pages as a reader uses them |
| `node test/photo_page.cjs`, `picture_lost.cjs` | the photos on the page, every question and fault; a phone that takes the pictures away |
| `node test/view.cjs`, `zoom.cjs`, `flash.cjs`, `narrow.cjs` | each outlined square is seen and the cube covers no button; the zoom; the outline that a sentence names; the smallest phones |
| `node test/turned.cjs` | the phone is turned: the last sentence of the text stays whole, also in the middle of a roll |
| `node test/scramble.cjs` | "Scramble a cube" fits on every screen |
| `node test/skip.cjs`, `next_twice.cjs`, `fast.cjs`, `pace.cjs`, `click.cjs` | the buttons, the pace, the click |
| `node test/update.cjs COMMIT` | a change from the version of that commit to this one loses nothing |
| `node test/one_voice.cjs` | the app is silent and promises no voice |
| `node ../shared/test/NAME 2x2x3` | `_auto.cjs`, `_back.cjs`, `_reload.cjs`, `_settings.cjs`, `_top.cjs`, `outlines.cjs`, `sideways.cjs`, `link.cjs` and the others that all apps share |
| `node ../../tools/2x2x3/app_look.cjs DIR` | pictures of every kind of page, to look at |

**Everything at once:** `python3 test/qa.py [live]`. **One cube to read:** `node test/show.mjs beginner 7`.
