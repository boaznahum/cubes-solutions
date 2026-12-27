# Polaris Cube: the app (#154)

**Part 1: the Polaris as a live cube.** No solving yet: guiding from a scrambled cube, photos and voice come later, and no solution step that Boaz hasn't approved.

| Part | State |
| --- | --- |
| Shape, colours, sequences and texts from the guide's files (`build/from_guide.py`) | works; **stopped**, see below |
| The motion without a picture (`src/cube.js`), and `rests()` for the QA's test | works; **stopped** |
| The live drawing (`src/render.js`) | first version, not on the page; **stopped** |
| What the buttons do (`src/player.js`): <<, Next, >>, Slow / Normal / Fast | done, tested without a page |
| The page with the menu and "About" | begun |
| The two sequences on the page, the back star floating | waits |

**Stopped on 2026-12-26 (the QA, in the talk):** Boaz says that the clip isn't close to his cube. Until the model of the puzzle is right, nothing is drawn or turned on the page.

**What the app itself assumes about the puzzle:** there are stars, corners and leaves (6, 8, 24); the pieces of one kind have the same shape; the half click is 60 degrees and a click 120 (`step()` in `src/cube.js`); all 8 corners are twisted before a turn; a dark ball is in the middle. Everything else is read from the guide's and the clips' files, so a better model needs only `python3 build/from_guide.py --shape`.
