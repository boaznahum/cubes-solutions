# Void Cube

Page: https://boaznahum.github.io/cubes-solutions/guides/void-cube/

A 3x3 with no centres (the centres are holes). It solves like a 3x3 with the colours read from the corners, except for one parity: two last-layer corners (or two edges) swapped.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page: why the parity happens, the E move, the fix, middle-layer moves |
| `model.py` | Corners and edges only; face moves, `M` and `E`. Checks every move and claim on the page |
| `figures.py` | Draws `img/problem.svg`, `img/e-move.svg`, `img/e-after.svg`, `img/choices.svg`, `img/example.svg`, `img/inserts.svg` and `img/icon.svg` from `model.py` states |

## The page

- Why: face quarter turns make an odd swap of corners and of edges together; a middle-layer quarter turn swaps edges only, and on a Void Cube there are no centres to show it.
- Fix (Boaz's choice, 2026-12-14: E, not M, because E keeps the bottom face where it is): bottom face down, one `E`, re-solve the 4 middle edges, finish the last layer as usual. `E'` also works; `E2` doesn't; `M` works but moves bottom pieces.
- `model.py` checks the fix end to end: from two swapped front top corners, `E`, then 5 middle-layer inserts, then a search with ordinary last-layer algorithms (U, Sune, `F R U R' U' F'`, T-perm) reaches every face one colour.

## Assumptions

- A normal 3x3 mechanism without centres; colours: U yellow, D white, F green, R orange, L red, B blue.
- "Solved" means every face one colour; the whole cube's turn doesn't matter.

## Open items

- Boaz pointed to more complicated one-sequence algorithms: https://www.speedsolving.com/threads/just-an-idea-2-cycles.2516/post-28158. The page links them (credit and in The fix) but doesn't list them: this session couldn't open speedsolving.com, so they aren't in `model.py`. To put them on the page, paste them in and add them to the model first.

- The page credits no outside source: it came from Boaz's questions to Claude. If the method came from a video or site, add it to the credit.
- The earlier work in Boaz's `cubesolve` repository (Void Cube mode, branch `claude/gallant-cray-yuo43i`) uses the same E fix.
