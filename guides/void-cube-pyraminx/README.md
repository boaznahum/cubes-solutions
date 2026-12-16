# Void Cube Pyraminx and Ivy Mastermorphix

Page: https://boaznahum.github.io/cubes-solutions/guides/void-cube-pyraminx/

The QiYi MoFangGe Tori Void Pyraminx, model MFG2079 (from the box Boaz photographed, 2026-12-16), designed by Walaber Puzzles. Shop pages: https://www.cubezz.com/Buy-8767-QiYi+MoFangGe+TORI+Void+Pyraminx.html and https://www.ziicube.com/QY-Void-Pyraminx. The leaflet calls it "Void Cube Pyraminx", so the page does too. Each face has a centre with a hole; the centres turn in place but never move. The only moving pieces are 6 edges: long strips from tip to tip, one sticker on each of the two faces beside the edge. A turn is one face (centre + its 3 edges) turned a third of a turn.

## Ivy Mastermorphix: the same puzzle

Boaz's QiYi Ivy Mastermorphix (photos 2026-12-16) is the same puzzle in another shape: 4 face centres (big curved triangles, the Ivy Cube's turning corners) that turn in place, 6 two-colour leaves from tip to tip, and 4 small fixed tips. A turn is one face (centre + its 3 leaves). Its colours go round the tips the same way as the model's (tip without yellow: red, blue, green clockwise; tip without red: blue, yellow, green). Boaz's mid-turn photos show the green face turning with its 3 leaves. The main menu lists both names on one entry, with both icons (`img/icon.svg`, `img/icon-ivy.svg`, both drawn by `figures.py`; `IVY = True` switches the drawing to curved centres and no holes). The page covers both (2026-12-16): title and opening name both, a photo of each (`img/ivy-photo.png`, solved, from Boaz's photo on a plain floor (2026-12-16), background removed with `rembg` (isnet-general-use model); `img/ivy-turn.png`, mid-turn, in the notation section, from Boaz's photo on the same floor, background removed the same way), a note in "The pieces" on how the Ivy pieces map to the Void ones (the drawings keep the holes), and the match in "What the model assumes" and Sources. The cheat sheet's title names both.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page: pieces, holding and notation, Step 1 (yellow edges: one rule, front or side, + the "kick"), Step 2 (top edges to their places, Algorithms 1 and 2), Step 3 (flip two, Algorithm 3), assumptions, sources |
| `model.py` | Edges only (centres don't move). Face turns F R L D and turning the whole puzzle. Checks every sequence on the page, and solves 3000 scrambles with the page's method |
| `figures.py` | Draws the puzzle rounded, like the real one (Boaz asked for less pyramid, 2026-12-16): the flat model is pushed onto a smooth convex body, and only the parts facing you are drawn. Draws `img/hold.svg`, `img/turns.svg`, `img/step1-*.svg`, `img/step2-alg1.svg`, `img/step2-alg2.svg`, `img/step3.svg` and `img/icon.svg` from `model.py` states. The three turns come twice: `img/turns.svg` 2 wide for phones and `img/turns-wide.svg` 3 wide for screens 700px and up, and in print; the page's `<picture>` picks the wide one |
| `cheat-sheet.html` | The whole solve on one printed page: the moves, the Step 1 rule (with its four side cases in a table), Algorithms 1 to 3, each with a small before/after picture (`img/cheat-*.svg`, drawn by `figures.py`). Boaz asked for it, 2026-12-16. Check it still prints on one page after any change |
| `anim.js` | Animation data for the page's four players (Step 1 `D R' D'`, Algorithms 1, 2 and 3), written by `figures.py` from `model.py`: one base picture per player with every sticker tagged, then the sticker colours and outlines after each move. The shared player `guides/assets/player.js` shows the move's turn arrow (the notation picture's arrows for F, R, L; an arrow lying on the bottom for D), then fades the stickers to their new colours. Never edit it by hand |
| `img/photo.png` | Boaz's photo of the puzzle (scrambled), background removed with `rembg` (isnet-general-use model) |

## How it relates to the Pyraminx

The page says it's a Pyraminx turned inside out (Boaz asked for the note, 2026-12-16): the 4 holes are the turning axes, where a Pyraminx's tips would be; 6 edges, turns of a third. From how it moves, not from opening it.

## The method

From the QY Toys leaflet "Void Cube Pyraminx Tutorial" (in the box; photos of it were in Boaz's first message, 2026-12-16):

1. Yellow down. Solve the 3 yellow edges with one rule (Boaz asked for fewer cases, 2026-12-16). Hold the edge's other colour (say green) in front and find the face showing its green sticker. The front: `F` or `F'` (the leaflet's two cases). A side: turn `D` so the front's bottom spot is under that side, turn that side to drop the edge in, undo `D` (`D R' D'`, `D' L D`, `D' L' D`, `D R D'`). In the bottom but wrong: hold that spot in front, `F`. The side moves were found with `step1_table()` in `model.py` and are checked against the rule.
2. Top edges to their places: Algorithm 1 `F' L F L'` or Algorithm 2 `F R' F' R`. Recognition (ours, not the leaflet's): the front-right edge belongs on the front-left → 1; at the back top → 2. The leaflet calls this "Solve the fourth edge".
3. Flip the two flipped top edges: Algorithm 3 `L' R L R' F R' F' R`, good edge at the back.

## Assumptions

- Pieces: 4 fixed centres and 6 edge strips (from the photos: two strips per face meet at each tip).
- Turns: one face, a third of a turn (120°), clockwise seen from outside that face; `R` = back right face, `L` = back left face, as in the leaflet's notation pictures. The leaflet's three algorithms do exactly what it says under this model, which supports it.
- Colours (leaflet): F green, R blue, L red, D yellow. Boaz's photos agree (blue face in front: yellow on its right, red on top, green at the lower left).

## Settled

- Credit: the leaflet in the box is the only source of the method (Boaz, 2026-12-16). It is printed only, so the credit has no link.
- Shop name: settled by the box (MFG2079 = Tori Void Pyraminx). An Amazon "QiYi Tori Pyraminx" listing had no picture, so it isn't linked.
- Checked on the real puzzle by Boaz (2026-12-16): a turn is a third of a turn, and `R` clockwise moves the front's right strip up, as the model has it.
