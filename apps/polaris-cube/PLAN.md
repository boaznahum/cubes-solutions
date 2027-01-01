# Polaris Cube: the app (#154)

**First part: the Polaris as a live cube to turn.** The flag "Under construction" went away with 1.0 , was back from 1.10 on (both Boaz, 2026-12-28) and is gone since 1.24 (Boaz, 2026-12-31); the guide lost it in the list of guides on 2027-01-01 (Boaz). Then the guide's steps (Boaz, 2026-12-27: they may begin), their words and the voice (Boaz, 2026-12-28: record it). Every picture is drawn by the app from the model: no picture file of the guide in the app (Boaz, the same day). Photos of the reader's cube are not decided yet.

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
| The page of Step 1: ready cubes, "Scramble a cube", "My cubes", Beginner and Advanced, "I'm lost", both languages, no voice; an icon drawn from the model (`build/icon.cjs`) | done (0.5) |
| The page of Step 2, the stars; hidden faces float beside the cube | done (0.6) |
| The page of Step 3, the leaves, and the end: every corner back half a click | done (0.8), with the QA |
| The voice, both languages, with its speaker at the top | 1.7, live after the QA's yes |

What isn't there yet has no button.

**The files of the guiding:** `say.js` (every sentence; the guide's own come from its page), `he.js` and `words.js` (Hebrew), `script.js` (the steps as data), `parts.js` (a change of the way), `pack.js` (a cube as text), `bank.js` with `cubes.json` (ready cubes, made by `build/bank.mjs`), `draw.js` and `arrows.js` (the puzzle on the page), `app.js` (the page). The live cube is `free.js`, address `#turn`.

**"Straight on":** in Step 1 a corner's colours are read as you look straight at it, and one of its sides is often hidden. So the page shows that corner alone, straight on, beside the cube, and no hidden face: a hidden face floats as a mirror image, and there "anticlockwise" is wrong. In Step 2 the hidden face with the star in question floats at the bottom right (left for the left face), as if you saw it through the puzzle; it goes as the cube moves and comes back with the new colours.

**What the app itself assumes about the puzzle:** there are stars, corners and leaves (6, 8, 24); the pieces of one kind have the same shape; the half click is 60 degrees and a click 120 (`step()` in `src/cube.js`); all 8 corners are twisted before a turn; a dark ball is in the middle. Everything else is read from the guide's and the clips' files, so a better model needs only `python3 build/from_guide.py --shape`.

**Part 1 is live** (0.1, 2026-12-27). **Part 2, the guide's steps: the plan is in [#154](https://github.com/boaznahum/cubes-solutions/issues/154#issuecomment-8121431840).** The first of its parts, the logic, is done.

## Tests

```
python3 test/qa.py                                # all of it, about an hour
node test/live.mjs; node test/player.mjs          # the buttons, without a page
python3 test/solver.py                            # it solves every position
python3 test/states.py [HOW_MANY] [SEED]          # each position after each move, against model.py
python3 test/rests.py                             # the two sequences, against the clips' moves.py
node test/page.cjs [OUT_DIR]                      # the page on phones
python3 test/way.py [NAME] [HOW_MANY] [--count]   # the guide's steps (src/engine.js) on mixed cubes, every answer judged with model.py; broken: is it strict?
node test/guide.cjs [live] [390x664] [he] [steps] [walk] [buttons] [lost] [mixed]      # the guiding, tapped as a reader does; without a part: all five
node test/script.mjs [HOW_MANY]                   # the steps as data on mixed cubes, and is every text there in Hebrew?
node test/hand.mjs [HOW_MANY]                     # the cube by hand: the same cube comes out, every mistake is found; node test/hand_any.mjs: every cube that is let through can be solved; node test/hand_look.cjs DIR: pictures
node test/hand.cjs [live] [he] [320x568]          # entered with taps, a mistake, Undo, reload, "Is this your cube?", the start of the guiding
node build/bank.mjs check                         # do the ready cubes use every case?
node test/guide_look.cjs DIR [he] [advanced] [320x568]; node test/arrow_look.cjs DIR; python3 test/sheet.py DIR      # pictures of every page and arrow, for the eye
node test/lesson.mjs; node test/lesson_look.cjs DIR   # the lessons: is it true what they say; pictures of their pages
node test/keep.cjs [live]                         # a reload keeps the cube, Undo, corner and view; Reset forgets them; something unreadable does no harm
node test/slow.cjs                                # a slow phone gets coarser pictures while the cube moves, a quick one or a resting finger doesn't
node test/flash.cjs [live] [OUTDIR]                # the outline that a sentence names flashes, only that one; in Hebrew too; not with reduce motion
node test/buttons.cjs 390 664 [OUT_DIR]           # the buttons and the finger, for each screen: 320 568, 375 547, 844 390 (minutes: without a graphics card the cube is drawn slowly)
python3 build/from_guide.py --check               # is what the app has made from the files of this checkout?
python3 test/stills.py DIR; node test/look.cjs DIR OUT.png       # the cube beside Blender's pictures (pip install bpy shapely==2.2.0)
python3 test/colours.py DIR OUT.png               # after these two: the colour of each star, to fit the light
```

**To do, from the common page** ([the features](../../how-to-create-a-cube/CAPABILITIES.md#the-features), column "polaris app"): what says "todo" there.

**The cube by hand (#188), version 0.9.** `src/hand.js` on the shared page `apps/shared/byhand.js`. Six sides of 13 fields (star, 4 corners, 8 leaves), their shapes from the model; the cube is in its cube shape.

- *What can be reached:* a turn moves stars, corners and leaves in threes. So corners stay in their two groups of 4 and leaves in their two of 12 (turning the whole cube to the side swaps the groups), and in each group, and for the stars, only an even number of swaps is possible. A corner may be twisted in its place. `possible()` checks exactly this, and `entered()` then finds real moves for the cube with the guide's own way, backwards.
- *A side may be held any way round (#203, version 1.1).* `cubes()` tries the four turns of each side and keeps what can be a Polaris. Nearly always one cube is left; of 21,600 different ones, 13 (3 to 5 moves from solved) had two: then "No" on "Is this your cube?" shows the other. While fields are missing, only two stars of one colour and a colour that is there more than 13 times are faults. All there and no cube fits: the sides are turned so that the fewest faults are left, and those are framed. `node test/hand_turned.mjs`, and `hand.cjs turned` with taps.
- *Proof:* `node test/hand.mjs 1000`: 1,000 mixed cubes come out the same; a wrong colour, two swapped stars, corners or leaves and a leaf the wrong way round are found, and the frame is on them. When two whole pieces of one group have changed places, the app frames the whole group: which two it was can't be known.
- *Fewer taps:* `node build/hand_taps.mjs`: of the last two sides about 8 and 12 of the 13 fields are sure from the others. An idea, not built (the QA, 2026-12-28: first see how the entry feels); it needs a small addition to the shared page.
- *Then:* "Is this your cube?" shows all six sides in two pictures. What was entered stays, also after the start.
- *To do in the shared page (infra):* other words than "squares" (the QA knows).

**Hebrew words, also for the guide when it gets its Hebrew:** turn = סיבוב, twist = פיתול, click = נקישה (the QA, 2026-12-27).

One thing that looks like a fault and isn't:

- Single dark dots along the hairline between a leaf and its corner, in a picture of 800 points or less: the hairline is thinner than a point there. The page draws at least 2 points for each of the screen's, and in twice the size they are gone.
