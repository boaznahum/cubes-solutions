# 2x2 Cube: Beginner's Method

Page: https://boaznahum.github.io/cubes-solutions/guides/2x2/

The ordinary 2x2x2: 8 corners, no centres and no edges. Not [Meffert's Pocket Cube](../mefferts-pocket-cube/), which changes its shape.

**Status:** Boaz agreed to the story on 2026-12-27 (#164). The page and both cheat sheets are done, with way A in Step 2 (#165).

## The method in short

The [3x3 guide](../beginner-3x3/) without its edge steps. Three steps, and **no new sequence** for whoever knows the 3x3:

| 2x2 | from the 3x3 guide | Sequences |
| --- | --- | --- |
| 1. White corners, white on top | Step 2 | `R' D' R`; `R' D2 R D`, `D' R' D R`, `D F D' F'` |
| 2. Yellow corners to their places, yellow on top | Step 5 | `U R U' L' U R' U' L`, once or twice |
| 3. Orient the yellow corners | Step 6 | `(R' D' R D) ×2`, once or twice |

What is different from the 3x3:

- **No centres.** No face has a colour of its own before the first corner is there. The first corner decides, and after that the reader compares each corner with a corner beside it (Step 1) or below it (Step 2).
- **Two corners can be swapped,** which can't happen on a 3x3 after its yellow cross. It needs no extra sequence: turning the top changes it into a case of the 3x3 (Step 2, way A).

## The story

### Step 1: the white layer

- **Starts from:** any cube.
- **Goal:** the white layer done on top: four whites up, and on each side the two top stickers in one colour.
- **Matters:** the four white corners. **Doesn't matter:** the four corners without white.
- **Can leave behind:** the yellow corners in any order, turned any way. No parity case.

**The first corner.** Take any corner with white. Hold the cube with its white on top and the corner at the top front left. It is done; the other three follow it.

**The next corner** goes beside it, to the top front right:

1. Look at the front colour of the done corner. **The next corner is the other one with white and that colour.** There is only one.
2. Is it already at the top front right, white up and the two front stickers the same? Then it is done.
3. Is it on top, but wrong? Take it down first: turn the whole cube (`y`) until it is at the top front right, `R' D' R`, and turn the whole cube until a done corner is at the top front left and the corner beside it, at the top front right, isn't done.
4. On the bottom: turn `D` until it is right below its place, at the bottom front right.
   - White facing down: `R' D2 R D`. Now white faces a side.
   - White facing front: `D' R' D R`.
   - White facing right: `D F D' F'`.
5. Turn the whole cube, `y`: the corner that you just put in comes to the top front left. Again from 1, until all four are done.

### Step 2: yellow corners to their places

- **Starts from:** the white layer done. Turn the cube over (`x2`): white at the bottom, yellow corners on top.
- **Goal:** every top corner in its place. It may still be turned the wrong way.
- **Matters:** where each yellow corner is. The white layer stays. **Doesn't matter:** which way the yellow corners face.
- **Can leave behind:** yellow on the sides; Step 3 orients the corners. No parity case.

**In its place: compare the corner with the one right below it.** Leave out the yellow on the top one and the white on the bottom one. **The same two colours are left on both? Then the top corner is in its place,** also when it is turned and the colours don't meet. For example: yellow, red and blue belongs above white, red and blue.

1. Count the corners that are in their places. Turn the top, `U`, and count again, up to three times.
   - **All four?** Go to Step 3.
   - **Exactly one?** Stop there and go to 2.
   - **Never exactly one, and never all four?** Do `U R U' L' U R' U' L` once from any side, and begin again with 1. This comes at most once.
2. Turn the whole cube (`y`) until the corner that is in its place is at the top front right.
3. Do `U R U' L' U R' U' L`. It moves the other three round.
4. Look again. Not all in their places? The same sequence once more. Now they are.

Two in their places is not a stop: turn on. If they are beside each other, another turn has exactly one.

### Step 3: orient the yellow corners

- **Starts from:** the white layer done, every yellow corner in its place.
- **Goal:** the cube solved.
- **Matters:** yellow up on all four. **Doesn't matter:** the white layer while you work: it looks broken between corners and comes back at the end.
- **Can leave behind:** nothing. No parity case.

From now on don't turn the whole cube.

1. Turn `U'` until a corner whose yellow isn't up is at the top front right.
2. Yellow on its right side: `(R' D' R D) ×2` once. Yellow in front: twice.
3. Again from 1, until yellow is up on all four. Then turn `U` until the sides match.

## Step 2, three ways

Only the part "to their places" is different; Steps 1 and 3 are the same with each. **A is in the story above and on the page.** B and C stay here and in `model.py`; Step 2 is a part of its own, so another way can take its place.

| | A: turn the top first | B: a second way with the same sequence | C: the swap of the Rubik's guide |
| --- | --- | --- | --- |
| From | the 3x3 guide, Step 5 | the sequence of A, twice | [Rubik's Mini Solution Guide](https://cdn.prod.website-files.com/6595ca03bcd68f311fd41872/65afebcae0a3534d92a9b921_Rubiks_SolutionGuide_2x2-Mini.pdf), page 25 (link not checked yet) |
| Turn `U` until | exactly one corner is in its place | two are in their places | two are in their places |
| Then | that one at the top front right, `U R U' L' U R' U' L` once or twice | the two others at the left: `U R U' L' U R' U' L`, `U2`, the same again, `U'` | the two others in front: `R' F R' B2 R F' R' B2 R2 U'` |
| New to learn | nothing | no new sequence, a new pattern | a sequence of 10 turns, with turns of the back |
| Cases to tell apart | 3: all four, exactly one, never one | 3: all four, two beside each other, two across | 3: the same as B |
| Two swapped **across** from each other (1 cube of 6) | never exactly one: the sequence once from any side, then again from the start | the swap from any side, then again from the start; one more swap ends it | the same as B |
| Turns in Step 2: average, most | 12.7, 29 | 19.7, 40 | 11.7, 24 |
| Turns in Steps 2 and 3: average, most | 48.7, 81 | 55.7, 92 | 47.7, 76 |

- C turns no corner, so it can also come after Step 3, with yellow up already. A and B turn corners and must come before it.
- In A the reader looks again after the first time. That is the 3x3 guide's own rule, "once or twice".

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page |
| `cheat-sheet.html` | The colour cheat sheet, one page. Its pictures are `img/cheat-*.svg`, tighter copies with bigger text, and `compare-*.svg` |
| `cheat-sheet-bw.html` | The same for a black-and-white printer. Made, with `img/bw/`, by `python3 tools/2x2/bw_sheet.py`: change that, not the page |
| `../../tools/2x2/shot.js`, `sheets.sh` | The page and the sheets at phone width, light and dark, and the sheets as they print |
| `look.json` | How Boaz's real cube looks, measured on its photos (`../../tools/2x2/photos/`): round corners, gaps, screw, colours. The one source for the guide, the app and the videos |
| `../../tools/2x2/real3d_guide.py` | The realistic cubes in the pictures, drawn from `look.json` by `cube3d.py`. **After a change to `figures.py` or `look.json` run this instead of `figures.py`** (`pip install bpy pillow numpy scikit-image`, about 3 minutes; with names only those pictures): `figures.py` alone puts the drawn cubes back. The views from above, the black-and-white sheet and the icon stay drawn; the first two in the same shape |
| `../../tools/2x2/look_sample.py`, `look_measure.py` | The drawn cube beside the photos (`review/look-sample.png`), and where the numbers come from. Run them after a change of `look.json` |
| `figures.py` | Draws every picture in `img/` from `model.py` states. `steps` and `notation` come twice, for phones and wide screens |
| `model.py` | The 8 corners, with the notation, colours and sequences of `../beginner-3x3/model.py`. `CHECKS`: every sequence. `Solver` follows the story and compares only colours that the reader sees; `way` is A, B or C. It plays all 5,670 ways of the white corners, from each of the four first corners, and all 648 ways of the yellow ones with each way: together all 3,674,160 positions |

## Sources

- The method: the 3x3 beginner guide, and through it Boaz's [cubesolve](https://github.com/boaznahum/cubesolve).
- The swaps B and C: see the table.

## Still missing

- A photo of a real 2x2 for the top of the page.

## Assumptions

- Colours as on the 3x3 page: yellow opposite white, blue opposite green, red opposite orange. The story itself asks for none of these pairs but yellow and white.
- Nobody has turned a corner by hand or put the cube together wrong: such a cube can't be solved by turns.
