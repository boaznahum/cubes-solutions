# The 2x2 app: the plan

Stages: 1 the solution (#172), 2 the guiding with ready cubes (#173), 3 photos (#174), 4 the voice (#175), 5 on the site (#176), 6 Hebrew (#177). The whole: #166. Copied from `../beginner-3x3`, same names of files and ids. The guide: `guides/2x2/`, with its Step 2 of 2026-12-27 (Boaz, #197): one corner in its place, held at the front right; then the other three are counted.

## Where the guide leaves a choice

| | The guide says | The app does |
| --- | --- | --- |
| 1 | Step 1a: any corner with white | **the one that begins the longest row of white corners that fit together already** (1 cube in 5 has such a row). No two fit: a corner with white on top already, the front left one first, then round with `y`; none on top: the first white one at the front, then on the right, back, left, bottom |
| 2 | Step 1b: the next corner | fixed by the guide: white and the front colour of the done corner |
| 3 | "turn `D` (or `U`, `y`) until ..." | the shorter way: `U'`, not `U` three times. Only Step 3 always uses `U'`, as the guide says |
| 4 | Step 2: turn `U` until a corner is in its place | the least turn of `U` that does it (`U` or `U'` before `U2`), then of these corners the one with the least turn of the cube: front right, beside it, across. Advanced looks for two: one `U` at a time, counted after each |
| 5 | Advanced, two across from each other: any side may be in front | as the cube is held now |
| 6 | Step 3: "then turn `U` until the sides match" | the shorter way |
| 7 | a step that is done already | skipped, and the first words say so |

Choice 1 in numbers (`tools/2x2/app/first_corner.py`, 900 random cubes, turns of Step 1): any corner 21.3 on average, the longest row 20.7. The best of the four would be 17.0, but no reader can see which one that is. So the rule is taken because it is easy to see, not because it is short.

**What the app must say, from the QA (2026-12-27):** when it takes a row that fits already, why, in the words of the page: "these two fit already: the same colour in front".

**The two ways differ in Step 2 only** (Boaz, 2026-12-27). Beginner knows one sequence: one corner is held at the front right, the other three go round, once or twice; is only one of these three in its place (parity), it does the sequence twice with `U2` between, and counts again (#197). Advanced knows a second one that swaps two corners side by side: one in its place: turn on; two across: the sequence once, and count again. All 24 arrangements, held in 4 ways: 16.4 turns on average and 35 at most, Advanced 11.7 and 24 (`test/places.mjs`).

**The first corner can be anywhere,** so the whole cube may have to turn sideways: `z` and `z'` (and `x`, `x'`). The guide has no letter for these, it says "turn the whole cube". So the app always says with the letter what happens: "Turn the whole cube, z: like F, so the left face comes to the top."

**Always white first,** also in Advanced: the guide's words are for white. The 3x3 app's start from another colour that is done already isn't taken over.

## Beginner and Advanced

As in the 3x3 app. Beginner gives the reasons and waits after each turn the first time that a case comes; Advanced says what to do and runs a case to its end. The moves are the same: the guide has one sequence for each job.

## The photos: no centres

- A photo doesn't say which face it is. Every order and every way round is tried: the first photo stays in front, 5! x 4^5 = 122,880 ways, and the corners decide. Most ways end after three faces.
- **How many cubes fit the same six photos** (`tools/2x2/qa/photo_fits.py`, by the QA, 20,000 random cubes): about 94 of 100 fit one cube only. The most seen is 10, so there is no fixed limit anywhere. With only Step 3 left: one, in all of 2000 (`tools/2x2/app/photo_ways.py`, the first count).
- **So "Which one is your cube?" comes for about 1 scrambled cube in 16.** The app never chooses. More than four cubes: the rule of the common page, one question after the other.
- **How to name a face** has to be asked first (Boaz, 2026-12-25, common page: an even cube has no middle square). Suggestion: by the reader's own photo. "Hold the cube with this face in front, as in your photo", with the photo beside it. It is true for every cube, and needs no name of a colour.
- **The colours:** the shared `light.js` finds the light from the six centres, which are six known, different colours. Here: 24 squares, each colour four times. That stands in the app's own `src/assemble.js`, with the small functions that `light.js` already exports.

## What in the shared code and the 3x3 app expects centres, edges or three layers

| Part | What it expects | For the 2x2 |
| --- | --- | --- |
| `shared/net.js` | nothing: `n` is a parameter | `n: 2, between: true`, else the 3x3's numbers: finds every face in the made-up photos, but not from very far away |
| `shared/light.js`, `colourReader` | a middle square in each photo, all six different (`centres`, `inLight`, `ownLight`, `shining`) | not used, only `linear`, `labOf`, `under`, `far` |
| `shared/none.js`, `voice.js`, `pace.js`, `menu.js`, `shape.js`, `assign.js` | nothing | as they are. `none.js`: how to hold the cube comes from the app |
| `tiles.js` (no stickers) | nine squares | numbers for four |
| `assemble.js`, `legal.js` | centres name the faces; edges; nine of each colour | new; the Skewb's `assemble.js` also has to find out which face is which |
| `cube.js` | 54 squares, layers -1, 0, 1, centres in `see` and `solved`, `E` | 24 squares, layers -1 and 1; solved: each face in one colour |
| `engine.js`, `guide.js`, `simple.js`, `colours.js` | six steps, centres | new: three steps, corners compared with corners. `simple.js` and `colours.js` go |
| `render.js`, `draw.js`, `arrows.js` | three layers: slabs, plates, half a cube is 1.5 | half a cube is 1; the hidden faces float nearer. The view stays; since 1.1 the look is that of the real 2x2 (#181) |
| `app.js` | the 3x3 net on a photo, 54 letters in the address, `ASK` by middle squares, "the middle square tells which face it is" | those places |

**No shared code has to change for this plan.** Drawing isn't shared yet (#140), so it is copied from the 3x3 app. If `net.js` turns out to need something for a 2x2: an issue "cube infra: ..." first.

## Still open

- How a face is named in "Which one is your cube?": by the reader's own first photo (the manager through the QA, 2026-12-27); Boaz sees it when he looks at the app.
- Photos of a real 2x2, scrambled, one of each face.
