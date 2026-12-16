# 3x3 Octahedron

Page: https://boaznahum.github.io/cubes-solutions/guides/3x3-octahedron/

A 3x3 cube mechanism inside an octahedron, also called Trajber's Octahedron.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page: the pieces, how to hold it, notation, the 180° tip fix, why it works |
| `model.py` | The puzzle model; checks every sequence on the page |
| `figures.py` | Draws `img/hold.svg`, `img/turns.svg`, `img/fix.svg` and `img/icon.svg`. The three turns come twice: `img/turns.svg` 2 wide for phones and `img/turns-wide.svg` 3 wide for screens 700px and up, and in print; the page's `<picture>` picks the wide one |

## Pieces

| On the octahedron | On a 3x3 | Stickers |
| --- | --- | --- |
| Tip (6) | Centre | 4 small stickers, so its turn is visible |
| Triangle in a face (8) | Corner | 1 triangle, so its twist is not visible |
| Two strips along an edge (12) | Edge | 2 strips |

## Notation

Hold the tip to fix up (U). Any other tip faces you (F); R and L are the tips on your right and left. `U`, `R`, `L` (and `D`, `F`, `B` in the model) turn the part around that tip 90° clockwise, seen from outside the tip. `'` is the other way, `2` is 180°.

## Colours (from Boaz's photos)

Around the tip in the photos, clockwise seen from outside: pink, blue, orange, yellow. The tip's four stickers were each on the opposite face (the tip was turned 180°). The other four faces' colours aren't known yet. The icon's two lower colours are made up.

## Assumptions (from photos, not yet checked on the puzzle)
- The drawings: each face has 7 stickers (a rhombus at each tip, a strip along each edge, a triangle in the middle). The cut position (`A` in `figures.py`) is read off the photos. The lower faces are drawn grey because their colours aren't known.

- The mechanism is a plain 3x3 with its axes through the tips, so each turn is 90° around a tip.
- The turning part around a tip is one third of the puzzle, as on a 3x3 (the pictures draw the cut at an approximate depth).
- The face triangle has one sticker, so corner twist can't be seen.

## The sequences (all in `model.py`)

| Name | Moves | Effect |
| --- | --- | --- |
| Tip fix | `(U R L U2 R' L') ×2` | turns only the top tip, 180°. Same result whichever side tip faces you |

`model.py` also checks the turn directions used on the page, and that tip quarter turns and face-triangle swap parity always match (300 random scrambles). That's the reason a single tip at 90° can't happen.

## Sources

- Puzzle and pieces: [TwistyPuzzles museum: Trajber's Octahedron](https://twistypuzzles.com/museum/museum_showitem.php?pkey=401), [Jaap's Puzzle Page: Octahedron](https://www.jaapsch.net/puzzles/octahed.htm).
- Tip fix: the standard supercube 180° centre turn. [Speedsolving wiki: Supercube](https://www.speedsolving.com/wiki/index.php/Supercube) gives `(L R U2 L' R' U)2`, the same sequence from a different start. [Dan Hoey on Cube-Lovers, 1981](https://www.math.rwth-aachen.de/~Martin.Schoenert/Cube-Lovers/Dan_Hoey__Re__Supergroup.html) gives `(U LR UU L'R')^2`, from Singmaster's book.

## Open items

- A photo on a plain background. The old photo (on a white desk) lost its sticker colours when the background was removed with rembg, so it was taken off the page (2026-12-16 rule).

- A full solving method.
- Colours of the four lower faces; check the assumptions on the real puzzle.

## Picture versions

Picture links carry a version tag (`img/x.svg?v=3`) so browsers fetch new pictures. When you re-run `figures.py` and a picture changes, raise the number in `index.html`.
