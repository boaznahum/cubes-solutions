# Skewb

Page: https://boaznahum.github.io/cubes-solutions/guides/skewb/

The standard Skewb: 8 corners and 6 centres; each turn goes round one corner and moves half the puzzle. Boaz asked for a beginner's method built on the sledgehammer ("Sarah's / 2 sledges", 2026-12-16) and sent three photos of his puzzle, scrambled, on a wooden table.

## The method on the page

1. **White layer** (white on top): hold the white centre on top; put in each white corner at the top front right slot with the bottom turns `FR`, `FL`, `BR`. Six cases (`INSERTS` in `model.py`), plus `FR` to take out a corner that sits on top wrong or twisted.
2. **Top corners** (turn over: white down): the sledgehammer `R' L R L'`. No yellow up: the two yellows facing the same way go on the right, sledgehammer. Two up: twisted corner at front right with yellow facing you, sledgehammer, then the first case.
3. **Centres**: 3a the centre cycle `S y2 S y2` (back -> top -> front) with the yellow centre at the back; 3b the side cycle `S y' S y2 S y' H` (left -> front -> right; top and back stay), or the same with `y` for the other way. Hold a right side centre at the back; if none is right, one side cycle leaves exactly one right.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page |
| `model.py` | Sticker model, the page's notation, the step rules as code, and `CHECKS`: every sequence and claim, all 540 states after Step 1 for Steps 2 and 3, 2000 random scrambles for Step 1, 500 full solves |
| `figures.py` | Draws `img/*.svg` and writes `anim.js` (three players: Step 2, centre cycle, side cycle) from `model.py`. Arrows are built from the model's rotation and checked (`check_arrows`). Never edit the SVGs or `anim.js` by hand |

## Assumptions

- A standard Skewb: a turn is a third of a turn round a corner and moves that corner, its 3 neighbours and 3 centres. Turn direction: clockwise looking at the corner (the same rotation as the Polaris Cube model, which was checked on a real puzzle).
- Colours as on the other pages: U yellow, D white, F blue, B green, R red, L orange. Boaz's photos agree (white opposite yellow; orange next to white, green and yellow); his puzzle's full scheme was not read from the photos.
- Centres have no orientation.
- `y` turns the whole puzzle like the top face clockwise (front goes left), as on the 3x3 pages.

## Open items

- **Photo:** none on the page yet. `rembg` (`isnet-general-use`) could not cut Boaz's three photos out of the wooden table: parts of the puzzle came out faded or missing. Asked Boaz (2026-12-16) for a photo on a plain background with nothing else in the frame.

- **Credit:** the page names the method ("the usual beginner's method ... often taught as the beginner part of Sarah's method") but links no video or page. Ask Boaz which source he learned from and link it in the opening credit.
- The rules and the two centre sequences were worked out from the model, not taken from a source. Nobody has solved a real Skewb from the page yet.
