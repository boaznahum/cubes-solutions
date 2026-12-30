# Polaris: what the app has and the guide doesn't (30 December 2026)

For the Guide's session, through the QA. Compared with the guide on `main` of 30 December.

## In the guide already, nothing to do
Names of the moves (R L B l d y y2), which side is the front, the hidden faces at places "C", Step 1 with the simple cube as a map, Step 2 by Boaz's plan (first star, opposite star, last four), the last corners (a corner with its own three leaves, each one place round).

## Only an idea so far: a new Step 3. DON'T build it before Boaz's yes
Boaz, 30 December, after three side versions of the app, with the corner numbers of `tools/polaris-cube/corner_names.cjs`: **"3 target 2 source"**, and "later we improve the view". Side version 4, branch `claude/polaris-step3-side`, is that; he looks at it.

**The names there:** 1 Left `L`, 2 Right `R r` (top front right, the store), 3 Front `f` (bottom front left, the target), 4 Down `D` (bottom front right), 5 Top `t` (top back left), 6 Back `B` (top back right). Corners 7 and 8 have no name.

**One shape: turn, a small twist, turn back.**

| What | Moves | Get ready first, if needed |
|---|---|---|
| The leaf goes from the store to the target (its left gap) | `D' f D` | `r` or `r'`: the leaf to the front gap of the store. `f` or `f'`: the place for it to the left |
| The store is filled from Top | `B' r B` | `t` or `t'`: the leaf to the top gap of Top |
| A wrong leaf goes from the target to the store | `D' f D` | `f` or `f'`: the leaf to the left |
| The target has its own 3 leaves, each one place round | `D r D' f D r D'` or `D r' D' f' D r' D'` | |

**The order:** the four bottom corners, each comes to Front; then the bottom goes to the back, and the last four are in front.

**Why not 3 with 6:** a leaf only ever is at four corners: 1 4 6 7, or 2 3 5 8 (`tools/polaris-cube/leaf_reach.mjs`).

**Checked** on the app's cube, 120 mixed cubes, all solved (`test/side.mjs` there). On average for Step 3, today -> this: whole-puzzle turns 9 -> 9, twists 37 -> 50, turns 29 -> 49. So one shape, but longer.
**Not done:** the sequences are not in the guide's `model.py` CHECKS yet: they must be, before one of them is on a page.

If Boaz says yes, it changes: the guide's names of the moves, Step 3, the cheat sheets, the clips of Step 3, the app (its voice and Hebrew too).
