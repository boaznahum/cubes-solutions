# The Redi Barrel app: the plan

Issues: #326 the engine, #327 the barrel in 3D, #328 by hand, #329 the guiding, #330 photos. The whole puzzle: [`tools/redi-barrel/PLAN.md`](../../tools/redi-barrel/PLAN.md), lines 10 to 14. The page comes from `../2x2x3`, with the same names of files and ids.

## Where the guide leaves a choice

| | The guide says | The app does |
| --- | --- | --- |
| 1 | turn a corner once or twice until its flat side is on top | once: `R` or `R'`; it says that two turns the other way do the same |
| 2 | fill one place after the other | from the place at the top front, then the next one round |
| 3 | of two identical edges take the easier one | front right, front left, then the nearest one lower down, then one in a wrong place at the top |
| 4 | bring a lower edge to the front right or left with corners at the bottom | the fewest turns, and corner D before one without a letter; such a one is named by its place ("the bottom corner at the back right") |
| 5 | four wrong in the last layer: once, from any side | as it is held |
| 6 | a turn of the whole barrel before and after the turning over | only one, after it |

**The two edges of a colour are identical.** The app never asks or says which one it is. "Solved" is: each place has the correct kind of piece in the correct colour. In the drawing an edge settles into the shape of its place while the corner turns (`settled` in `src/barrel.js`, `melt` in `src/draw.js`), so a barrel with two of them exchanged also looks solved. By hand, any arrangement with the correct number of each piece is a barrel.

**Beginner** gives the reasons, says where each corner letter is when it comes for the first time, and waits after each thought. **Advanced** says what to do. Both make the same turns: the guide has one way for each case.

## By hand

Four pages: the upper end, the two places of the middle layer in front, the two at the back, the other end. The corners have their colours already, because a corner never leaves its place; a `?` says that the way it lies is still open.

## What it can't do yet

- **The voice** (#329, 2027-01-02): 143 sentences in each language, Umbriel. `R'` is "R prime" and "אר גרש".
- **No photos** (#330): they wait for photos of a scrambled barrel.
- **No free play** (the row in `CAPABILITIES.md` is `todo`).
- `help.js`, `auto.js` and `bar.js` in `../shared/` say "cube" in a few sentences; they have no words for another puzzle yet.
