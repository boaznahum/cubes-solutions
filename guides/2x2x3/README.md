# 2x2x3 Tower Cube: Beginner's Method

Page (when it is published): https://boaznahum.github.io/cubes-solutions/guides/2x2x3/

A 2x2 tower, three layers high: 8 corners, 4 middle pieces, no centres. The layers (`U`, `E`, `D`) turn by quarter turns, the sides (`R2`, `L2`, `F2`, `B2`) only by half turns. 241,920 positions.

**Status:** the plan, with the sources and all choices made without Boaz, is [`tools/2x2x3/PLAN.md`](../../tools/2x2x3/PLAN.md). Boaz hasn't seen the story yet. Not tried on the real puzzle. There are no photos of it, so all pictures are drawn and none stands at the top of the page.

## The story

| Step | Starts from | Goal | Sequence |
| --- | --- | --- | --- |
| 1. White on top | any cube | four whites on top; the sides and the middle layer don't matter | `R2`, and `R2 D R2` for the last white |
| 2a. The first layer, the white one | Step 1 | on each side the two top stickers in one colour | `R2 U R2 U' R2 F2 U' F2 U F2`, once or twice |
| 2b. The last layer, the yellow one | 2a, the cube turned over (`z2`) | the same for the yellow layer | the same |
| 3. The middle layer | Step 2 | solved | `(R2 U2) ×3`, at most three times |

- **No parity case.** Every order of the corners goes with every order of the middle pieces.
- **Step 2** swaps the two top corners on the right, and the layer ends a quarter turn further. It mixes the middle pieces, so they come last.
- **Step 3:** `U` until the corners match. A middle piece **fits** when both its colours are those of the corners above and below it. Turn `E` until one fits; then count:

| They fit | Hold it so | Do |
| --- | --- | --- |
| two, side by side | on the left | `(R2 U2) ×3`: solved |
| two, across | back left and front right | `F2 (R2 U2) ×3 F2`: solved |
| one | back left | `(R2 U2) ×3`: two fit |
| none | any side | `(R2 U2) ×3`, and count again |

- **The first position of the middle layer where a piece fits has the most** (true in all positions), so the reader needn't look at all four.
- **Advanced:** two corners across in one go, `R2 U2 F2 U R2 U2 F2 U' R2 U2 F2`; three middle pieces in a circle, `R2 U D' F2 U' D`, once or twice.

## Files

- `model.py`: the puzzle, `CHECKS`, and a solver with the words of the page; solves all positions in about 10 seconds on 4 cores.
- `figures.py`: all pictures in `img/`. Each picture with more than one cube has a phone file and a `-wide` one. Never change an SVG by hand.
- `index.html`: the moves of each case have `data-case`, read by `tools/2x2x3/all_cases.py`, which solves mixed cubes from the page alone.
- `cheat-sheet.html`, and `cheat-sheet-bw.html`, made by `tools/2x2x3/bw_sheet.py`.

```
cd guides/2x2x3 && python3 model.py && python3 figures.py
python3 tools/2x2x3/all_cases.py
python3 tools/2x2x3/bw_sheet.py
```
