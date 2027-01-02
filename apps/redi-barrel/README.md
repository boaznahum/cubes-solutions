# Redi Barrel: guided

The app of the guide [`guides/redi-barrel`](../../guides/redi-barrel/). The plan: [`tools/redi-barrel/PLAN.md`](../../tools/redi-barrel/PLAN.md), lines 10 to 14.

| File | What it does |
| --- | --- |
| `src/barrel.js` | the barrel: 20 pieces, the turns, what a reader sees of a place (shape, colour, where the flat end looks). The same as the guide's `model.py` |
| `src/engine.js` | **the solution**: the guide's three steps and nothing else, with only what a reader sees |
| `src/recipe.js` | the seven recipes of the guide |
| `cubes.json`, `src/bank.js` | the ten ready barrels (made by `build/bank.mjs`), and Scramble |

## The tests

| Command, in this folder | What it checks |
| --- | --- |
| `python3 test/solve.py [HOWMANY]` | the same answers as the guide's solver in Python on 2,000 scrambles: each place seen the same, each turn, case and hold |
| `python3 test/solve.py broken` | twelve engines with a fault in them: each one is found |
| `node build/bank.mjs check` | the ready barrels are solved and use every case; 500 scrambles are solved |
