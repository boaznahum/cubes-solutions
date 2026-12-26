# Skewb

Page: https://boaznahum.github.io/cubes-solutions/guides/skewb/

The standard Skewb: 8 corners and 6 centres; each turn goes round one corner and moves half the puzzle. Boaz asked for a beginner's method built on the sledgehammer ("Sarah's / 2 sledges", 2026-12-16) and sent three photos of his puzzle, scrambled, on a wooden table.

## The method on the page

Four steps from the [GAN Skewb tutorial](https://www.gancube.com/pages/gancube-tutorials-skewb) and [Speedcube Australia](https://www.speedcube.com.au/blogs/speedcubing-solutions/how-to-solve-a-skewb-in-4-steps-easy-to-follow-beginners-steps), written in the **Polaris Cube page's notation** (Boaz, 2026-12-17: "let's agree on notations"; no D, B, U, r, x, y).

- **Hold:** a face toward you is the front, top up. In every picture the front is the big face on the left, labelled "front".
- **Moves:** only the two top corners of the front face. Right down `R'`, Right up `R`, Left down `L`, Left up `L'` (as on the Polaris page).
- **Whole-puzzle turns, in words only:** turn left / right (quarter, top stays on top), turn half round, lay it on its side (top to the right).
- **Pictures:** always the same hold, labelled "front". A hidden face that matters floats beside the puzzle as a shadow face (left, back, bottom); grey doesn't matter. The moves are written in full on the arrow between before and after.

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
| `figures.py` | Draws `img/*.svg` and writes `anim.js` (three players: Step 2, star algorithm, Step 4) from `model.py`. Arrows are built from the model's rotation and checked (`check_arrows`). Never edit the SVGs or `anim.js` by hand |

## Assumptions

- A standard Skewb: a turn is a third of a turn round a corner and moves that corner, its 3 neighbours and 3 centres. Turn direction: clockwise looking at the corner (the same rotation as the Polaris Cube model, which was checked on a real puzzle).
- Colours as on the other pages: U yellow, D white, F blue, B green, R red, L orange. Boaz's photos agree (white opposite yellow; orange next to white, green and yellow); his solved-puzzle photo (2026-12-17) shows yellow top, blue front, red right, the model's own hold; the other photos show red/white/blue and blue/yellow/red corners, as in the model.
- Centres have no orientation.
- Whole-puzzle turns in `model.py`: `y` = turn left (front goes left), `y2` = half round, `side` = lay it on its side (top to the right).

## Open items

- **Photo:** done (2026-12-17). Boaz sent a solved Skewb on a white table in the page's hold (blue front, yellow top, red right). Cut out with `rembg` (`isnet-general-use`), cropped to the puzzle, 800 px: `img/photo-hold.png`, in the hold section next to the drawing.

- Nobody has solved a real Skewb from the page yet. Boaz approved the drawn guide on 2026-12-26; the realistic pictures wait for photos (#130).
