# Bandaged 3x3 with long tiles: the app

Under construction (#247 to #249). The common page for all apps: [`../HOW-TO-MAKE-AN-APP.md`](../HOW-TO-MAKE-AN-APP.md).

- **Everything about the cube comes from the guide** when the page opens: `cube.json`, `look.json`, `words.json` in `guides/bandaged-3x3-tiles/`. The method is in `src/engine.js`, and `test/same_solution.py` compares it with `model.py`, turn by turn.
- **Reading photos:** not square by square. `src/real.js` knows all 1,108,800 cubes and finds the one nearest to the six photos. No two look alike (`test/all_cubes.mjs`), so there is no page "Which one is your cube?".
- **Ready cubes:** `cubes.json`, one for each case of the method. `node build/bank.mjs` makes it again.

| Test | What |
|---|---|
| `python3 test/qa.py` | all of these at once, and one test for each issue |
| `test/same_as_guide.py`, `test/same_solution.py` | the cube, its blocked turns and the solution, against `model.py` |
| `test/photos.py`, `test/read_squares.mjs`, `test/wrong_photos.mjs` (parts 0 to 3) | real photos, made-up ones, photos that don't fit |
| `test/mend.mjs`, `test/scramble.mjs`, `test/all_cubes.mjs` | a square put right, scrambles, no two cubes alike |
| `NODE_PATH=$(npm root -g) node test/pages.cjs [OUT] [WIDTH]` | the whole app in a browser, five sizes, both languages |
