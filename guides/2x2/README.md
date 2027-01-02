# 2x2 Cube: Beginner's Method

Page: https://boaznahum.github.io/cubes-solutions/guides/2x2/

The ordinary 2x2x2: 8 corners, no centres and no edges. Not [Meffert's Pocket Cube](../mefferts-pocket-cube/), which changes its shape.

**Status:** Boaz agreed to the story on 2026-12-27 (#164) and gave the Step 2 of now, one corner first and then the other three, on the same day (#197). The page and both cheat sheets are done (#165).

## The method in short

The [3x3 guide](../beginner-3x3/) without its edge steps. Three steps, and **no new sequence** for whoever knows the 3x3:

| 2x2 | from the 3x3 guide | Sequences |
| --- | --- | --- |
| 1. White corners, white on top | Step 2 | `R' D' R`; `R' D2 R D`, `D' R' D R`, `D F D' F'` |
| 2. Yellow corners to their places, yellow on top | Step 5 | `U R U' L' U R' U' L`, once or twice; for parity twice with `U2` between |
| 3. Orient the yellow corners | Step 6 | `(R' D' R D) ×2`, once or twice |

What is different from the 3x3:

- **No centres.** No face has a colour of its own before the first corner is there. The first corner decides, and after that the reader compares each corner with a corner beside it (Step 1) or below it (Step 2).
- **Two corners can be swapped,** which can't happen on a 3x3 after its yellow cross. It needs no extra sequence: the one of Step 2 twice, with a turn of the top between.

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
- **Can leave behind:** yellow on the sides; Step 3 orients the corners.
- **Parity:** two corners in their places means that the other two are swapped. The page calls it parity (#187). On a 3x3 an odd exchange of corners always comes with an odd one of edges, not always just two of them, so the page doesn't say "two edges".
- **Parity is one case** (Boaz, 2026-12-28: "only one fit is same as parity", #167, #197): "only one of the other three", whichever it is; one picture, never two. Guide, app and film say at this step why it is easy: the three-corner cycle, `U2`, the same again, then `U'`; the cycle is used next too (none of the three in its place) and is known from the 3x3, so nothing new to memorize ("Not only from 3x3 but also be used in next").

**In its place: compare the corner with the one right below it.** Leave out the yellow on the top one and the white on the bottom one. **The same two colours are left on both? Then the top corner is in its place,** also when it is turned and the colours don't meet. For example: yellow, red and blue belongs above white, red and blue.

1. **One corner first.** Turn `U` until a corner is in its place; there always is one. Best is the one at the top front right, or one beside it. Turn the whole cube (`y`) until it is at the top front right. From here on don't turn the whole cube.
2. **Count the other three:**

| Of the other three, in their places | Do |
| --- | --- |
| all three | Step 3 |
| none | `U R U' L' U R' U' L`. Not all in their places? The same once more |
| only one, any of them (parity) | `U R U' L' U R' U' L U2 U R U' L' U R' U' L U'`, then count the other three again: all three, or none |

Two can't be. Parity comes at most once.

### Step 3: orient the yellow corners

- **Starts from:** the white layer done, every yellow corner in its place.
- **Goal:** the cube solved.
- **Matters:** yellow up on all four. **Doesn't matter:** the white layer while you work: it looks broken between corners and comes back at the end.
- **Can leave behind:** nothing. No parity case.

From now on don't turn the whole cube.

1. Turn `U'` until a corner whose yellow isn't up is at the top front right.
2. Yellow on its right side: `(R' D' R D) ×2` once. Yellow in front: twice.
3. Again from 1, until yellow is up on all four. Then turn `U` until the sides match.

### Advanced: swap two corners

On the page after Step 3, for those who want it. It takes the place of the sequences in Step 2.

1. Turn `U` until two corners side by side are in their places. No turn does it, and never all four? Then two across from each other are swapped: the sequence of 3 once from any side, and again from 1. At most once.
2. `y` until these two are at the back.
3. `R' F R' B2 R F' R' B2 R2 U'`: the two in front change places, nothing else changes, and yellow on top stays on top. So it also works at the very end.

## Step 2, four ways

Only the part "to their places" is different; Steps 1 and 3 are the same with each. **Beginner and advanced are on the page.** The beginner way is Boaz's (2026-12-27: the one before was "too complicated"). The two others were on the page before; they stay in `model.py` (`count`, `turn`).

| | Beginner: one corner first, then the other three | Advanced: one swap | Before: count all four | Before that: turn the top until exactly one |
| --- | --- | --- | --- | --- |
| From | Boaz; the sequences: the 3x3 guide's Step 5, and that sequence twice with `U2` between | [Rubik's Mini Solution Guide](https://cdn.prod.website-files.com/6595ca03bcd68f311fd41872/65afebcae0a3534d92a9b921_Rubiks_SolutionGuide_2x2-Mini.pdf), page 25 (sequence and page compared with the original, 2026-12-27) | the 3x3 guide, Step 5, twice with `U2` or `U'` between | the 3x3 guide, Step 5 |
| New to learn | no new sequence, one hold for everything | a sequence of 10 turns, with turns of the back | no new sequence, but a case and a hold each for two side by side and two across | nothing |
| Two swapped across | the same as every parity | the swap twice | one go, from any side | the sequence once from any side, then again from the start |
| Turns in Step 2: average, most | 16.0, 35 | 11.7, 24 | 13.2, 20 | 12.7, 29 |
| Turns in Steps 2 and 3: average, most | 52.0, 87 | 47.7, 76 | 49.2, 72 | 48.7, 81 |

- **Easier to remember, a little longer:** about 3 turns more on average than counting all four.
- The parity sequence swaps the two at the left. Is the other corner that is in its place at the back right, then all four fit at once; else the front right one alone, and the three go round.
- The advanced sequence turns no corner, so it can also come after Step 3, with yellow up already. The others turn corners and must come before it.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page |
| `cheat-sheet.html` | The colour cheat sheet, one page. Its pictures are `img/cheat-*.svg`, tighter copies with bigger text, and `compare-*.svg` |
| `cheat-sheet-bw.html` | The same for a black-and-white printer. Made, with `img/bw/`, by `python3 tools/2x2/bw_sheet.py`: change that, not the page |
| `../../tools/2x2/shot.js`, `sheets.sh` | The page and the sheets at phone width, light and dark, and the sheets as they print |
| `look.json` | How Boaz's real cube looks, measured on its photos (`../../tools/2x2/photos/`): round corners, gaps, screw, colours. The one source for the guide, the app and the videos |
| `../../tools/2x2/real3d_guide.py` | The realistic cubes in the pictures, drawn from `look.json` by `cube3d.py`. **After a change to `figures.py` or `look.json` run this instead of `figures.py`** (`pip install bpy pillow numpy scikit-image`, about 3 minutes; with names only those pictures): `figures.py` alone puts the drawn cubes back. Only arrows, outlines or words changed: add `--keep-cubes`, a few seconds, no Blender. The black-and-white sheet and the icon stay drawn |
| `img/photo.webp` | The photo at the top: `tools/photo-cutout.py tools/2x2/photos/new-2026-12-27-1531-2.jpg guides/2x2/img/photo.webp --size 900`. 883 points wide, all that the original has: shown at most 290 wide |
| `../../tools/2x2/look_sample.py`, `look_measure.py` | The drawn cube beside the photos (`review/look-sample.png`), and where the numbers come from. Run them after a change of `look.json` |
| `figures.py` | Draws every picture in `img/` from `model.py` states. `steps` and `notation` come twice, for phones and wide screens. Arrows on a cube are purple with a white edge, as in the apps (Boaz, 2026-12-28); the arrow from the cube before to the cube after stays blue; the black-and-white sheet has no colours, its arrows stay black |
| `../../tools/2x2/app_examples.mjs`, `app_cases.mjs` | Which ready cube of the app shows which case; does each link under a picture open the case that it names (run it after a change of the app). In a browser: `tools/beginner-3x3/app_links.cjs OUT 2x2` |
| `model.py` | The 8 corners, with the notation, colours and sequences of `../beginner-3x3/model.py`. `CHECKS`: every sequence. `times_round`, `times_twist`: the numbers in the pictures `times-*`, how many times to do a sequence. `Solver` follows the story and compares only colours that the reader sees; `way` is one of `WAYS`. It plays all 5,670 ways of the white corners, from each of the four first corners, and all 648 ways of the yellow ones with each way: together all 3,674,160 positions |

## Sources

- The method: the 3x3 beginner guide, and through it Boaz's [cubesolve](https://github.com/boaznahum/cubesolve).
- The advanced swap: see the table.

## Assumptions

- Colours as on the 3x3 page: yellow opposite white, blue opposite green, red opposite orange. The story itself asks for none of these pairs but yellow and white.
- Nobody has turned a corner by hand or put the cube together wrong: such a cube can't be solved by turns.
