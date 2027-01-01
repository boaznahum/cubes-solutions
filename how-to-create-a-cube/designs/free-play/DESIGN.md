# Play with the cube: the design

**Waits for Boaz, 2027-01-01.** Asked when, he said "After": after the 3x3 app is finished (Q-6de8, by the manager). Nobody builds it before he says so. How to build it: [`IMPLEMENTATION.md`](IMPLEMENTATION.md).

## What and why

Boaz, 2027-01-01: "the user will press some button, and then he can play with the cube. He can play moves, so you have buttons with the moves, you can remove all the other buttons that aren't relevant, to free some space. You can remove maybe the shadow, if they take too much space. And also if it's possible, by dragging a point outside the cube itself, you can rotate it, like orbit rotation, and you can also do some of the moves by using your fingers." In three steps: **1** the buttons, **2** turning the cube from a point outside it, **3** the moves with the fingers.

Its name in our files is **free play**. "Play mode" is already the name of Auto (`apps/PLAY-MODE.md`).

![The screen, a layer under the finger, and the cube looked round](screens.png)

## Where it is opened

| From | Which cube | Back goes to |
| --- | --- | --- |
| **The guiding:** a button "Play" above "Moves", at the right of the cube. Too little room (320 points wide): only as a line in the menu, where it stands on every phone | a copy of the cube on the screen now, in all its colours | the same step, the same sentence, the same cube. **The guiding never learns what was played:** the cube in the reader's hand hasn't turned |
| **The first screen:** "Turn it", beside "My cubes" and "Tutorial", as in the Polaris app | the one played last on this phone; else the solved one | the first screen |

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

## What Boaz decides

1. The screen, as in the picture and the sample.
2. Both places to open it, or only the guiding.
3. M, E and S with the finger: as in cubesolve (proposed), or only the outer layers for beginners.
4. Which cube first. Proposed: the 3x3, with steps 1 and 2 published together, because step 2 is what lets the flat faces go.

Not in it, for later if he wants: "guide me from here" with the played cube; a clock; zoom with two fingers.
