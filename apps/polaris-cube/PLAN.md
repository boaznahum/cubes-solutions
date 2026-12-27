# Polaris Cube: the app (#154)

**First part: the Polaris as a live cube to turn, "Under construction".** Then the guide's steps (Boaz, 2026-12-27: they may begin), their words and the voice. Every picture is drawn by the app from the model: no picture file of the guide in the app (Boaz, the same day). Photos of the reader's cube are not decided yet.

| Part | State |
| --- | --- |
| Shape, colours, lamps, sequences and texts from the guide's files (`build/from_guide.py`) | done, from `real3d.py` of 6593f15 |
| The live drawing (`src/render.js`), beside Blender's pictures (`test/look.cjs`) | done |
| The page: menu, "About" (its photos sentence goes with #180, later), the cube and its buttons, a finger turns the whole cube | done |
| What the buttons do (`src/live.js`): turns, twists, undo, reset, scramble; every tap is played | done |
| The motion, only in `step()` of `src/cube.js` | as in the draft clip; **may change** |
| A solver for tests only (`test/solver.py`), and every position against `model.py` (`test/states.py`) | done |
| The sequences with <<, Next, >> (`src/player.js`) | the buttons' logic is done; waits for the guide |

| The guide's three steps without a page: the colours that a reader sees (`src/see.js`), the rules (`src/engine.js`), the whole solve (`src/way.js`) | done; `test/way.py` judges every answer |
| The page of Step 1 with ready cubes and "Scramble a cube", then the stars, then the leaves and the end; "I'm lost", both languages, the voice; an icon drawn from the model | to do, in this order, each live after the QA's yes |

What isn't there yet has no button.

**What the app itself assumes about the puzzle:** there are stars, corners and leaves (6, 8, 24); the pieces of one kind have the same shape; the half click is 60 degrees and a click 120 (`step()` in `src/cube.js`); all 8 corners are twisted before a turn; a dark ball is in the middle. Everything else is read from the guide's and the clips' files, so a better model needs only `python3 build/from_guide.py --shape`.

**Part 1 is live** (0.1, 2026-12-27). **Part 2, the guide's steps: the plan is in [#154](https://github.com/boaznahum/cubes-solutions/issues/154#issuecomment-8121431840).** The first of its parts, the logic, is done.

## Tests

```
python3 test/qa.py                                # all of it, about 7 minutes
node test/live.mjs; node test/player.mjs          # the buttons, without a page
python3 test/solver.py                            # it solves every position
python3 test/states.py [HOW_MANY] [SEED]          # each position after each move, against model.py
python3 test/rests.py                             # the two sequences, against the clips' moves.py
node test/page.cjs [OUT_DIR]                      # the page on phones
python3 test/way.py [NAME] [HOW_MANY] [--count]   # the guide's steps (src/engine.js) on mixed cubes, every answer judged with model.py; broken: is it strict?
node test/keep.cjs [live]                         # a reload keeps the cube, Undo, corner and view; Reset forgets them; something unreadable does no harm
node test/slow.cjs                                # a slow phone gets coarser pictures while the cube moves, a quick one or a resting finger doesn't
node test/buttons.cjs 390 664 [OUT_DIR]           # the buttons and the finger, for each screen: 320 568, 375 547, 844 390 (minutes: without a graphics card the cube is drawn slowly)
python3 build/from_guide.py --check               # is what the app has made from the files of this checkout?
python3 test/stills.py DIR; node test/look.cjs DIR OUT.png       # the cube beside Blender's pictures (pip install bpy shapely==2.2.0)
python3 test/colours.py DIR OUT.png               # after these two: the colour of each star, to fit the light
```

**To do, from the common page** ([the features](../HOW-TO-MAKE-AN-APP.md#the-features), column "polaris app"): all that comes with the steps. A reload keeps the cube already (`keep()` and `open()` in `src/live.js`, `save()` in `src/app.js`: the moves are stored, with a number for their form); with the steps it must keep the step too.

**After the steps:** enter the cube by hand, colour by colour, without photos (#193). The 2x2 app builds it first (#189) and shares what fits all apps.

Two things that look like faults and aren't:

- Single dark dots along the hairline between a leaf and its corner, in a picture of 800 points or less: the hairline is thinner than a point there. The page draws at least 2 points for each of the screen's, and in twice the size they are gone.
- `apps/shared/test/loader.cjs polaris-cube` stops with an error: it waits for the button `#choose`, which this app doesn't have yet.
