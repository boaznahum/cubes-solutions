# 3x3 Octahedron

Page: https://boaznahum.github.io/cubes-solutions/guides/3x3-octahedron/

A 3x3 cube mechanism inside an octahedron, also called Trajber's Octahedron.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page: the pieces, how to hold it, notation, solving with the tips right, the 180° tip fix, why it works |
| `model.py` | The puzzle model; checks every sequence on the page |
| `figures.py` | Draws every SVG in `img/` from `model.py` states (sticker colours come from the model): `hold`, `turns`, `fix`, `colours` (solved, from above and below), `sides` (the side-tip flow: forks into three cases and joins again), `corner` (a top triangle going up) and `icon`. The three turns come twice: `img/turns.svg` 2 wide for phones and `img/turns-wide.svg` 3 wide for screens 700px and up, and in print; the page's `<picture>` picks the wide one |

## Pieces

| On the octahedron | On a 3x3 | Stickers |
| --- | --- | --- |
| Tip (6) | Centre | 4 small stickers, so its turn is visible |
| Triangle in a face (8) | Corner | 1 triangle, so its twist is not visible |
| Two strips along an edge (12) | Edge | 2 strips |

## Notation

Hold the tip to fix up (U). Any other tip faces you (F); R and L are the tips on your right and left. `U`, `R`, `L` (and `D`, `F`, `B` in the model) turn the part around that tip 90° clockwise, seen from outside the tip. `'` is the other way, `2` is 180°.

## Colours (from Boaz's photos)

Upper half, clockwise seen from above: orange, yellow, pink, blue. Lower half, clockwise seen from below: purple, white, red, green. Purple is under orange. Read off Boaz's photos (`img/photo-tip-turned.png`, `img/photo-bottom.png`, 2026-12-17, background removed with rembg `isnet-general-use`; the mask was filled to its convex outline because rembg left the light stickers half transparent).

## Assumptions (from photos, not yet checked on the puzzle)
- The drawings: each face has 7 stickers (a rhombus at each tip, a strip along each edge, a triangle in the middle). The cut position (`A` in `figures.py`) is read off the photos.

- The mechanism is a plain 3x3 with its axes through the tips, so each turn is 90° around a tip.
- The turning part around a tip is one third of the puzzle, as on a 3x3 (the pictures draw the cut at an approximate depth).
- The face triangle has one sticker, so corner twist can't be seen.

## The sequences (all in `model.py`)

| Name | Moves | Effect |
| --- | --- | --- |
| Tip fix | `(U R L U2 R' L') ×2` | turns only the top tip, 180°. Same result whichever side tip faces you |
| Side tip in front | `F2 D`, then `F`, `F2` or `F'`, then `D' F2` | parks the cross edge, turns the front tip until it is upside down, brings the edge back (the last `F2` flips the tip right). The model checks all three, that the cross is out of the front layer while `F` turns, and that the three middle turns all reach the same state |
| Triangle up | `D' R' D R` | the triangle on the lower face under the upper front right face goes up into it; rest of the top layer and all tips stay |
| Triangle down | `R' D' R D` | the reverse: takes a wrong top triangle down |

The model also checks that the beginner 3x3 page's layer 2 and 3 sequences (its steps 3 to 5) never turn a side tip or the bottom tip, which the page's Step 4 relies on.

`model.py` also checks the turn directions used on the page, and that tip quarter turns and face-triangle swap parity always match (300 random scrambles). That's the reason a single tip at 90° can't happen.

## Sources

- Puzzle and pieces: [TwistyPuzzles museum: Trajber's Octahedron](https://twistypuzzles.com/museum/museum_showitem.php?pkey=401), [Jaap's Puzzle Page: Octahedron](https://www.jaapsch.net/puzzles/octahed.htm).
- Tip fix: the standard supercube 180° centre turn. [Speedsolving wiki: Supercube](https://www.speedsolving.com/wiki/index.php/Supercube) gives `(L R U2 L' R' U)2`, the same sequence from a different start. [Dan Hoey on Cube-Lovers, 1981](https://www.math.rwth-aachen.de/~Martin.Schoenert/Cube-Lovers/Dan_Hoey__Re__Supergroup.html) gives `(U LR UU L'R')^2`, from Singmaster's book.

## Open items


- Try the solving steps on the real puzzle.
- Check the assumptions on the real puzzle.

## Picture versions

Picture links carry a version tag (`img/x.svg?v=3`) so browsers fetch new pictures. When you re-run `figures.py` and a picture changes, raise the number in `index.html`.
