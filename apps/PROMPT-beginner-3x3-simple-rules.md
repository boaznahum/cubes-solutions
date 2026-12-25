# Prompt: the simple rules, for the beginner 3x3 app

Boaz pastes everything under the line into the session that makes `apps/beginner-3x3` (branch `claude/awesome-lamport-6dqlve`).

---

The app solves the cube in ways that are too complicated for a beginner. I went through the cases with my cube in my hand, and these are my rules. The guide follows them now: `guides/beginner-3x3/index.html`. Please change the app to follow them too, **in both modes, Beginner and Advanced**.

| Rule | Step | In short |
| --- | --- | --- |
| **1. The white cross, my way** | 1 | Turn the top so that the place comes to the edge, put the edge in, turn the top back. No middle-layer turns |
| **2. One swap** | 4b | Only the sequence that swaps the front and left edges of the yellow cross. Never a second one, for front and right or for any other two |
| **3. One corner cycle** | 5 | Only one sequence. If the corners must go the other way round, do it twice. Never the reverse sequence |

What is behind all three: **a beginner learns one way to do one job.** A few more turns are fine. One more thing to remember is not. If you find another place in the app with two sequences for one job, tell me. Don't change it by yourself.

Steps 2, 3, 4a and 6 stay as they are.

# Rule 1: the white cross

## The idea

A beginner doesn't remember sequences. They look at one edge and one place. So every case is the same three thoughts:

1. **Turn the top so that the place comes to where the edge can reach it.**
2. **Put the edge in**, with one turn of one face.
3. **Turn the top back.** The white edges that were done went along with the top, and now they are home again.

The person must always see why a turn is done. Never show the moves as a row of letters to remember. Say the reason, then show the turn.

## What must hold

- White on top. Always start with white, also when another layer is nearly done. (Changed by Boaz the same day, only for Advanced: it starts from a layer or a cross that is done already; `beginner-3x3/README.md`.)
- One white edge at a time. The guide leaves the order open now; keep the app's order (blue, red, green, orange). Turn the whole cube until the centre of the edge's other colour is **in front**. The edge's place is then the top front.
- **No middle-layer turns** (`E`, `M`, `S`) in step 1. No `F' R' D' R F2`.
- `B` only in the one case below that needs it, and `B'` in its mirror.
- Use my moves exactly. Don't replace them with a shorter or "equal" sequence, and don't join the last turn of one thought with the first turn of the next.
- An edge that is done stays done after every case.

## The cases

The edge's other colour is in front. "Right" and "left" are the reader's.

| Where the edge is | White faces | Moves | Why |
| --- | --- | --- | --- |
| Middle layer, front right | right | `F'` | Its colour already matches the front: one turn puts it in |
| Middle layer, front left | left | `F` | The mirror |
| Middle layer, front right | front | `U' R U` | The place goes to the right, the edge goes up into it, the top goes back |
| Middle layer, front left | front | `U L' U'` | The mirror |
| Middle layer, back right | back | `U' R' U` | The same, but the edge comes up from the back |
| Middle layer, back left | back | `U L U'` | The mirror |
| Middle layer, back right | right | `U2 B U2` | The place goes to the back, the back face puts the edge in, the top goes back |
| Middle layer, back left | left | `U2 B' U2` | The mirror |
| Bottom | down | `D` until it is under its place, then `F2` | Straight up |
| Bottom | front, once it is under its place | `D` until it is under its place, then `F'`, then `U' R U` | `F'` takes it to the front right. That case is known |
| On top, wrong place or flipped | | `U` until it is on the right, `R'`, the top back | It leaves the top and stops at the front right, and the others are home again. Then it is one of the first cases |

On top, the turns are:

| The edge is | Moves | Then |
| --- | --- | --- |
| on the right | `R'` | |
| at the back | `U R' U'` | |
| on the left | `U2 R' U2` | |
| in its own place, flipped | `U' R' U` | `F'` |

After it comes down: white in front, do `U' R U`; white on the right, do `F'`.

## An example, from my own cube

White on top, the orange and the red edges swapped, orange in front. The orange edge is on top at the back.

1. `U`: the orange edge comes to the right.
2. `R'`: it goes down to the front right. It is not on top any more, and it disturbs nobody.
3. `U'`: the others come back to their places.
4. `U'`: the orange place goes to the right, over the orange edge.
5. `R`: the orange edge goes up into its place. The red edge comes out.
6. `U`: the top goes back. Orange is done.

Turns 3 and 4 are both `U'`. **Keep them as two turns:** the first ends one thought, and the second starts the next.

Then red, with red in front. The red edge came out at the back. It is now at the front left with white in front: `U L' U'`. The whole cross took 9 turns. The app needed 15.

# Rule 2: one swap

The yellow cross is done, and now each of its edges must fit the centre below it. There is one sequence, the swap:

`R U R' U R U2 R' U`: the **front** and **left** edges change places. The right and back edges stay, and the cross stays yellow.

1. Turn `U` until the right edge fits the right centre.
2. Look at the back edge:
   - It fits: go on.
   - The back's edge is on the left: `U'`, the swap, `U`.
   - The back's edge is in front: the swap, `U'`, the swap, `U`.
3. If the left and front edges are wrong: the swap once more.

The app does this already. Check that it is the only sequence in step 4b, in both modes, in every sentence and in every ready cube. Say each time that it is **the same swap**, so that nobody thinks that there is something new to learn. The turn of the top before it only brings the two edges to the front and the left.

# Rule 3: one corner cycle

The corners go to their places. There is one sequence:

`U R U' L' U R' U' L`: the front right corner stays, and the other three go round, anticlockwise from above.

1. Find a corner that is in its place (it may be turned the wrong way). Turn the whole cube until it is at the top front right.
2. Do the sequence.
3. Look again. If they aren't all in their places, do **the same sequence once more**. Don't turn the cube between. Now they are.

No corner in its place: do the sequence once from any side. Then one is, and you start at 1.

The reverse, `L' U R U' L U R' U'`, must not be anywhere in the app: not in Advanced, not in a sentence, not as a tip. Beginner mode does this already (`src/simple.js`). Advanced mode takes the reverse from the guide's page, and the guide doesn't have it any more.

- Never ask the person which way the corners must go round. They do it, look, and do it again if needed.
- The words for the second time: "They are not in their places yet. The same moves once more." You have them already (`roundAgain`).

# How to do it

## Get the guide first

1. `git fetch origin main` and merge it into your branch. The new guide has no `E` in Step 1, and only one sequence in Step 5. If yours still has them, the merge went wrong.
2. Your branch changed the same lines in `guides/beginner-3x3/index.html` (the `data-case` marks) and added a check to `model.py`. In steps 1, 4b and 5 take the guide's new text, without your old marks. Keep your marks in the other steps, and keep your check `check_fewer_sequences`. It uses `CYCLE_BACK`, which is still in `model.py`, only to prove that twice one way is once the other way.
3. The new cases are in `model.py` as `CROSS_CASES`: (where the edge is, which face its white is on) -> the moves. `CROSS_OUT` takes an edge on top down. `Solver.cross_edge` plays them. `Solver.corner_places` plays one sequence, once or twice. Read these before you change `engine.js`.

## What to change in the app

**For rule 1:**

- **`tools/beginner-3x3/marks.py`:** new marks for step 1. The names `cross-drop`, `cross-down` and `cross-in` fitted the old way. A suggestion: `cross-in` with `data-at` (`FR`, `FL`, `BR`, `BL`, `DF`) and `data-shows` (`white F`, ...) for every row of the first table that puts the edge in, and `cross-out` for the edge on top. The bottom case with white in front is written on the page as `F'`, "then" `U' R U`, so its mark must cover both parts.
- **`src/engine.js`, step 1:** find the edge, choose the row, play it. Remove the turns of the middle layer there and back.
- **`src/guide.js`:** one step on the screen for each turn or each thought, never the whole row at once. New sentences (below). Remove the sentences of the old way if nothing else uses them: `slide`, `lower`, `slideBack`, `drop`.
- **`src/recipe.js`:** the new number for `cross`, after you have read the guide's new words.
- **Outlines:** the edge is orange and its place is cyan, as now. **The cyan mark must travel with the top** when `U` turns. That is the whole idea, and the person has to see it: the place comes to the edge.
- **`U2 B U2`:** the back is hidden. Show the hidden faces here, and an arrow on the back layer: on the right side of the cube, it goes up.
- **`test/stress.py`:** the referee knows the old cases. After `cross-out` the edge must be at the front right. After every `cross-in` it must be in its place. New spoiled pages for step 1: `R` and `R'` mixed up, `B` and `B'` mixed up, the last turn of the top left out.

**For rules 2 and 3:**

- **`tools/beginner-3x3/marks.py`:** the words around the swap and the corner sequence changed on the page, so their marks need the new words. Step 5 has one `places` mark now, without `data-to`, and no mark for the reverse.
- **`src/engine.js`, step 5:** it doesn't need to work out which way the corners go. Play the one sequence, look again, play it again.
- **`src/simple.js`:** its part about the corners isn't needed any more, because the guide itself has only one sequence. Its part about the yellow cross (4a) stays.
- **`src/guide.js`:** remove the sentences about the two ways round, if nothing uses them.
- **`src/recipe.js`:** new numbers for `yellow-cross` and `corner-places` too.
- **`test/stress.py`:** the spoiled page "the two ways round mixed up" has nothing to spoil now. Put a new one in its place: the reverse sequence instead of the right one must be caught.

**For all three:**

- **`cubes.json`:** make the ready cubes again if `node build/bank.mjs check` says that a case is missing. Every row of the first table must come up in one of them.
- **README and PLAN:** the three rules, and what changed. In the README, the number of cases and the difference between the two modes.

## The words for the white cross

Short, and always the reason first. A suggestion, change them if they don't sound right:

- "It is in the middle layer, in front. Its colour fits the front: one turn puts it in."
- "White is in front. We turn the top, so that its place comes to it."
- "Now the edge goes up into its place."
- "We turn the top back. The other white edges are home again."
- "The edge is at the back. Its place goes to it."
- "It is on top, but in the wrong place. First it comes to the right." / "Now it goes down." / "The top goes back."
- "It is in its place, but turned the wrong way. We take it down and put it in again."
- "This is a case that you know."

New sentences need new clips in the same voice (Umbriel): make the list with `build/voice_list.mjs` and order them as you did before. Until they come, they are only subtitles.

## Check

1. `node test/page.mjs`, `node test/script.mjs`, `node test/legal.mjs`, `node build/bank.mjs check`, `python3 test/cube_model.py`, `python3 test/stress.py SEED N`, `python3 test/stress.py broken`, `python3 tools/beginner-3x3/marks.py --check`.
2. No `E` anywhere in step 1. No `L' U R U' L U R' U'` anywhere in the app. In 4b no sequence but the swap. Look in both modes, over many random cubes, not only in the code.
3. `node test/script.mjs 1 beginner`: read step 1 as a beginner would. Is the reason said before every turn?
4. The six photos of my cube, if you have them, or any cube with two opposite white edges swapped: step 1 must be the example above.
5. Turns for the cross on random cubes: the guide's model needs 13 on average and never more than 25 in 3000 cubes. If yours needs many more, something is wrong.

Then update my private try-out page, and tell me in a few lines what is different and what I should try first.

**The guide's session will test the app too,** from outside, to see that it solves by these rules. For that, write in the app's README, in a few lines, how a script can get every move and every sentence of a whole solve of one cube, in both modes (`test/script.mjs 1 beginner` prints it for reading; a form that a script can read would help). When all is pushed, tell me the branch and the commit.
