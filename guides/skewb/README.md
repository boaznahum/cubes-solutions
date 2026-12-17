# Skewb

Page: https://boaznahum.github.io/cubes-solutions/guides/skewb/

The standard Skewb: 8 corners and 6 centres; each turn goes round one corner and moves half the puzzle. Boaz asked for a beginner's method built on the sledgehammer ("Sarah's / 2 sledges", 2026-12-16) and sent three photos of his puzzle, scrambled, on a wooden table.

## The method on the page

From [Speedcube Australia: How to solve a Skewb in 4 steps](https://www.speedcube.com.au/blogs/speedcubing-solutions/how-to-solve-a-skewb-in-4-steps-easy-to-follow-beginners-steps) (Boaz, 2026-12-17: "the simplest tutorial"). The tutorial shows its moves only as pictures; the page writes them in our notation and with the Polaris words (right down, left down, right up, left up).

1. **White layer** (white on top): each corner goes in at the top front left with the done corners at the back: bring it to the bottom front right (`FL`, `FL'` or `BR'`, `BRING`), `FR` until white faces right, then `FL'`. The last corner: four cases (`LAST`) plus one fix move `FL` or `FL'` (`LAST_FIX`).
2. **Top corners** (white down): the sledgehammer `R' L R L'`. No yellow up: the two yellows facing the same way go on the right. Two up: twisted corner at front right with yellow facing you, then the first case.
3. **Yellow centre**: the centre cycle `S y2 S y2` (back -> top -> front -> back), the Polaris star algorithm, with the yellow centre at the back.
4. **Last centres**: white and yellow left and right (`rz`). None of the other four right: one cycle (then exactly one is right). One right: hold it on the bottom with the top centre the colour of the front corners, one cycle.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page |
| `model.py` | Sticker model, the page's notation, the step rules as code, and `CHECKS`: every sequence and claim, all 540 states after Step 1 for Steps 2 and 3, 3000 random scrambles for Step 1, 500 full solves |
| `figures.py` | Draws `img/*.svg` and writes `anim.js` (three players: Step 2, centre cycle, Step 4) from `model.py`. Arrows are built from the model's rotation and checked (`check_arrows`). Never edit the SVGs or `anim.js` by hand |

## Assumptions

- A standard Skewb: a turn is a third of a turn round a corner and moves that corner, its 3 neighbours and 3 centres. Turn direction: clockwise looking at the corner (the same rotation as the Polaris Cube model, which was checked on a real puzzle).
- Colours as on the other pages: U yellow, D white, F blue, B green, R red, L orange. Boaz's photos agree (white opposite yellow; orange next to white, green and yellow); his puzzle's full scheme was not read from the photos.
- Centres have no orientation.
- `y` turns the whole puzzle like the top face clockwise (front goes left), as on the 3x3 pages.

## Open items

- **Photo:** none on the page yet. `rembg` (`isnet-general-use`) could not cut Boaz's three photos out of the wooden table: parts of the puzzle came out faded or missing. Asked Boaz (2026-12-16) for a photo on a plain background with nothing else in the frame.

- The steps follow the tutorial; the exact case rules for Step 2 and the last-corner fix were worked out from the model. Nobody has solved a real Skewb from the page yet.
