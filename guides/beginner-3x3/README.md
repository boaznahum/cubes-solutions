# 3x3 Cube: Beginner's Method (Layer by Layer)

Page: https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/

A full beginner (layer-by-layer) guide for the 3x3, following Boaz's cubesolve beginner solver step by step and case by case (https://github.com/boaznahum/cubesolve, `src/cube/domain/solver/_3x3/shared/L1Cross.py` and `src/cube/domain/solver/_3x3/beginner/`). Asked for by Boaz on 2026-12-14: "create a full 3x3 beginner guide as implemented in cubesolve and use the credits".

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page: notation, six steps, sources |
| `cheat-sheet.html` | One printable A4 page: every step's sequences with before → after pictures. Uses the `img/cheat-*.svg` copies, which `figures.py` draws tighter and with bigger text so they stay readable printed small |
| `cheat-sheet-bw.html` | The same for a black-and-white printer, on one page: one picture for each case and its mirror, letters for colours. Made, with `img/bw/`, by `python3 tools/beginner-3x3/bw_sheet.py`: change that, not the page. Run it after a change of a sequence |
| `model.py` | A 3x3 with centres; every sequence on the page in `CHECKS`; `Solver` runs the whole method and solves 300 random scrambles |
| `figures.py` | Draws every picture in `img/` from `model.py` states. Pictures with several cases are one file per case (`name-1.svg`, `name-2.svg`, ...), shown in a `.pair` grid: side by side on a computer, one above the other on a phone. The two multi-picture figures, `steps` and `notation`, come twice: `name.svg` 2 wide for phones and `name-wide.svg` in one row (5 wide; notation 4 wide) for screens 700px and up, and in print; the page's `<picture>` picks the wide one |

## Links into the app (#219)

Under a picture, `<span class="inapp">`: a ready cube of the app at a part with the same case (`apps/beginner-3x3/#ready=c07&step=1.3`), not the picture's own cube. Which cube shows which case: `node tools/beginner-3x3/app_examples.mjs`. Do the links of steps 4 to 6 still open the case that they name: `node tools/beginner-3x3/app_cases.mjs` (also after a change of the app's moves: a cube is different after it). After a change of the links or the ready cubes: `tools/beginner-3x3/app_links.cjs` (opens each on a phone) and `apps/beginner-3x3/test/link.mjs`.

- 4a: the links of the Beginner part have `&way=beginner`, those of the Advanced part `&way=advanced`, because the moves differ. The reader's own way stays as it was.
- No link, on purpose: an edge in its place but flipped (step 1), no ready cube has it.

## Realistic pictures

The cubes in the pictures are Blender renders that look like Boaz's own GAN 3x3 (#185; his photos: `tools/beginner-3x3/photos/`). Shape and colours stand in one place, `look.json`; `tools/beginner-3x3/cube3d.py` draws it. After a change to `figures.py` or `look.json`, run this instead of `figures.py`:

    pip install bpy pillow numpy scikit-image
    python3 -B tools/beginner-3x3/real3d_guide.py --part 0/4   # and 1/4, 2/4, 3/4 side by side: all pictures
    python3 -B tools/beginner-3x3/real3d_guide.py swap.svg     # only the named ones

Running `figures.py` itself puts the flat pictures back. The top views (steps 4 and 5) are flat on purpose; their colours come from `top_colours.py`. The outlines follow the shape of the pieces (`tile` in `figures.py`). To look at the result: `tools/beginner-3x3/shot.js` (pictures on one sheet) and `preview_page.py` (a copy of the guide to publish as a private page). Beside the photos: `look_sample.py`; the measured numbers: `look_measure.py`.

The black cube with stickers that the pictures had until 2026-12-27 is `tools/beginner-3x3/black_cube.py`: the finished videos and the app's test photos still use it.

## Before a push

All side by side, under a minute (`export NODE_PATH=$(npm root -g)`): `python3 model.py` here; `tools/contact.py`, `tools/guide-check.py`, `tools/guide-rules-check.py beginner-3x3`, `tools/app-version-check.py`; `tools/beginner-3x3/marks.py --check`, `app_cases.mjs`, `app_links.cjs OUT`; `tools/contents-links.js`, and `cheat-sheet-fit.js`, `line-breaks.js`, `pictures-sharp.cjs` with `beginner-3x3`; `test/page.mjs` of the apps beginner-3x3 and bandaged-5x5-step2, and `test/link.mjs` of beginner-3x3.

- The words of a step changed: both `page.mjs` name a new number. Only the app session puts it in, and guide and app go up in one push: with the old number the live app says "The guide has changed".
- Only arrows, outlines or words of a picture changed: `real3d_guide.py --keep NAMES`. A changed picture needs a new `?v=`; for the black-and-white sheet raise `VERSION` in `bw_sheet.py`.
- To show a step before it is on the site: `tools/beginner-3x3/step_file.py OUT.html`.

## The method (as in cubesolve, but for step 1)

**The rules for this guide, its app and its videos (Boaz, 2026-12-25: "I want one algorithm. It's a beginner"):** one sequence for one job. Edges of the yellow cross: only the swap of front and left, never a second one for front and right. Corners to their places: only one cycle; the other way round = twice. White cross: his own way (step 1).

**Where to start (Boaz, 2026-12-25, as cubesolve does):** a layer that is done; if none, a cross that is done; if none, white. In the guide it is a note in step 1 for readers who are a little more advanced; the app does it by itself, but only in Advanced: Beginner always starts from white (Boaz, the same day).

1. White cross, **white on top**, the edge's other colour in front. Boaz's own way since 2026-12-25 ("Humans think differently"), agreed case by case: turn the top so that the place comes to the edge, put the edge in, turn the top back. No middle-layer turns. All cases: `CROSS_CASES` in `model.py`. No back moves either (Boaz, 2026-12-26, issue #89): an edge at the back with white on the side first comes to the front, `y U2 R U2 y'` or `y' U2 L' U2 y`; `U2 B U2` and `U2 B' U2` are only in the note for readers who are a little more advanced, and the app reads them there for Advanced. On average 13 turns. Before that the page had cubesolve's way (`E` turns, `F' R' D' R F2`); only the old videos with the black cube, made before 2026-12-25, show it (`CROSS_DOWN_FRONT`). The left side at the back has no picture: the edge is hidden there, so the text gives the mirror moves.
   One case turn by turn as a PNG for a chat: `tools/beginner-3x3/case_picture.py`.
2. White corners, white still on top, target at UFR. Top corner wrong: always `y` until it is at UFR, then `R' D' R` (Boaz, 2026-12-25, issue #11: "we try to eliminate back moves"). The other three, `B' D' B` (UBR), `B D' B'` (UBL), `F' D' F` (UFL), are only in the note for readers who are a little more advanced; the app reads them there for Advanced ("yes, keep the other three sequences for advanced"). On the bottom below its place: white down `R' D2 R D` first; white front `D' R' D R`; white right `D F D' F'`.
3. Turn over (`x2`, yellow up). Middle edges: `U R U' R' U' F' U F` (right), `U' L' U L U F U' F'` (left).
4. Yellow cross (4a), **two separate tutorials** (Boaz, 2027-01-01: "use only one sequence", "it should two different tutorial don't try to optimize"). Beginner: only `F U R U' R' F'`, his choice, every time: dot, then a line; the line, then an L; the L, then the cross (`yellow-one-*`, both sheets). No shorter way is mentioned there. Advanced (`yellow-cross-*`, it has the app's marks): line `F R U R' U' F'`, L (left and back) `F U R U' R' F'`, dot `F U R U' R' F'` + `U` + `F R U R' U' F'`. Side colours: UR first, then swap `R U R' U R U2 R' U` (swaps UF and UL) with `U'`/`U` set-ups.
5. Corners to place: `U R U' L' U R' U' L` (three corners anticlockwise from above, UFR stays), once or twice, as in cubesolve. **No reverse sequence** (Boaz, 2026-12-25).
6. Corners turned: `(R' D' R D) ×2` once (yellow right) or twice (yellow front), `U'` between, no cube turns.

## Credits

The page's opening credit follows cubesolve's README "Credits": Ruwix (notation) and alg.cubing.net. The method itself is Boaz's own ("mimic the way I solve the cube").

## Assumptions

- Colours: cubesolve's scheme, U yellow, D white, F blue, B green, R red, L orange.
- `x`, `y`, `z` turn the whole cube like `R`, `U`, `F`. (`model.py` also knows `E`, turned like `D`, for the old videos and other guides.)

## Open items

- Boaz's review (2026-12-14): pictures zoom on tap (shared `assets/zoom.js`), Step 5 picture redrawn with yellow-up corners and arrows, reverse 3-cycle added (and taken out again 2026-12-25). Colours stay as in cubesolve.
- Arrows on a cube are purple with a white edge, as in the apps (#110, Boaz, 2026-12-28): on the before picture, from the followed piece to where the moves take it, both read from `model.py` (`travel_arrow` in `figures.py`). A piece that only turns in its place has none. The arrow between two cubes is blue. The black-and-white sheet has black ones. Only arrows or words changed: `real3d_guide.py --keep`, a few seconds.
- Step 4a (#277, Boaz, 2027-01-01): `F R U R' U' F'` moves three edges, not only what the yellow seems to show. The three are pink, each with an arrow from where its yellow is to where it ends, and the two that turn over have a round sign, as in the app (`moved_edges`, `yellow_ways`, `turn_sign` in `figures.py`, read from `model.py`). Every sequence has its own before and after, so the dot has two rows on the page; the sheets show its first.

- Steps 5 and 6 (#285, Boaz, 2027-01-01): one picture with a number at each place, how many times to do the sequence (`times-round`, `times-twist`; `fig_times` in `figures.py`, the numbers from `times_round` and `times_twist` in `model.py`, proven there by `check_times` for all 324 cubes). The page keeps the pictures before and after; on both sheets the numbers stand in their place.
- The cubesolve solver in step 5 handles "no corner in place" with a set-up (`y'`, the cycle or its inverse, `y`); the page says "do the cycle once from any side", which the model checks gives a corner in place every time.
