# Bandaged 5x5

Page: https://boaznahum.github.io/cubes-solutions/guides/bandaged-5x5/ (draft, on branch `claude/band-cube`; not on `main` until Boaz has seen it).

A 5x5 cube in which some pieces are joined in pairs by one long tile. Boaz bought it in December 2026; no product name was found. The Rubik's wiki [Bandaged Cube](https://rubiks.fandom.com/wiki/Bandaged_Cube) page covers bandaged cubes in general (the BiCube; "a bunch of 4x4 and 5x5 mods"), but not this one.

## What the photo shows, and what is assumed

- Boaz's photo (2026-12-19, scrambled) shows two long tiles. With the scheme yellow top, white bottom, blue front, green back, red right, orange left, they are: the right face's top edge middle + the T-centre under it, and the top right-back corner + the edge half under it (tiles on both the right and back faces).
- Boaz: "two rows on each face are banded" (the photo had them at the bottom of his view).
- **Assumed (`BARS` in `model.py`):** every top corner is joined to the edge half under it, and every top edge middle to the T-centre under it: 8 long tiles. So when solved, the top two layers turn only together. Stated on the page and in this file. **Not confirmed: ask Boaz for photos of all six faces.** If the layout differs, the edge sequences need a new search (the X- and T-centre lifts only need their turns to stay legal).
- Also assumed: the long tiles join pieces only of the two kinds seen (corner + edge half, edge middle + T-centre).

## Facts the model checks (`python3 model.py`)

- A long tile always lies across exactly one outer cut (between an outer layer and the layer next to it). So two-layer turns (`Rw`, …) and middle-layer turns (`M`, `E`, `S`) are never blocked, wherever the tiles are (all 48 places checked).
- Every sequence on the page moves exactly three pieces and puts everything else back, and none of its turns is blocked when the frame is solved (18 sequences, 8 of them also backwards).
- Parity: `d'` turns the four low edge halves round (an odd permutation) and moves no frame piece; the page's parity case (front low halves swapped) is fixed by `d'` then Q.
- The whole method solves 200 random legal scrambles (`Solver`), and 100 more choosing step 2's sequences only by the page's colour rules (`ReaderSolver`: "yellow down → A, yellow facing you → B", "white facing left → V", …).
- Step 1 uses the 3x3 beginner guide's own solver (`../beginner-3x3/model.py`), with every face turn made wide. That solver fails on some held-turned starts, so the model first turns the cube so its centres are home.

## The method

1. **Frame**: the 3x3 beginner guide with two-layer turns. Ends yellow on top, all long tiles home.
2. **Edge halves**, bottom as the store. 2a top (A, B, C and their mirrors), 2b bottom (V and mirror), 2c the 4 low halves (Q; parity `d'`). The upper halves of the upright edges are joined to the top corners, so they are already in place.
3. **X-centres**, lifted from the bottom: top (XU), then each side held in front (XFR, XFL, XUR, XUL). A lift done backwards drops a piece to the bottom. The bottom comes out by itself.
4. **T-centres** the same way (TU; TFR, TFL, TFD). Each side's upper T-centre is joined to its edge middle.

About 650 to 1000 turns per solve in the model.

## Files

- `model.py`: sticker model, moves, long tiles, the sequences (`TOOLS`, `TOOL_CYCLE`, `CHECKS`), the solvers and the checks.
- `figures.py`: draws every picture in `img/` (cube from front, right and above, with its bottom face under it as seen when tipped up), including the cheat sheet's `cheat-*.svg` and `icon.svg`. Run `python3 figures.py`, then bump `?v=` on the pages.
- `cheat-sheet.html`: every sequence on one page; passes `tools/cheat-sheet-fit.js`.

## Open (2026-12-19)

- Photos of all six faces, to confirm the layout of the long tiles.
- Not yet tried on the real puzzle.
- The method is long (it moves pieces three at a time). Shorter ways may exist once the layout is known.
