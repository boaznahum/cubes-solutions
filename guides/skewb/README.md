# Skewb

Page: https://boaznahum.github.io/cubes-solutions/guides/skewb/

The standard Skewb: 8 corners and 6 centres; each turn goes round one corner and moves half the puzzle. Boaz asked for a beginner's method built on the sledgehammer ("Sarah's / 2 sledges", 2026-12-16) and sent three photos of his puzzle, scrambled, on a wooden table.

## The method on the page

Four steps from the [GAN Skewb tutorial](https://www.gancube.com/pages/gancube-tutorials-skewb) and [Speedcube Australia](https://www.speedcube.com.au/blogs/speedcubing-solutions/how-to-solve-a-skewb-in-4-steps-easy-to-follow-beginners-steps), written in the **Polaris Cube page's notation** (Boaz, 2026-12-17: "let's agree on notations"; no D, B, U, r, x, y).

- **Hold:** a face toward you is the front, top up. In every picture the front is the big face on the left, labelled "front".
- **Moves:** only the two top corners of the front face. Right down `R'`, Right up `R`, Left down `L`, Left up `L'` (as on the Polaris page).
- **Whole-puzzle turns, in words only:** turn left / right (quarter, top stays on top), turn half round, lay it on its side (top to the right).
- **Pictures:** always the same hold, labelled "front". A hidden face that matters floats beside the puzzle as a shadow face (left, back, bottom); grey doesn't matter. The moves are written in full on the arrow between before and after.
- **Arrows:** a turn on the puzzle is purple with a white edge, on the light and the dark page, as in the apps (Boaz, 2026-12-28, #205; `arrow` in `figures.py`). The arrow between before and after stays blue, the outlines orange and black. The black-and-white sheet has no colour.

1. **White face** (white centre at the bottom): each corner goes in at the bottom front right. Bring it down: Right down from the top front left, Right up from the top back right (second corner only: from the bottom back left, half round, Right up, half round). Twist: white front `L R L' R'`, white right `R L R' L'` (GAN's `D R D' R'` / `D' L' D L`). Turn left for the next one.
2. **Yellow corners:** sledgehammer Right down, Left down, Right up, Left up. None up: the two yellows facing the same way on the right. Two up: twisted corner at the top front right, yellow facing the front.
3. **Yellow centre:** turn so it is at the back; `R' L R L'`, half round, `R' L R L'` (back -> top -> front -> back).
4. **Last centres:** how many side centres match their face? One matches: turn the puzzle so that it is on the right, lay it on its side (it goes to the bottom), half round if the top centre has the back's colour, then the moves of Step 3. None match: lay it on its side, the moves of Step 3, stand it up; now one matches.

**Cross-reference with the Polaris Cube page** (Boaz, 2026-12-17): Step 3 links to the Polaris stars step, and the Polaris page links back. `model.py` loads `../polaris-cube/model.py` and checks that the four moves move the centres as the Polaris moves move the stars, that the star algorithm is the same sequence (`URF' ULF URF ULF' ULB' URB ULB URB'`), and that the Polaris rule for the stars (`cyc`) matches the Skewb centres in all 24 holds on all 360 centre arrangements. So the Polaris star rule also solves the Skewb centres (a note in Step 3 says so).

**Polaris corners (2026-12-17):** the Polaris page's Step 1 (the corners) links to Step 1 here, and Step 1 here has a note back. Checked in `../polaris-cube/model.py` (`check_corners_from_skewb`): the turns agree, and this Step 1 with the white star at the bottom puts all 8 Polaris corners in place on 2000 scrambles with turns and twists. Step 2 here is not for the Polaris: with its corner twists, 1 or 3 yellow on top can happen.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page |
| `cheat-sheet.html` | The colour cheat sheet, one page (A4, Letter, iPhone): every sequence with before → after. Its pictures: `img/cheat-*.svg` (`fig_cheat`) |
| `cheat-sheet-bw.html`, `bw_sheet.py` | The same for a black-and-white printer, with letters and arrows (`img/bw/`, `fig_bw`). Made from the colour sheet: change that one, then run `python3 bw_sheet.py` |
| `model.py` | Sticker model, the page's notation, the step rules as code, and `CHECKS`: every sequence and claim, all 540 states after Step 1 for Steps 2 and 3, 3000 random scrambles for Step 1, 500 full solves |
| `figures.py` | The drawing of every picture from `model.py`, and of `anim.js` (three players: Step 2, star algorithm, Step 4). Arrows are built from the model's rotation and checked (`check_arrows`). **Don't run it alone:** it would put the flat pictures back |
| `../../tools/skewb/real3d_guide.py` | **Run this instead:** the same pictures with the realistic Skewb, into `img/` and `anim.js`. Never edit the SVGs or `anim.js` by hand |

## Realistic pictures

Boaz said yes on 2026-12-26 (#130). `tools/skewb/real3d.py` draws his Skewb in Blender after `tools/skewb/photos/`: shape, seams, colours. Look at one picture with it beside two photos: `tools/skewb/review/real-skewb.jpg`.

    pip install bpy pillow
    python3 -B tools/skewb/real3d_guide.py                            # everything, about 5 minutes on 4 cores
    python3 -B tools/skewb/real3d_guide.py --out DIR s3.svg           # only this one, somewhere else
    NODE_PATH=$(npm root -g) node tools/skewb/old-new.js DIR OUTDIR   # old beside new, light and dark
    python3 -B tools/skewb/figures-same.py                            # do they still agree with figures.py?

The seams are a little wider than the real ones, and every field has a thin line, so that grey beside grey and white on white can be read. The black-and-white sheet and the icon stay flat. Then raise `?v=` in the pages.

## Assumptions

- A standard Skewb: a turn is a third of a turn round a corner and moves that corner, its 3 neighbours and 3 centres. Turn direction: clockwise looking at the corner (the same rotation as the Polaris Cube model, which was checked on a real puzzle).
- Colours as on the other pages: U yellow, D white, F blue, B green, R red, L orange. Boaz's photos agree (white opposite yellow; orange next to white, green and yellow); his solved-puzzle photo (2026-12-17) shows yellow top, blue front, red right, the model's own hold; the other photos show red/white/blue and blue/yellow/red corners, as in the model.
- Centres have no orientation.
- Whole-puzzle turns in `model.py`: `y` = turn left (front goes left), `y2` = half round, `side` = lay it on its side (top to the right).

## Open items

- **Photo:** done (2026-12-17). Boaz sent a solved Skewb on a white table in the page's hold (blue front, yellow top, red right). Cut out with `rembg` (`isnet-general-use`), cropped to the puzzle, 800 px: `img/photo-hold.png`, in the hold section next to the drawing. Shown 250 px wide: it is 754 wide, and a phone needs 3 points for each one (#313). The original isn't in `tools/skewb/photos/`, and no photo there shows this hold whole; a larger one needs a new photo.
- **Words in the pictures:** on a phone none is smaller than "front" in `hold.svg`; `Fig.text` in `figures.py` sees to it (#313).
- **Links into the app** (#219): under each case picture, a ready Skewb at the same case. `node apps/skewb/test/link.mjs list` has the addresses; `tools/skewb/links_open.cjs` opens them all on the live site.

- Nobody has solved a real Skewb from the page yet. Boaz approved the guide on 2026-12-26.
