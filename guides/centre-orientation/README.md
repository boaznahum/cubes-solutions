# Centre Orientation

Page: https://boaznahum.github.io/cubes-solutions/guides/centre-orientation/

A technique page, not one puzzle: how to orient the centres on any 3x3-type puzzle whose centres show which way they're turned (picture cubes, arrows cubes, supercubes, the 3x3 Octahedron). Five centres are oriented while solving the layers, by simple logic; the last one is fixed with one sequence.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page: the rule, five steps, the algorithm table |
| `model.py` | A 3x3 that tracks centre turns; checks every sequence and claim on the page |
| `figures.py` | Draws `img/fix-side.svg` and `img/icon.svg` (arrows-cube style) |

## The method

1. The rule: a centre turns only when its own face turns, 90° per quarter turn.
2. Top centre and top edges (U), oriented correctly; no corners yet.
3. Side centres: park the top edge, turn the side, bring it back: `R2 D R D' R2` (middle move `R2` for 180°, `R'` for the other way). Top centre and top edges stay; it moves the top corners on R, so it comes before them.
4. Top corners, then turn the cube over (first layer at the bottom). Middle layer: beginner sequences turn each side as far back as forward, so they're safe.
5. Last layer: check each algorithm by counting quarter turns per side face. Of the ones on the page, only the U-perm `R2 U R U R' U' R' U' R' U R'` turns a side centre (R, 90° anticlockwise).
6. Last centre (now on top): right or 180° off; fix with `(U R L U2 R' L') ×2`.

## Assumptions

- A normal 3x3 mechanism; "right" means as in the solved puzzle.
- No slice moves (they move centres; the model doesn't cover them). Whole-cube turns are fine.

## Open items

- Boaz's own way of orienting while solving: compare with the steps above.
- Photos of the other puzzles this is for, and a "puzzles this works for" list.
