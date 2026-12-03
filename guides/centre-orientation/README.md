# Centre Orientation

Page: https://boaznahum.github.io/cubes-solutions/guides/centre-orientation/

A technique page, not one puzzle: how to orient the centres on any 3x3-type puzzle whose centres show which way they're turned (picture cubes, arrows cubes, supercubes, the 3x3 Octahedron). Five centres are oriented while solving the layers, by simple logic; the last one is fixed with one sequence.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page: the 180° fact, why, four steps |
| `model.py` | A 3x3 that tracks centre turns; checks every sequence and claim on the page |
| `figures.py` | Draws `img/top.svg`, `img/fix-side.svg`, `img/last.svg` and `img/icon.svg` (arrows-cube style) |

## The page

Lead fact: if five centres are right, the sixth is right or 180° off, never 90°. It holds for a 3x3 mechanism where every centre's turn is visible and all other pieces are solved.

1. Why only 180°: each quarter turn turns one centre 90° and makes an odd corner swap, so centre quarter turns and corner swap parity change together.
2. Top centre and top edges first, oriented; no corners yet.
3. Side centres: park the top edge, turn the side, bring it back: `R2 D R D' R2` (middle move `R2` for 180°, `R'` for the other way). It moves the top corners on R, so it comes before them.
4. Solve the rest; a sequence keeps a side centre if it turns that face as far back as forward.
5. Last centre: `(U R L U2 R' L') ×2` if it's 180° off.

`model.py` also checks some common algorithms' effect on centres (beginner sequences, Sune, T-perm, U-perm), which isn't on the page now.

## Assumptions

- A normal 3x3 mechanism; "right" means as in the solved puzzle.
- No slice moves (they move centres; the model doesn't cover them). Whole-cube turns are fine.

## Open items

- Other cases, later: centres you can't see, more than one centre off, puzzles that aren't a plain 3x3 inside.
- Photos of the other puzzles this is for, and a "puzzles this works for" list.
