# Play with the cube: the design

**Chosen, 2027-01-01,** with the change below. **It begins after the 3x3 app is finished** (Boaz: "After", Q-6de8): nobody builds it before he says so. How to build it: [`IMPLEMENTATION.md`](IMPLEMENTATION.md).

## What and why

Boaz, 2027-01-01: "the user will press some button, and then he can play with the cube. He can play moves, so you have buttons with the moves, you can remove all the other buttons that aren't relevant, to free some space. You can remove maybe the shadow, if they take too much space. And also if it's possible, by dragging a point outside the cube itself, you can rotate it, like orbit rotation, and you can also do some of the moves by using your fingers." In three steps: **1** the buttons, **2** turning the cube from a point outside it, **3** the moves with the fingers.

**His change, the same day,** after he saw the design: "It should be accessible from any step sequence and edit icon when back the application skip to the unsolved step and conform there." And: "For each point I can press the edit button, play with the cube, and when I go back the solutions should continue from there." He said yes to the screen, to both places that open it, and to M, E and S with the finger.

Its name in our files is **free play**. "Play mode" is already the name of Auto (`apps/PLAY-MODE.md`).

![The screen, a layer under the finger, and the cube looked round](screens.png)

## Where it is opened

| From | Which cube | Back goes to |
| --- | --- | --- |
| **The guiding, on every page of every step,** also in the middle of a sequence: **a pencil** at the end of the line with the title, 44 x 44. A turn that is on its way is finished first | the cube on the screen now, in all its colours | the solution goes on from the played cube: the next part |
| **The first screen:** "Turn it", beside "My cubes" and "Tutorial", as in the Polaris app | the one played last on this phone; else the solved one | the first screen. A button "Solve it" beside Back (the Designer's proposal) opens the guiding with this cube |

The lessons of the Tutorial have no pencil: each of them shows one fixed cube.

## Back: the solution goes on from there

![The pencil in the guiding, and the page after Back](back.png)

- **Nothing changed** (nothing turned, or all of it undone): the same page, the same place in its sequence. Only looked round the cube: nothing changed either.
- **Changed:** the app finds the first step that isn't solved on the played cube, skips what is done, and asks there: **"You changed the cube. Steps 1 and 2 are done, we go on with Step 3. Does your cube look like this now?"** with all six faces and how to hold it. The voice says it too.
  - **Yes, go on:** the guiding begins at the first page of that step.
  - **No, as it was before:** the page where the pencil was tapped, with the cube of then. Nothing is lost.
  - **Play on:** back to the played cube, with its Undo.
- **Why it asks:** the guiding speaks about the cube in the reader's hand. Who played only on the screen has another one in the hand, and every following move would be wrong.
- **It can be an earlier step.** In the middle of a sequence pieces that were done are out of their places for a moment, and one turn of the played cube can break a layer. The page says which step it is, and "No" is always there.
- **Solved by playing:** "Your cube is solved!", the last page of the guiding.
- The way, Beginner or Advanced, stays. In "My cubes" it stays the same row, with the played cube after "Yes". "I'm lost" and "Start again" go back to the played cube and not behind it.

## The screen

- **Gone:** Beginner / Advanced, the step and its title, the sentences, the voice, Auto, the speed, Next and its row, the outlines and arrows. The voice stops and Auto ends when free play opens.
- **Gone too, from step 2 on: the flat hidden faces.** They cost half of the picture: on a phone 390 points wide the cube is 180 wide with them and 254 without. In step 1 alone they stay, because then there is no other way to see what B, L and D do.
- **From the top:** the title and Back · the cube · one line of words · twelve buttons · Undo, Scramble, Reset and the change to the other moves.
- **The twelve buttons:** `U F R D B L`, and below each its `'`. All at least 44 wide and 48 high, also on 320. A half turn is two taps. The button **M E S** changes the twelve to `M E S x y z`, in the same places.
- **The line of words** first says how it works, then the last move: "You turned **R'**", also after a swipe. So the reader learns the letters while playing. Solved after a scramble: "Solved!".
- **Undo** takes back one move after the other, to the beginning. **Reset:** the cube as it was when free play opened, seen from the front. **Scramble:** 25 random turns, at once.
- **On its side:** the cube on the left in the full height, words and buttons on the right.
- **Hebrew:** the page from right to left; the letters of the moves, their order and the cube stay as they are.

| English | Hebrew |
| --- | --- |
| Play · Turn it | לשחק |
| Play with the cube | לשחק עם הקובייה |
| Swipe a layer to turn it. Swipe beside the cube to look round it. | החליקו על שכבה כדי לסובב אותה. החליקו ליד הקובייה כדי לראות אותה מכל הצדדים. |
| You turned R' | סובבתם R' |
| Undo · Scramble · Reset | ביטול מהלך · ערבוב · איפוס |
| Front view | מבט מלפנים |
| Solved! | נפתרה! |
| You changed the cube. Steps 1 and 2 are done, we go on with Step 3. | שיניתם את הקובייה. שלבים 1 ו-2 גמורים, ממשיכים בשלב 3. |
| Does your cube look like this now? | כך נראית הקובייה שלכם עכשיו? |
| Yes, go on · No, as it was before · Play on | כן, ממשיכים · לא, כמו שהייתה · להמשיך לשחק |
| Solve it | לפתור אותה |

## Step 1: the buttons

- A turn takes a quarter of a second, not the .85 of the guiding. **Every tap counts:** quick taps wait in a row and then go faster.
- A move that the puzzle blocks (the Bandaged ones): its button is pale; a tap says why in the line of words.

## Step 2: look round the cube

- **A finger that begins beside the cube turns it, and no layer.** Two fingers do it anywhere, also on the cube.
- The cube follows the finger. Up stays up: it turns round its standing axis and tips towards or away from the reader, up to 80 degrees, so the bottom can be seen too. It never lies on its side, so nobody gets lost.
- It stays as it was left. Then a button **Front view** is there, and brings the first view back.
- **The letters follow the eye:** F is always the side on the left in front, R the one on the right, whichever colour is there. So a sequence from the guide works from every side.
- The cube takes at most 88% of the room at its widest, so there is always a place beside it for the finger.

## Step 3: turn the layers with a finger

- **Put the finger on a square and swipe along its layer.** The top row of the front to the left is U, its right column up is R. The middle row and column turn M, E and S.
- **The layer goes with the finger,** and closes when it is let go: past half of a quarter turn it goes on, before that it goes back and nothing has happened. A quick flick counts too.
- **Wrong layer?** The reader sees it while the finger is still down, and brings it back. That is our answer to the complaint that comes back in the reviews of such apps.
- The first 10 points of the way decide which layer. Is it between two ways, the cube waits a little longer, to 24 points.
- **A swipe on the top side never turns the top:** there the finger means the layers that go through that side (L, M, R, F, S, B). That is how cubesolve and the others do it. To turn U, swipe its edge, on the front or on the right.
- The buttons stay. Who can't swipe, or doesn't want to, does everything with taps.

## What others do

| | On the cube | Beside it | What we take |
| --- | --- | --- | --- |
| **cubesolve, Boaz's own** (`FaceTurnHandler.js`, `OrbitControls.js`), mouse and iPhone | a swipe of 15 points plays the whole turn; the layer from the square, and the direction along the two edges of the side as they look on the screen; two fingers zoom | the view turns, up stays up | its way to find the layer; up stays up. Other: the layer follows the finger, and a swipe during a turn isn't lost |
| [Ruwix](https://ruwix.com/online-puzzle-simulators/) | "press on a sticker and drag it in the direction the layer should move" | "swipe the background to rotate the view" | the same rule; Undo, Scramble, Reset |
| rubikverse.com (from Boaz's research in cubesolve) | one swipe, one turn | the view turns | |
| [Magic Cube Puzzle 3D, reviews](https://justuseapp.com/en/app/911550133/magic-cube-puzzle-3d/reviews) and [Cubix, review](https://appadvice.com/appnn/2008/12/review-cubix) | readers wanted to turn the cube and a layer turned, or the wrong layer | | the layer can be brought back; Undo; two fingers |
| [A study of ways to turn things on a screen](https://people.cs.uct.ac.za/~Jgain/wp-content/papercite-data/pdf/rybicki2016.pdf), 46 people, with a mouse | | no real difference between "up stays up" and a free ball | the simple one |
| [W3C, dragging](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements) | what can be dragged must also work with taps | | the buttons stay in step 3 |

Ruwix was read; of the other web pages only what the search showed of them, because this session can't open them.

## When it can't work

- **No picture of the cube** (no WebGL): "Play" isn't there, as the guiding says already.
- **The phone goes to sleep, the page is loaded again:** the played cube is there as it was, with its Undo.
- **A call or a gesture of the phone takes the finger away:** the layer goes back, no move.

## What Boaz chose, and what is open

- **Yes:** the screen; both places; M, E and S with the finger; back into the solution from the played cube.
- **The 3x3 first** (the Designer's proposal). "Step 1, 2, 3" in this file are the three parts in which it is built, not the steps of a solution. Parts 1 and 2 come out together, because part 2 is what lets the flat faces go.
- **He looks at them in the first cube:** the place of the pencil, the page after Back, "Solve it".

Not in it, for later if he wants: a clock; zoom with two fingers.
