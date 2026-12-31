# Bandaged 3x3 with 2x1 tiles: the videos

**Status (31 December 2026):** prepared for V1 (#252). No script, voice or film yet: they wait for the guide's page (G3, #244). Boaz's rules for a video: [`PRINCIPLES.md`](../../bandaged-5x5/video/PRINCIPLES.md) and `HOW-TO-MAKE-A-GUIDE.md`, sections 6 to 8. The plan: [`PLAN.md`](../PLAN.md).

| File | What it is |
|---|---|
| `make.py` | script to video, after the 2x2's: drawn cube, logo, address, voice, time for the Hebrew |
| `cube.py` | the only file that knows the puzzle: tiles, allowed turns, names, flat drawing. **A stand-in** on the QA's `../scramble.py` until `model.py`, `words.json` and `look.json` are approved; its docstring says what to change |
| `stills.py` | every scene of a script on sheets, in seconds |
| `check.py` | the cube and all commands, with made-up words: run it after a change here and after the guide's model comes in |

## The commands

As in the [2x2](../../2x2/video/README.md): `voice`, `room hebrew`, `solve FILE`, `title`, `text`, `card`, `show`, `same`, `shadows left back bottom` / `off`, `during shadows ...`, `speed`, `wait`, `do`, `play STEP SECONDS`. Different here:

| Command | What it does |
|---|---|
| `colour all` / `none` / `yellow green red, white blue orange` | the blocks in colour, by the colours of their corner (or centre); a step's name when `STEPS` has it |
| `outline yellow green red` / `none` | pink round these blocks |
| `outline blocks U` | pink round the blocks with a tile in the way of `U`; it stops if nothing is |
| `follow yellow green red: F R F' ...` | what the moves will do, before they are done: the block pink, its new place cyan, a purple arrow. The place is worked out, not typed; the next `do` must bring it there |
| `goal 1 5 all`, with `keep` at the end | the goal of step 1 of the solve, 5 seconds, what is in colour then; `merge` ends it after a `do` (`play` merges by itself) |

It stops at: a blocked turn (it names the tile), `do B` without the back face, a `follow` whose block or place nobody sees (it says which shadow face), a turn of the whole cube.

## What the bandaged 5x5 taught, and what it means here

- **A blocked turn is the subject.** There the tiles in the way are outlined and said before the way round them: `outline blocks`.
- **The hard part is to see which case it is** (Boaz): first the guide's picture and how to recognise it, then the turns. The step about the shape needs this most.
- **Real cubes for the cases** are found by a program and kept in a file, never typed (`step3_cubes.py` there). Here: from the program of G2.
- **One solve through all films,** found by a program that prefers a short one that meets many cases (`pick_scramble.py` there, `solve.py --pick` in the 2x2). Cases that it misses come after it, on other cubes.
- **A changed step cost:** film, subtitles, both voices, the full film and its chapters. So stills first, voice last.
- **Time for the Hebrew from the start** (`room hebrew`): the 5x5's Hebrew had to be shortened to fit.
- **New ones have** Umbriel in both languages, pink outlines, logo and address; the finished 5x5 films don't.

## After G3, in this order

1. `cube.py` onto `model.py`, `words.json`, `look.json`; `check.py`.
2. The guide's own pictures beside the cube (`picture` in the 2x2's `make.py`): needs the page's pictures.
3. `solve.txt` from the method's program; `part1-story.txt`; `make.py --check`; stills to the QA. Then the steps.
4. The drawn films. After Gate 2, V2 (#253): `realistic.py` on the guide's cube, thumbnails, YouTube texts, Hebrew voice, the order to the home computer, the cube in `tools/drive_videos.py`.

## Open, for the Guide's pictures

- **The pair yellow-green-red can't be seen on the solved cube:** all its tiles are left, back or bottom. A goal picture with this pair needs shadow faces, and `goal` has none yet. The film will follow the guide's goal pictures.
- **With all three shadow faces the cube gets small** (about 60% of its size alone). One or two at a time read better.
- **Three pairs with three arrows at once are crowded.** One pair at a time, as `follow` can, is clearer.
