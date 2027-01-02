# The Redi Barrel app: the plan

Issues: #326 the engine, #327 the barrel in 3D, #328 by hand, #329 the guiding, #330 photos. The whole puzzle: [`tools/redi-barrel/PLAN.md`](../../tools/redi-barrel/PLAN.md), lines 10 to 14. The page comes from `../2x2x3`, with the same names of files and ids.

## Where the guide leaves a choice

| | The guide says | The app does |
| --- | --- | --- |
| 1 | turn a corner once or twice until it lies flat | once: `1` or `1i`; it says that two turns the other way do the same |
| 2 | fill one place after the other | from the place at the top left, then the next one round the end |
| 3 | two end edges of one colour | the one in the launch position if it fits, then the nearest one below, then one at the top |
| 4 | hold the corners of a long edge at the front left or right | the fewest turns of the whole barrel |
| 5 | four wrong at the last end: once, from any side | as it is held |
| 6 | a turn of the whole barrel before and after the turning over | only one, after it |

**Beginner** gives the reasons, says where each corner number is when it comes for the first time, and waits after each thought. **Advanced** says what to do. Both make the same turns: the guide has one way for each case.

## By hand

Four pages: the upper end, the two long places in front, the two at the back, the other end. The corners have their colours already, because a corner never leaves its place; a `?` says that the way it lies is still open.

## What it can't do yet

- **No voice** (#329): the text rolls by itself. Nothing on the page promises a voice.
- **No photos** (#330): they wait for photos of a scrambled barrel.
- **No free play** (the row in `CAPABILITIES.md` is `todo`).
- `help.js`, `auto.js` and `bar.js` in `../shared/` say "cube" in a few sentences; they have no words for another puzzle yet.
