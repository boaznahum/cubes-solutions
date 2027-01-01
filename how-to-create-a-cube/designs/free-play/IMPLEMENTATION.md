# Play with the cube: how to build it

The design: [`DESIGN.md`](DESIGN.md), chosen on 2027-01-01. **Nobody starts before the 3x3 app is finished and Boaz says so.** The 3x3 first; the others after he has tried it.

**A working sample of all three steps** is in [`tools/designer/free-play/`](../../../tools/designer/free-play/): `python3 tools/designer/free-play/make.py OUT.html` makes one file to open in a browser, `node tools/designer/free-play/check.cjs OUT.html` tests it with real touches. It draws with the 3x3 app's own `render.js`. Take the numbers and the way; write the modules in the manner of `apps/shared/`.

## Who owns what

| File | What | Who |
| --- | --- | --- |
| `apps/shared/play.js`, new | the screen, its words and looks, the row of waiting moves, Undo, Scramble, Reset, what is kept, the way back | infra |
| `apps/shared/touch.js`, new | only numbers: the view, the square under the finger, the layer that is meant, its angle, the quarter turns at the end. From `touch.js` of the sample | infra |
| `src/play.js` of each app, new | what this puzzle can do (below), and its two buttons to open it | the App session |
| `src/render.js`, `src/cube.js` of each app | a cube seen from another side; the moves that it doesn't know yet | the App session |

What an app passes in: `letters` (the buttons; a second set or none) · `cube()` (a copy of the one on the screen) · `solved()` · `turn(cube, move)` · `blocked(cube, move)` or nothing · `spec(move)` (axis, layers, quarter turns) · `show(canvas, cube, turning, view)` · `n` (layers) · `scramble()` · `bar`, to hold the guiding.

**What is there already:** the Polaris app has a screen "Turn it" (`src/free.js`, `src/live.js`), with a view that turns, Undo, Scramble, Reset and a cube that is kept. `Live` is the model for the row of moves, `goOn()` and `save()` for what is kept, `moving()` for a slow phone (coarser pictures while something moves).

## Step 1: the buttons

1. **Open and close.** As the page "Moves" (`apps/shared/moves.js`) does it: it lies over the guiding, `bar` holds the guiding, and every way back (Back, the phone's own, Escape) closes it. Voice and Auto stop. Play with `cube.copy()`: the guiding gets it only after "Yes" (below).
2. **The pencil** stands at the end of the line of `#title`, 44 x 44, on every page of the guiding; the title wraps beside it. Not in the top line: at 320 points its icons fill it. Not in a lesson (`inLesson()`). A turn on its way: as with "I'm lost", `turned` counts what is done; the played cube is that of `history(steps, at)[0]`, in its real colours (`real()` in `colours.js`).
3. **The row of moves:** `done` has every move that counts, also those that wait; `row` those that still have to be shown. A tap adds to both. Undo takes the last of `done` and adds its inverse to `row`. So nothing is refused while something turns.
4. **Times,** in `pace.js`: `playTurn: 250`, `playQuick: 110` (more are waiting), `playSnap: 150` (the finger let go). The speed button of the guiding doesn't change them.
5. **3x3: `cube.js` knows no M and S.** In `spec()`: `M` is `[0, [0], times]` (as L), `S` is `[2, [0], 3 * times % 4]` (as F). The guide's own sequences must come out as before: `python3 model.py` and the tests of the app.
6. **Keep** under `<app>-play`: a number for the form, the cube at the beginning, `done`, the view. Write it after each move; in `try`.
7. In step 1 alone the picture is that of the guiding with the flat faces, without grey, outlines and signs.

## Back into the solution

It comes with step 1. The 3x3 has nearly all of it: "I'm lost" compares and goes back, `begin()` guides any cube.

1. **When the pencil is tapped, keep** the page `at`, `turned` and whether it was talking, as `lostBtn` does with `left` and `talked`, and `parts`. That is what "No" needs.
2. **Changed?** Compare the colours of all squares in one and the same hold (`held()`), so that turning the whole cube is no change. Not changed: `resume(left, talked)`, as `lostBack`.
3. **The new solution:** `parts = [first(held(played).colours, wayNow())]`, `made(parts, rules)`, not yet put in the place of the old one. **The page to go to:** the first one with a turn, and then back to the first page of the same step (`stage`). None with a turn: solved, the last page.
4. **The page that asks** has the looks of `#lost`: how to hold it (`hands()`), the cube with all faces, the question, the buttons. The hold is the one of the page to go to (`next[at].cube`), not the one in which it was played.
5. **Yes:** now the new parts replace the old ones, `address('')` (it is no ready cube any more), the same id in "My cubes", `keep()`, `go(at)`. **No:** the old `parts`, `at` and `resume(left, talked)`. **Until the answer the old ones are what is kept:** a reload on this page must lose nothing; the played cube is under `<app>-play`.
6. **Every app has to answer for itself: can it solve every cube that can be played?** The 3x3 can: `tools/designer/free-play/goes_on.mjs` played with pages from whole solutions, 732 cubes, all solved. An app that begins from certain positions only (Bandaged 5x5, Polaris) has to check it first. Where it has no answer: say so on the page that asks, without "Yes".

## Step 2: the view

1. **The shader stays as it is.** The 3x3, the 2x2 and both Bandaged apps look from one fixed place, but every piece has a matrix `turn`. So turn the cube and not the camera: `solid(S, shown, marks, t, view)` with `view` from `held()` of the sample, and `view` or `view * layer` in the place of `ONE` and `layer`. Three places in the 3x3's `solid()`, all in `make.py`: `moved`, `turnOf`, and `seen(ONE, n)` of the clear rings. The lamps stay beside the reader, so the cube is lit from every side.
   - Without `view` the picture must be the same as before, to the last point: the guiding uses the same function.
   - Skewb and Polaris have a camera with `yaw` and `pitch` already.
2. **The view** is `{yaw, pitch}`, at first 45 and 35.26 degrees: exactly the picture of the guides. `pitch` from -80 to 80.
3. **The finger:** `touched()` gives null beside the cube: then this finger turns the view. It is decided when the finger comes down, and not again. `yaw -= dx * k`, `pitch += dy * k`, with `k` so that the front of the cube stays under the finger. With two fingers each moves it half.
4. **The size:** 88% of the smaller side of the box for the diagonal of the cube, √3 · n pieces. It is the same from every side: the cube doesn't grow and shrink while it turns.
5. **The letters:** `round(yaw)` is the number of quarter turns, `named(letter, turns)` the letter of the cube for the letter on the button. `done` keeps the letters of the cube; the line of words shows them as they are seen now. M, S, x and z change their letter and sometimes their direction: `turned()` in the sample.
6. `touch-action: none` and no selecting on the canvas; `setPointerCapture`; one picture for each frame (`requestAnimationFrame`), however often the finger is reported.

## Step 3: the finger on a layer

1. **Down:** is something turning or waiting? It is done at once, then the finger counts. cubesolve refuses a swipe during a turn; a quick reader loses moves that way. `touched()` gives the side and the place on it. A side seen at less than 10 degrees can't be touched.
2. **Which layer:** after 10 points of way `meant()`. Two layers go through each square. For each: the direction in which the side moves when it turns (axis × the side's normal), as it looks on the screen; the one nearer to the finger's way wins. Is the difference below .12: wait, to 24 points at most, then the better one.
3. **While it moves:** `angle()`, at most half a turn to each side. Take off the 10 points, and **never more**: on a slow phone the whole flick comes as one report.
4. **Up:** `quartersAt()`: the nearest quarter turn. Nearest is none, but it was more than a tenth of a quarter and faster than .002 radians in a thousandth of a second: one turn. The speed is that of the last 80 thousandths, **by `e.timeStamp`**, not by `performance.now()`: a slow phone hears of it late. The sample had this fault at first.
5. **Blocked** (the Bandaged apps): the layer goes 5 degrees with the finger and no further, goes back at the end, and the line of words says why.
6. **`pointercancel` or a second finger:** the layer goes back, no move.

## The cubes

| Cube | Buttons | View | Finger |
| --- | --- | --- | --- |
| 3x3 | as designed | `view` in `solid()` | `n = 3` |
| 2x2 | twelve; the second set only `x y z` | the same | `n = 2` |
| Bandaged 3x3 | twelve, no M E S; blocked ones pale | the same | `n = 3`, the outer layers; blocked |
| Bandaged 5x5 | twelve; second set: to be agreed with its team (`Uw`, `u`, M E S) | the same | `n = 5`; blocked |
| Skewb | its model knows only `R` and `L`: those, their `'`, and the whole cube | its own camera | its own numbers: the cuts go through the corners, four axes, and two of them move a side the same way; the corner nearer to the finger wins. Design it with the team after the 3x3 |
| Polaris | has it | has it: today a swipe on the cube turns it too | not now: what turns is chosen with a tap on a corner, and that works |

## How it is tested

Before a `yes` stands in the table:

- **The numbers:** part 1 of `check.cjs`, for the `n` of the app: every square, from many sides, in all four directions. In the sample: 8712 swipes, none wrong, 576 not clear at once (from there both ways look nearly the same).
- **With real touches** (Playwright, `Input.dispatchTouchEvent`), part 2 of `check.cjs`: seven swipes and their moves; a short one goes back; a flick counts; beside the cube and with two fingers never a move; six quick taps all count; F and R from all four sides; Undo to the beginning.
- **Nothing changed:** the pencil on every page of a whole solution, in both ways, a move and its Undo, Back: the same page, sentence, cube and outlines. Also during a turn, during a sentence, with Auto on, and after a reload in free play.
- **Changed:** from every page of a whole solution, one move and three moves, Back, Yes: the named step is the first that isn't solved, and following the guiding to its end solves the cube. "No": as in the line above. "Play on": the played cube with its Undo.
- **The pictures of the guiding** are the same as before the change of `render.js`, point for point.
- 320 x 568, 390 x 760, 667 x 331, English and Hebrew, light and dark: nothing to scroll, buttons at least 44 wide.
- **By hand, on a real iPhone and an Android phone. None of this has been tried yet:** the finger and the layer go together; a swipe that begins at the edge of the iPhone may go back a page (then the played cube must still be there); no selecting, no magnifier, no zoom after two quick taps; an old phone stays smooth.

## About, size, who

- **Credit in "About":** none, no code of others is in it. The way to find the layer is that of Boaz's cubesolve.
- **Size:** about 12 KB for the two shared files, and a few lines in each app.
- **Who:** infra the shared files; the App session its own; the QA tests. Each step is published on its own, or 1 and 2 together: Boaz decides.
- The manager opens the issue and puts its number in the line of [`CAPABILITIES.md`](../../CAPABILITIES.md).

## Still open

- The word to begin, from Boaz, after the 3x3 app is finished.
- On a real phone: see "By hand" above.
