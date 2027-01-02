# Big cubes: commutators and edge pairing

A reference page for the 4x4 and every bigger cube: the centres and the edges, until the cube turns like a 3x3. Live: https://boaznahum.github.io/cubes-solutions/guides/big-cubes/

The plan, the sources with file and line, and the photos: [`tools/big-cubes/PLAN.md`](../../tools/big-cubes/PLAN.md).

**The ids `notation`, `commutator`, `centres`, `edges`, `last-edges`, `flipped-edge` and `which-cube` never change:** other guides link to them.

| File | What it is |
| --- | --- |
| `index.html` | The page |
| `model.py` | A cube of any size from 4; every sequence of the page in `CHECKS`; it also reads the page, so a sequence that isn't checked stops it |
| `cheat-sheet.html` | The cheat sheet, one page. `cheat-sheet-bw.html` is made from it: `python3 tools/big-cubes/bw_sheet.py` |
| `figures.py` | Every picture, from states of the model; alone it draws flat cubes, quick to look at. **Before a push run `tools/big-cubes/real3d_guide.py` instead:** the same with the realistic cube |
| `../../tools/big-cubes/figures_on_page.py` | Puts the figures and their captions on the page; run it with a new version after a change of a picture |
| `look.json` | Shape and colours of the realistic cube, measured on the photos of a 4x4 |
| `../../tools/big-cubes/cube3d.py` | Draws it with Blender, any size from 4, also the hidden faces beside it; `look_sample.py` puts it beside the photos |
| `../../tools/big-cubes/solve_test.py` | Centres and edges of mixed cubes by the page's rules alone. A rule changes here and on the page together |
| `../../tools/big-cubes/sequences.py` | What any moves do, on any size; also the sequences of the 4x4 plan |

## Assumptions

- There are photos of a solved 4x4 only. The inside that shows while a layer turns, and the shape of a 5x5 and bigger, are guesses: the same pieces, with dark plastic inside.
- The fixed centre of an odd cube is drawn like the other centre pieces.
