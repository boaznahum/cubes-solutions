# Star Square-1

Page: https://boaznahum.github.io/cubes-solutions/guides/star-square-1/

A Square-1 variant with a six-pointed star face: 6 pieces per layer and one slice through the centre. It's sold as a "Star" or "Hexagonal" Square-1.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The solution page: notation, 4 steps, practice |
| `model.py` | The puzzle model; asserts what every sequence on the page does |
| `figures.py` | Draws `img/notation.svg`, `img/slice.svg`, `img/walkthrough.svg`, `img/step1.svg` … `img/step4.svg` (walkthrough is computed from `model.py`) |
| `img/photo.jpg` | Boaz's puzzle (used on the main page card) |

## Assumptions (from one photo, not yet checked on the puzzle)

- 6 equal 60° pieces per layer, so the puzzle can't change shape.
- Layers turn in 60° clicks.
- The slice turns the right half 180° and swaps 3 top pieces with 3 bottom pieces.
- The centre disc turns with the slice. Sequences with an even number of `/` leave it as it was.
- No middle layer that changes during a solve.

## The sequences (all in `model.py`)

| Name | Moves | Effect |
| --- | --- | --- |
| Exchange | `/ U /` | top LB goes down to bottom RF; bottom RB comes up to top LF |
| A | `/ D / U' D' / U /` | swaps top RF↔LF and bottom RF↔LF |
| Top 3-cycles | `A U' A U`, `A U A U'` | three top pieces, bottom unchanged |
| Bottom 3-cycles | `A D' A D`, `A D A D'` | three bottom pieces, top unchanged |
| P (parity) | `U' D / D2 / D' / U / D2 / D / D2 / D2 /` | swaps top RF↔LF only |

## Open items

- Check the assumptions on the real puzzle: clicks per turn, number of bottom pieces, and how the disc behaves.
- If a middle layer turns out to matter, add it to the model and to Step 4.
