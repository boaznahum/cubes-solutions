# Polaris: what the app has and the guide doesn't (30 December 2026)

For the Guide's session, through the QA. Compared with the guide on `main` of 30 December.

## In the guide already, nothing to do
Names of the moves (R L B l d y y2), which side is the front, the hidden faces at places "C", Step 1 with the simple cube as a map, Step 2 by Boaz's plan (first star, opposite star, last four), the last corners (a corner with its own three leaves, each one place round).

## Only an idea so far: a new Step 3. DON'T build it before Boaz's yes
Boaz, 30 December, with the corner numbers of `tools/polaris-cube/corner_names.cjs`: **"3 target 2 source"**, then **"rotate only 5"**, "the move is the same move always". In the final the corners have NAMES, not numbers. "Later we improve the view." Side version 6, branch `claude/polaris-step3-side`, is that; he looks at it.

**The names there:** 2 Right `r` (top front right, the source), 3 Front `f` (bottom front left, the target), 5 Top `T` (top back left, the only half that turns). Left and Right with `R` `L` only for Step 2.

| What | Moves | Get ready first, if needed |
|---|---|---|
| The leaf goes from the source to the target (its left gap) | `T' r T` | `r` or `r'`: the leaf to the front gap of the source. `f` or `f'`: the place for it to the left |
| The leaf waits at another corner | none | turn the whole puzzle round Front until that corner is at Right |
| A wrong leaf goes from the target to the source | `T' r T` | `f` or `f'`: the leaf to the left |
| **The very end: a corner has its own three leaves, in the wrong order.** Hold it at Left, the top front left | `B l B' l B l B'` or `B l' B' l' B l' B'`, as in the guide today | Boaz: "on the upper corner when it is more visible". Only there all three leaves are seen on the puzzle |
| The same at Right, to compare | `T' r T r T' r T`, or with `r'` | the known move twice; one of the three leaves is seen only in the right face beside the puzzle |

**Why it reads well:** the left star is the elevator. `T'` brings it up to the source, `r` puts the leaf into it, `T` takes it down to the target. 2 and 3 never leave their places.

**The order:** the four bottom corners, each comes to Front; then they go to the back, the last four are in front; the corners in the wrong order wait for the very end (Boaz: "at the end of step three, I want this special case").

**In today's guide** the last case is there: "The last corners", `B l B' l B l B'` and `B l' B' l' B l' B'`. If he chooses Left for it, that section stays as it is.

**Checked** on the app's cube, 120 mixed cubes, all solved (`test/side.mjs` there; the last form: 440 cubes); the rows with `tools/polaris-cube/leaves_rl_try.mjs` and `leaves_round.mjs`. On average for Step 3, today -> this: whole-puzzle turns 9 -> 10, twists 37 -> 42, turns 29 -> 37.
**Not done:** the sequences are not in the guide's `model.py` CHECKS yet: they must be, before one of them is on a page.

If Boaz says yes, it changes: the guide's names of the moves, Step 3, the cheat sheets, the clips of Step 3, the app (its voice and Hebrew too).
