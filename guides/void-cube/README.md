# Void Cube

Page: https://boaznahum.github.io/cubes-solutions/guides/void-cube/

A 3x3 with no centres (the centres are holes). It solves like a 3x3 with the colours read from the corners, except for one parity: two last-layer corners (or two edges) swapped.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page: the steps (links to the 3x3 beginner guide), the parity problem, the fix (one E, then repeat Steps 3 to 6, with how to do E), Ruwix's one-sequence algorithm |
| `model.py` | Corners and edges only; face moves, `M` and `E`. Checks every move and claim on the page |
| `figures.py` | Draws `img/problem.svg`, `img/e-move.svg`, `img/e-after.svg`, `img/choices.svg`, `img/example.svg`, `img/ruwix.svg` and `img/icon.svg` from `model.py` states |

## The page

- Layout (Boaz's choice, 2026-12-16): goal first; "The steps" is only the list of the six beginner-guide steps with links, plus the cross order (Step 1), "side colour = bottom row" (Step 3), and at Step 5 a pointer to the parity. Then "The parity problem" (picture and a short why), then "The fix": one `E`, repeat Steps 3 to 6 (linked to the list at the top), a warning not to turn the middle layer again, and the E-move pictures. Middle-layer moves are not repeated on this page.
- `model.py` `check_beginner_guide` loads the beginner model and checks all its sequences do the same to corners and edges, the cross order (mirror order takes no corners), Step 4b with or without parity, and Step 5's outcomes.

- Why: face quarter turns make an odd swap of corners and of edges together; a middle-layer quarter turn swaps edges only, and on a Void Cube there are no centres to show it.
- Fix (Boaz's choice, 2026-12-14: E, not M, because E keeps the bottom face where it is): white face down, one `E`, then repeat Steps 3 to 6. `E'` also works; `E2` doesn't; `M` works but moves bottom pieces.
- `model.py` checks the fix end to end: from two swapped front top corners, `E`, then 5 middle-layer inserts, then a search with ordinary last-layer algorithms (U, Sune, `F R U R' U' F'`, T-perm) reaches every face one colour.

## Assumptions

- A normal 3x3 mechanism without centres; colours as in cubesolve and the beginner guide (BOY scheme): U yellow, D white, F blue, R red, L orange, B green. Boaz chose blue in front on 2026-12-15, to match cubesolve and the guides he uses.
- "Solved" means every face one colour; the whole cube's turn doesn't matter.

## Open items

- One-sequence alternative: `M U M U' M' U' M' U2 M U'` from https://ruwix.com/twisty-puzzles/void-cube/ (in a roofpig animation on the page; Boaz pointed to it, 2026-12-14). Checked in `model.py` (`check_ruwix`).
- Boaz's own version, `M' U M' U' M U' M U2 r U R' U' M U R U' R' U'`, said to come from https://www.speedsolving.com/threads/just-an-idea-2-cycles.2516/post-28158, does not check out as typed: its middle-layer turns cancel, so it can't change the parity; on a solved cube it cycles 5 edges (UL, UB, UR, DF, DB). The thread is behind a bot check, so it couldn't be compared. It's linked from the page but not listed.

- The earlier work in Boaz's `cubesolve` repository (Void Cube mode, branch `claude/gallant-cray-yuo43i`) uses the same E fix.
