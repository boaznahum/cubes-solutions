# The 2x2x3 app: the plan

Issues: #300 set up, #301 the solution, #302 the guiding, #303 the first screen, #304 photos, #306 on the site; later #308 the voice, #309 the real look. The whole cube: [`tools/2x2x3/PLAN.md`](../../tools/2x2x3/PLAN.md). Copied from `../2x2`, same names of files and ids.

## Where the guide leaves a choice

| | The guide says | The app does |
| --- | --- | --- |
| 1 | turn `U`, `D` or `E` until ... | the shorter way: `U'`, not `U` three times; `D2` is one turn |
| 2 | Step 3: turn `E` until a middle piece fits | `E` to the nearest position with a piece that fits: `E`, then `E'`, then `E2` |
| 3 | no piece fits in any position | the app sees it without turning `E` round, and says so |
| 4 | hold the cube with ... in front | the fewest turns of the whole cube |
| 5 | a step that is done already | the first words say so, and it goes on |

## Beginner and Advanced

Beginner gives the reasons, and has one sequence for each job. Advanced says what to do, runs a case to its end, uses the guide's **two shorter sequences** (no pair in Step 2; one piece that fits in Step 3), and **starts from a white layer that is in order already.** On average 29.9 turns instead of 34.5, at most 48 instead of 68 (all 241,920 positions).

## The photos

- **The shape of a face says much:** a photo is read with three nets (2x2, 2x3 standing, 2x3 lying), and the best fit wins. Two small faces and four sides, or the page says which photos to look at.
- The four sides in any order and any way round, and the two small faces in four turns each: 1,536 ways. All cubes that fit are kept; more than one: "Which one is your cube?", with the reader's own photo.
- **The light** is the one in which there are six colours: white and yellow four times and only on the small faces, the other four colours six times.
- **A strong reflection:** the colour of a square is taken beside the spot, and `readFace` says how much brighter the spot is (`glare`). On such a square some white light may lie, and it costs little; on others it costs a lot (#311).
- **A burnt square:** where the lamp makes a square pure white, its colour is gone. It is no witness against any colour (`BURNT`); the other squares and the pieces say which it is. When two such squares can change places, there are two cubes, and the app asks (#311).
- **A rival is another cube,** not the same cube read in another way. For every way to place the photos the two best cubes are kept, so that the second one is seen (#311).
- **Each photo has its own light.** Its colour stays near that of all photos, but how strong it is, is free: a photo may be four times darker. A photo that was too bright and was made darker later has a ceiling below 255: where several squares stop at the same value.
- **The pieces help with the light:** when they say another colour than the square by itself, the light is looked for once more with it.
- The app asks, and never guesses, when another cube is nearly as likely (`RIVAL`), and also when the colours are far from any light and the photos fit a cube only when they are bent a lot (`HARD`, `UNSURE` in `src/assemble.js`).

## What it can't do yet

- **No voice** (#308): the text rolls by itself. Nothing on the page promises a voice.
- **Real photos** (#309): so far only made-up ones were read. The colours and the look of the cube are not yet those of Boaz's own.
