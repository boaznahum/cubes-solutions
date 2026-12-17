# Skewb

Page: https://boaznahum.github.io/cubes-solutions/guides/skewb/

The standard Skewb: 8 corners and 6 centres; each turn goes round one corner and moves half the puzzle. Boaz asked for a beginner's method built on the sledgehammer ("Sarah's / 2 sledges", 2026-12-16) and sent three photos of his puzzle, scrambled, on a wooden table.

## The method on the page

From the [GAN Skewb tutorial](https://www.gancube.com/pages/gancube-tutorials-skewb) (Boaz, 2026-12-17): its hold and notation, with our own pictures. Boaz's note: GAN's grey pictures don't show well which corner is in front, so every front view here marks the corner that points at you with a dot, and the two front faces are lightly shaded. The same 4 steps, pictures only, are in [Speedcube Australia's tutorial](https://www.speedcube.com.au/blogs/speedcubing-solutions/how-to-solve-a-skewb-in-4-steps-easy-to-follow-beginners-steps) (the page's previous source).

Hold: a corner points at you (the model's URF). You see the top, the front left face (model F) and the front right face (model R). Letters (GAN = the usual WCA corners): `R` bottom right (DRB), `L` bottom left (DLF), `D` bottom nearest you (DRF), `r` top right (URB), `U` top back (ULB), `B` hidden bottom back (DLB); clockwise looking at the corner. `x` turns the whole puzzle about the front left face, the front right face going up (`x2`: top and bottom swap).

1. **White face** (white centre on top): each white corner goes in at the corner pointing at you. Bring it up with `D` (from bottom left), `D'` (bottom right) or `B D` (top back, second corner only). Twist: white facing front left `D R D' R'`, front right `D' L' D L`. Then turn left (`y`) for the next one.
2. **Yellow corners** (white on the front left): `S = R' r R r'`. None right: `x` until the two bottom back corners show yellow on the bottom, S. Two right: `x` until the top right corner shows yellow on top, S, then the first case.
3. **Yellow centre**: `x` until it is on the back left, `S x2 S`.
4. **Last centres** (white and yellow top and bottom): none right: `S x2 S` (then one is right). One right: hold it front left; if the front right centre is the colour opposite the front left, `x2` first; `S x2 S`.

The bring moves of Step 1 and the colour rule of Step 4 are ours (from the model); GAN's text doesn't give them.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page |
| `model.py` | Sticker model, the page's notation, the step rules as code, and `CHECKS`: every sequence and claim, all 540 states after Step 1 for Steps 2 and 3, 3000 random scrambles for Step 1, 500 full solves |
| `figures.py` | Draws `img/*.svg` and writes `anim.js` (three players: Step 2, S x2 S, Step 4) from `model.py`. Arrows are built from the model's rotation and checked (`check_arrows`). Never edit the SVGs or `anim.js` by hand |

## Assumptions

- A standard Skewb: a turn is a third of a turn round a corner and moves that corner, its 3 neighbours and 3 centres. Turn direction: clockwise looking at the corner (the same rotation as the Polaris Cube model, which was checked on a real puzzle).
- Colours as on the other pages: U yellow, D white, F blue, B green, R red, L orange. Boaz's photos agree (white opposite yellow; orange next to white, green and yellow); his puzzle's full scheme was not read from the photos.
- Centres have no orientation.
- `y` turns the whole puzzle with the top on top, the front going left (only used in words on the page: "turn left").
- GAN's `x` is not the WCA `x`: it turns about the front left face of the corner-first hold. The model checks it against GAN's picture.

## Open items

- **Photo:** none on the page yet. `rembg` (`isnet-general-use`) could not cut Boaz's three photos out of the wooden table: parts of the puzzle came out faded or missing. Asked Boaz (2026-12-16) for a photo on a plain background with nothing else in the frame.

- Nobody has solved a real Skewb from the page yet. The draft (2026-12-17) waits for Boaz's review.
