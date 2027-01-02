# 4x4 Cube: Beginner's Method (Reduction)

Page: https://boaznahum.github.io/cubes-solutions/guides/4x4/ (steps 1 and 2 link to [`big-cubes`](../big-cubes/))

The plan, with the source of every sequence and what it was compared with: [`tools/4x4/PLAN.md`](../../tools/4x4/PLAN.md).

| File | What it is |
| --- | --- |
| `index.html` | the page, written by hand |
| `model.py` | what every sequence of the page does, in `CHECKS`. The cube itself is the one of `guides/big-cubes/model.py`. `python3 model.py` (under a second); it fails too when the page has a sequence that isn't in `CHECKS` |
| `figures.py` | every picture, the states from the model. Alone it draws flat cubes, to try a layout; never commit those |
| `cheat-sheet.html`, `cheat-sheet-bw.html` | one printed page each. The second is made from the first by `tools/4x4/bw_sheet.py`: change only the first. Their pictures: `figures.py`, `sheets` (`img/cheat-*.svg`, `img/bw/`) |
| `img/photo.webp` | Boaz's photo 5029 (Drive, folder "4x4"), background removed by `tools/photo-cutout.py --size 900`, without the data of the file |

Tools in `tools/4x4/`:

- `solve_test.py [COUNT] [SEED]`: 2,000 fully mixed cubes, and 400 with the special cases put in, solved by the text of the page, of `big-cubes` and of the 3x3 guide, with colours only (20 seconds). Centres and pairs: `tools/big-cubes/solve_test.py`; the 3x3 steps: `guides/beginner-3x3/model.py`.
- `real3d_guide.py [NAME ...] [--store FOLDER]`: **makes the pictures of the page,** with the realistic cube of `big-cubes` in the place of the flat one. Run it instead of `figures.py`. All of them: some five minutes in two parts at the same time, each with half of the names and the same `--store`; then nothing is drawn twice.
- `look.cjs`: pictures, or the page at a heading, as on a phone or a computer, light or dark; `look.cjs FOLDER print`: both cheat sheets as they print.
- `bw_sheet.py`: makes `cheat-sheet-bw.html`. Run it after every change of `cheat-sheet.html`.
- `qa_model.py`: the QA's own engine, which reads the sequences from the page.

## Sources

- The method and both special cases: Boaz's [cubesolve](https://github.com/boaznahum/cubesolve) at `fe71fab2`, only read. A short: `EdgeSliceParity.py`, lines 139 to 156 (there from the left side, `l'`). A long: lines 158 to 182. B: `CornerSwapParity.py`, lines 89 to 116.
- The last `U2` of B: [Ruwix, big cubes](https://ruwix.com/twisty-puzzles/big-cubes-nxnxn-solution/).
- Centres and pairs: the guide `big-cubes`. The 3x3 part: the guide [`beginner-3x3`](../beginner-3x3/), linked, never written again.

## What was decided, and why

- **A has the short sequence** `(r' U2) ×4 r'` as the main one; the long one that keeps everything is only under "Advanced", in the guide and in the app (Boaz, 2 January 2027).
- **"Parity"** stands once at each special case, for those who search for it. The text says "one pair is flipped" and "two corners to swap".
- **After B only the side colours of the cross and the corners are done again,** not the whole 3x3 part as in cubesolve.
- **The last `U2` of B** is not needed by a reader who goes on with step 4b, because that step turns `U` anyway. It is there because with it only the two pairs move: it also solves two swapped pairs at once.
- **Two long sequences that solve B at once are not on the page,** because each needs its own case and has no pattern (`CornerSwapParity.py`; `model.py` uses them to make the cubes for its test):
  - two diagonal corners: `Rw2 f2 U2 Fw2 U' Rw2 U2 Fw2 U Fw2 R2 U2 F2 Rw2 U` (lines 286 to 330)
  - two corners side by side: `z r2 U2 R' U2 R' U2 R x U2 Rw2 U2 B2 L U2 L' U2 Rw2 U2 z' y'` (lines 334 to 393)

What `solve_test.py` prints for the 2,000 fully mixed cubes: A came up in 50 % of them, B in 50 %, neither ever twice on the same cube. Turns on average, from mixed to solved (the yellow cross with the two sequences of "Advanced"; turns of the whole cube not counted; centres and pairs are 229 of them):

| | no case | only A | only B | A and B | all |
| --- | --- | --- | --- | --- | --- |
| short sequence for A | 362 | 461 | 390 | 491 | 426 |
| long sequence for A | 362 | 372 | 390 | 407 | 383 |

## Assumptions

- The colours of the site: yellow opposite white, blue opposite green, red opposite orange; yellow up and blue in front, red is on the right. Boaz's cube is the same.
- Not tried on the real cube yet.

## Still missing

Nothing of the plan. The list of guides says "Under construction" until the QA says that the guide is final.

**The ids `centres`, `pairs`, `like-3x3`, `flipped-pair` and `corner-swap` never change.**

## The pictures

The list that the QA read on 2 January 2027; all of it is drawn. "The cross to do again" has no picture of its own: it is the "after" of case B.

Realistic, with the cube of `big-cubes`, from the front and right, "Figure N" under each. Grey: doesn't matter. On a phone before and after stand one below the other, small views two beside each other.

| Where | Picture |
| --- | --- |
| Top of the page | photo of Boaz's solved cube (5029: red, blue, yellow), background removed |
| The pieces | one cube, three times: the centre pieces, the edge pairs, the corners in colour, the rest grey |
| Notation | `R`, `r` and `Rw` side by side: the outer layer, the one next to it alone, both. Then `Uw`. The turning layers in colour, with an arrow |
| The story | the goals in a row: mixed, centres, pairs, solved |
| Step 1, centres | goal: all six centres, the rest grey, with the hidden faces beside the cube so that the order of all six colours is seen |
| | one row: the three pieces of the commutator with arrows, before → after. The turns in between are on the page of `big-cubes` |
| Step 2, pairs | goal: centres and pairs, corners grey |
| | one row: slice, flip, slice back, before → after. The turns in between are on the page of `big-cubes` |
| Step 3 | a 4x4 beside a 3x3 in the same state: a pair is one edge, four centre pieces are one centre |
| Case A, how to see it | the top from above, corners grey, only the yellow of the pairs: one up, and three. Beside them what a 3x3 shows: none, two in an L, two in a line, four |
| Case A, short | before: the pair at the top front, outlined → after: the four open pairs outlined, with the hidden faces at the back and the bottom. Between them one picture after each `r' U2` |
| Case A, long | before → after: only that pair has turned over |
| Case B, how to see it | the top from above with the sides folded out: the cross in colour and quiet; two corners in their places, side by side and diagonal, arrows only on the two to swap. Beside them a 3x3: one in its place |
| Case B | before → after: the top front and the top back pair, arrows both ways, the back as a hidden face. One picture after each of the 7 turns |
| | then: the cross with its side colours to do again, and below it everything done |
| | small, beside its sentence: two opposite pairs swapped, the corners right |
| Cheat sheets | a row, one piece, turn an edge round, join a pair, A (how to see it, where to hold it), B (the same); each in colour and with letters |
