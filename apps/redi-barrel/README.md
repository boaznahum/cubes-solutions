# Redi Barrel: guided

The app of the guide [`guides/redi-barrel`](../../guides/redi-barrel/). The plan: [`tools/redi-barrel/PLAN.md`](../../tools/redi-barrel/PLAN.md), lines 10 to 14. What the app does where the guide leaves a choice: [`PLAN.md`](PLAN.md).

| File | What it does |
| --- | --- |
| `src/barrel.js` | the barrel: 20 pieces, the turns, what a reader sees of a place (shape, colour, where the flat side of a corner looks). The same as the guide's `model.py` |
| `src/engine.js` | **the solution**: the guide's three steps and nothing else, with only what a reader sees |
| `src/page.js`, `src/recipe.js` | the recipes, read from the guide's page (`data-case`); the numbers of its words, so that a change is seen |
| `cubes.json`, `src/bank.js` | the twelve ready barrels (made by `build/bank.mjs`), and Scramble |
| `src/legal.js` | what the reader enters for each place (shape, colour, where the flat side looks) -> the barrel, or the reason why there is no such one |
| `src/guide.js` | the solution as pages: what is said, turned and marked on each one |
| `index.html`, `src/app.js` | the page, its looks, and all its buttons |
| `src/hand.js` | by hand: what can lie in a place, the four pages, their drawings and words (`../shared/byhand.js` is the page itself) |
| `src/signs.js`, `src/arrows.js`, `src/view.js` | the tick, the cross and the lock; the arrows before a turn; which hidden sides a page needs, and where the barrel stands |
| `src/way.js`, `src/link.js`, `src/moves.js`, `src/lesson.js` | Beginner and Advanced; the addresses of steps; the list "Moves"; the Tutorial |
| `src/he.js`, `src/words.js` | the Hebrew of every sentence; of the rest of the page |
| `src/version.js`, `src/notes.js` | the version and what is new in it |
| `src/shape.js` | the shape of the pieces, the same as the guide's `barrel.py`: each is a cone from the middle to its own field of the surface |
| `src/render.js`, `src/look.js` | the barrel drawn with WebGL: plastic, seams, outlines, what is hidden (back, bottom); its colours |
| `src/draw.js`, `src/pace.js` | the barrel in a canvas of the page: outlines, grey pieces, the turns, which piece is tapped; the times |

## The tests

| Command, in this folder | What it checks |
| --- | --- |
| `python3 test/qa.py [live]` | **all of it**, the shared tests too, four at a time |
| `python3 test/stress.py [HOWMANY]` | the same answers as the guide's solver in Python on 2,000 scrambles: each place seen the same, each turn, case and hold |
| `python3 test/stress.py broken` | sixteen engines with a fault in them: each one is found |
| `node build/bank.mjs check` | the ready barrels are solved and use every case; 500 scrambles are solved |
| `node test/legal.mjs` | 1,500 barrels are found again from what one sees of them, in all 8 ways to hold them, also half entered; spoiled ones are refused with the reason |
| `node test/script.mjs` | every page of 610 solutions: it follows the one before, and its sentences are true. `show [SEED]` prints one solution |
| `python3 test/turns.py [DIR]` | all 16 turns (8 corners, both ways) at 0, 30, 60, 90 and 120 degrees, and from mixed barrels: at each point of the picture the same piece as in the guide's own drawing. With DIR also the pictures, to look at |
| `node test/hebrew.mjs`, `lesson.mjs`, `moves.mjs`, `link.mjs`, `page.mjs`, `hand.mjs` | the Hebrew; what the Tutorial says is true; the arrows of the list; the links; the guide's marks and words; what can be entered |
| `node test/hand.cjs`, `narrow.cjs`, `one_voice.cjs`, `live.cjs`, `update.cjs` | in the page: a barrel tapped in; small phones; only the recorded voice; four screens; an open page when a new version comes |
| `node test/comments.cjs [NUMBER]` | issue by issue |
| `node test/play.cjs` | the drawing plays a whole solution and ends as the barrel does; stopping; a tap finds its piece |

Pictures of every kind of page: `node tools/redi-barrel/app_look.cjs DIR [he] [320x568]`, from the root. The browser tests need `NODE_PATH=$(npm root -g)`. To look at by hand: serve the repository (`python3 -m http.server`) and open `apps/redi-barrel/test/turns.html#play`, `#sides`, `#U` or `#D`.

## The voice

146 sentences in each language, one clip each, in `voice/` and `voice/he/`. A new or changed sentence:

1. `node build/voice_list.mjs en > LIST`, then from `tools/bandaged-5x5/video/`: `PAID_VOICE=redi-barrel:CHARACTERS python3 voice_clips.py LIST ../../../apps/redi-barrel/voice`. They come out too quiet: `python3 ../2x2/build/voice_level.py $PWD/voice/FILE.m4a ...`, only the new ones, and once.
2. `node build/voice_list.mjs he > LIST`, then `PAID_VOICE=redi-barrel:CHARACTERS python3 ../skewb/build/voice_he_clips.py LIST voice/he`. Words that can be read in two ways: `ONLY` in `src/he.js`.
3. `node build/voice_list.mjs index`, then `python3 build/voice_check.py` (with `--again`, paid: new takes of the faulty ones). In the page: `node test/real_voice.cjs`.

A sentence that another app has already: copy its clip, the file has the same name.
