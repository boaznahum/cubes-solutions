# Redi Barrel: guided

The app of the guide [`guides/redi-barrel`](../../guides/redi-barrel/). The plan: [`tools/redi-barrel/PLAN.md`](../../tools/redi-barrel/PLAN.md), lines 10 to 14.

| File | What it does |
| --- | --- |
| `src/barrel.js` | the barrel: 20 pieces, the turns, what a reader sees of a place (shape, colour, where the flat end looks). The same as the guide's `model.py` |
| `src/engine.js` | **the solution**: the guide's three steps and nothing else, with only what a reader sees |
| `src/recipe.js` | the seven recipes of the guide |
| `cubes.json`, `src/bank.js` | the ten ready barrels (made by `build/bank.mjs`), and Scramble |
| `src/legal.js` | what the reader enters for each place (shape, colour, where the flat side looks) -> the barrel, or the reason why there is no such one |
| `src/guide.js` | the solution as pages: what is said, turned and marked on each one |
| `src/shape.js` | the shape of the pieces, the same as the guide's `barrel.py`: each is a cone from the middle to its own field of the surface |
| `src/render.js`, `src/look.js` | the barrel drawn with WebGL: plastic, seams, outlines, what is hidden (back, bottom); its colours |
| `src/draw.js`, `src/pace.js` | the barrel in a canvas of the page: outlines, grey pieces, the turns, which piece is tapped; the times |

## The tests

| Command, in this folder | What it checks |
| --- | --- |
| `python3 test/solve.py [HOWMANY]` | the same answers as the guide's solver in Python on 2,000 scrambles: each place seen the same, each turn, case and hold |
| `python3 test/solve.py broken` | twelve engines with a fault in them: each one is found |
| `node build/bank.mjs check` | the ready barrels are solved and use every case; 500 scrambles are solved |
| `node test/legal.mjs` | 1,500 barrels are found again from what one sees of them, in all 8 ways to hold them, also half entered; spoiled ones are refused with the reason |
| `node test/script.mjs` | every page of 610 solutions: it follows the one before, and its sentences are true. `show [SEED]` prints one solution |
| `python3 test/turns.py [DIR]` | all 16 turns (8 corners, both ways) at 0, 30, 60, 90 and 120 degrees, and from mixed barrels: at each point of the picture the same piece as in the guide's own drawing. With DIR also the pictures, to look at |
| `node test/play.cjs` | the drawing plays a whole solution and ends as the barrel does; stopping; a tap finds its piece |

The browser tests need `NODE_PATH=$(npm root -g)`. To look at by hand: serve the repository (`python3 -m http.server`) and open `apps/redi-barrel/test/turns.html#play`, `#sides`, `#U` or `#D`.
