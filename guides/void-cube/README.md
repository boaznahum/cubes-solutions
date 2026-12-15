# Void Cube

Page: https://boaznahum.github.io/cubes-solutions/guides/void-cube/

A 3x3 with no centres (the centres are holes). It solves like a 3x3 with the colours read from the corners, except for one parity: two last-layer corners (or two edges) swapped.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page: solving it with the 3x3 beginner guide (what changes without centres), why the parity happens, the E move, the fix, middle-layer moves, Ruwix's one-sequence algorithm |
| `model.py` | Corners and edges only; face moves, `M` and `E`. Checks every move and claim on the page |
| `figures.py` | Draws `img/problem.svg`, `img/e-move.svg`, `img/e-after.svg`, `img/choices.svg`, `img/example.svg`, `img/inserts.svg`, `img/ruwix.svg`, `img/cross-order.svg` and `img/icon.svg` from `model.py` states |

## The page

- Solving (Boaz's choice, 2026-12-14: link to `../beginner-3x3/` and list only what changes, rather than a full Void Cube walkthrough): Step 1 cross edges in the right order (white up, blue front: orange right, green back, red left; a white corner shows the order); turn the middle layer back in Step 1's E trick, or the parity follows; Step 2 corners between their cross edges; from Step 3 a side's colour is its bottom row; the parity shows at Step 5 (2 corners swapped, or none in place). `model.py` `check_beginner_guide` loads the beginner model and checks all its sequences do the same to corners and edges, the cross order (mirror order takes no corners), Step 4b with or without parity, and Step 5's outcomes.

- Why: face quarter turns make an odd swap of corners and of edges together; a middle-layer quarter turn swaps edges only, and on a Void Cube there are no centres to show it.
- Fix (Boaz's choice, 2026-12-14: E, not M, because E keeps the bottom face where it is): bottom face down, one `E`, re-solve the 4 middle edges, finish the last layer as usual. `E'` also works; `E2` doesn't; `M` works but moves bottom pieces.
- `model.py` checks the fix end to end: from two swapped front top corners, `E`, then 5 middle-layer inserts, then a search with ordinary last-layer algorithms (U, Sune, `F R U R' U' F'`, T-perm) reaches every face one colour.

## Assumptions

- A normal 3x3 mechanism without centres; colours as in cubesolve and the beginner guide (BOY scheme): U yellow, D white, F blue, R red, L orange, B green. Boaz chose blue in front on 2026-12-15, to match cubesolve and the guides he uses.
- "Solved" means every face one colour; the whole cube's turn doesn't matter.

## Open items

- One-sequence alternative: `M U M U' M' U' M' U2 M U'` from https://ruwix.com/twisty-puzzles/void-cube/ (in a roofpig animation on the page; Boaz pointed to it, 2026-12-14). Checked in `model.py` (`check_ruwix`).
- Boaz's own version, `M' U M' U' M U' M U2 r U R' U' M U R U' R' U'`, said to come from https://www.speedsolving.com/threads/just-an-idea-2-cycles.2516/post-28158, does not check out as typed: its middle-layer turns cancel, so it can't change the parity; on a solved cube it cycles 5 edges (UL, UB, UR, DF, DB). The thread is behind a bot check, so it couldn't be compared. It's linked from the page but not listed.

- The page credits no outside source: it came from Boaz's questions to Claude. If the method came from a video or site, add it to the credit.
- The earlier work in Boaz's `cubesolve` repository (Void Cube mode, branch `claude/gallant-cray-yuo43i`) uses the same E fix.
