# Prompt: the new white cross, for the beginner 3x3 app

Boaz pastes everything under the line into the session that makes `apps/beginner-3x3` (branch `claude/awesome-lamport-6dqlve`).

---

The white cross (step 1) in the app is too complicated for a beginner. I went through every case with my cube in my hand, and this is my own way. The guide has it now: `guides/beginner-3x3/index.html`, Step 1. Please change the app to follow it. Only step 1 changes.

## The idea

A beginner doesn't remember sequences. They look at one edge and one place. So every case is the same three thoughts:

1. **Turn the top so that the place comes to where the edge can reach it.**
2. **Put the edge in**, with one turn of one face.
3. **Turn the top back.** The white edges that were done went along with the top, and now they are home again.

The person must always see why a turn is done. Never show the moves as a row of letters to remember. Say the reason, then show the turn.

## Rules

- White on top. Always start with white, also when another layer is nearly done.
- One white edge at a time. Turn the whole cube until the centre of the edge's other colour is **in front**. The edge's place is then the top front.
- **No middle-layer turns** (`E`, `M`, `S`) in step 1. No `F' R' D' R F2`.
- `B` only in the one case below that needs it.
- Use my moves exactly. Don't replace them with a shorter or "equal" sequence, and don't join two turns of the top into one.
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

## Get the guide first

1. `git fetch origin main` and merge it into your branch. If Step 1 there still has `E` in it, the new guide isn't on `main` yet: take it from the branch `claude/laughing-bohr-uca2wm`.
2. Your branch changed the same lines in `guides/beginner-3x3/index.html` (the `data-case` marks) and added a check to `model.py`. In step 1 take the guide's new text, without your old marks. Keep your marks in the other steps, and keep your check `check_fewer_sequences`.
3. The new cases are in `model.py` as `CROSS_CASES`: (where the edge is, which face its white is on) -> the moves. `CROSS_OUT` takes an edge on top down. `Solver.cross_edge` plays them. Read these before you change `engine.js`.

## What to change in the app

- **`tools/beginner-3x3/marks.py`:** new marks for step 1. The names `cross-drop`, `cross-down` and `cross-in` fitted the old way. A suggestion: `cross-in` with `data-at` (`FR`, `FL`, `BR`, `BL`, `DF`) and `data-shows` (`white F`, ...) for every row of the first table that puts the edge in, and `cross-out` for the edge on top. The bottom case with white in front is written on the page as `F'`, "then" `U' R U`, so its mark must cover both parts.
- **`src/engine.js`, step 1:** find the edge, choose the row, play it. Remove the turns of the middle layer there and back.
- **`src/guide.js`:** one step on the screen for each turn or each thought, never the whole row at once. New sentences (below). Remove the sentences of the old way if nothing else uses them: `slide`, `lower`, `slideBack`, `drop`.
- **`src/recipe.js`:** the new number for `cross`, after you have read the guide's new words.
- **Outlines:** the edge is orange and its place is cyan, as now. **The cyan mark must travel with the top** when `U` turns. That is the whole idea, and the person has to see it: the place comes to the edge.
- **`U2 B U2`:** the back is hidden. Show the hidden faces here, and an arrow on the back layer: on the right side of the cube, it goes up.
- **`test/stress.py`:** the referee knows the old cases. After `cross-out` the edge must be at the front right. After every `cross-in` it must be in its place. New spoiled pages for step 1: `R` and `R'` mixed up, `B` and `B'` mixed up, the last turn of the top left out.
- **`cubes.json`:** make the ready cubes again if `node build/bank.mjs check` says that a case is missing. Every row of the first table must come up in one of them.
- **README and PLAN:** what changed in step 1.

## The words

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
2. No `E` anywhere in step 1.
3. `node test/script.mjs 1 beginner`: read step 1 as a beginner would. Is the reason said before every turn?
4. The six photos of my cube, if you have them, or any cube with two opposite white edges swapped: step 1 must be the example above.
5. Turns for the cross on random cubes: the guide's model needs 13 on average and never more than 25 in 3000 cubes. If yours needs many more, something is wrong.

Then update my private try-out page, and show me **one case at a time, with a picture**. I say yes, or I show you my way. Don't touch the other steps: I will come back to them one by one.
