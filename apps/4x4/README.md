# 4x4: guided

The app of the guide [`guides/4x4/`](../../guides/4x4/). **So far only the engine (#350): there is no page yet.** How and why: [`PLAN.md`](PLAN.md).

| File | What it does |
| --- | --- |
| `src/engine.js` | **the solution**: the guides' steps and nothing else: centres, pairs, the special cases A and B. It gets no cube that it can turn: only what a reader sees |
| `src/engine3.js`, `page3.js`, `simple3.js` | the 3x3 steps, word for word from `apps/beginner-3x3`. **Never change them here;** `test/like3.mjs` says when the 3x3 app has changed |
| `src/page.js` | reads the cases and their moves from the three guides' pages, by the marks (`data-case`) |
| `src/recipe.js` | the words of the guides that `engine.js` follows as code, as numbers |
| `src/simple.js` | Beginner and Advanced: the short or the long sequence for one flipped pair, and the 3x3 app's own difference |
| `src/cube.js` | 96 squares and the turns: `R` the outer layer, `r` only the one next to it, `Rw` both |
| `src/solve.js` | a whole solution, for the tests, the ready cubes and Scramble |
| `src/scramble.js` | "Scramble a cube": any, or with the special cases that are wanted |
| `src/words.js` | every sentence of the 4x4's own part, English and Hebrew side by side |
| `index.html`, `src/app.js` | the page: first screen, ready cubes, Scramble, "My cubes", the guiding. From the 3x3 app; still missing: voice, free play, colours by hand, photos |
| `src/guide.js` | the solution as pages: what is said, turned and outlined; data, without a page. After A and B it goes back to an earlier step, and the bar of steps with it |
| `src/way.js`, `link.js` | the change between Beginner and Advanced; links: `#ready=d01&step=A&way=advanced` |
| `src/render.js`, `look.js` | the realistic cube. The look is the guides' (`guides/big-cubes/look.json`; `node build/look.mjs`), the shapes are those of `tools/big-cubes/cube3d.py` |
| `src/spot.js` | where things are in the picture: the cube is 3 wide, as in the 3x3 app, so view and arrows are the same |
| `src/draw.js`, `arrows.js`, `view.js`, `signs.js`, `moves.js` | from the 3x3 app, for four layers: an outline can be one piece, a pair counts as one |
| `src/text.js`, `he3.js` | the words of the page; the Hebrew of the 3x3 steps, from the 3x3 app |
| `cubes.json`, `src/bank.js` | the ready cubes, made by `build/bank.mjs`. An id never changes |

**The marks in the pages** `guides/4x4/` and `guides/big-cubes/`: `tools/4x4/marks.py`. They stand round the `<code>`, not on it, because the checks of these guides look for a plain `<code>`.

## Good to know

- **A** (one pair flipped) comes up in half of all cubes, **B** (two corners to swap) too, never twice.
- **With A, Beginner and Advanced always meet the opposite about B**: when B comes after the short sequence, it doesn't after the long one. Without A both meet the same.
- After "no corner in its place" a 3x3 has always one corner right. A 4x4 can also have two (then B), or none once more.
- A centre can be whole by chance on a side where its colour doesn't belong. Then it comes apart again.

Turns on average, 2,000 mixed cubes (`test/stress.py 1 2000`), turns of the whole cube not counted. In brackets: the same cubes by `tools/4x4/solve_test.py`. The app needs 10 less for the centres, because it looks for the row that brings the most and the piece with the fewest turns (`PLAN.md`, section 3), and 7 more for the pairs, because it rather turns one outer layer than the whole cube to bring an edge to the front left (150 cubes).

| | no case | only A | only B | A and B | all | centres and pairs |
| --- | --- | --- | --- | --- | --- | --- |
| Beginner | 356 (362) | 458 (461) | 388 (390) | 485 (491) | 422 (426) | 223 (229) |
| Advanced | 355 (362) | 367 (372) | 386 (390) | 400 (407) | 377 (383) | 223 (229) |

## Tests

```
python3 test/qa.py                     # all of them, before every push: about a minute. With the QA's own test, tools/4x4/qa_engine.py
python3 test/stress.py SEED N          # the solution on N mixed cubes in both ways; guides/4x4/model.py turns them, a referee looks after every case
python3 test/stress.py SEED N pairs    # only centres and pairs
python3 test/stress.py broken          # is that test strict? 53 spoiled pages must be found
python3 test/cube_model.py             # every turn against the guide's model
node test/page.mjs                     # the guides' words are the known ones
node test/like3.mjs                    # the 3x3 steps are the 3x3 app's: the same files, the same turns
node test/words.mjs [all]              # every answer of the engine has its sentence, in both languages; all: print them
node test/guide.mjs [N]                # the pages have the engine's turns, each text has its Hebrew, also after a change of the way
node test/screen.cjs [FOLDER]          # the page in a browser, after qa.py: three sizes, two languages, whole runs, the bar going back; about a minute. FOLDER: pictures
node test/covered.cjs [FOLDER|control] # does a button ever lie on the cube? Whole solutions in eight sizes, a minute; control: the same without the rule, must find faults
node test/live.cjs [FOLDER]            # after a push: the live page opens, scrambles and guides in both languages
node test/look.cjs FOLDER [en|he]      # pictures of the arrows, a turn on its way, the list "Moves", to look at
node test/scramble.mjs                 # each kind of scramble meets what it says
node build/bank.mjs [check]            # make the ready cubes, or check them
node test/ask.mjs < cubes              # the whole solution of many cubes, for other programs: its first lines say how
```

**A guide has changed?** Moves: the app follows by itself; `python3 tools/4x4/marks.py` if a mark got lost. Words: `test/page.mjs` prints them; read them, change `engine.js` if needed, then the number in `recipe.js`.
