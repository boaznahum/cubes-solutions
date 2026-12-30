# Polaris: what the app has and the guide doesn't (30 December 2026)

For the Guide's session, through the QA. Compared with the guide on `main` of 30 December.

## In the guide already, nothing to do
Names of the moves (R L B l d y y2), which side is the front, the hidden faces at places "C", Step 1 with the simple cube as a map, Step 2 by Boaz's plan (first star, opposite star, last four), the last corners (a corner with its own three leaves, each one place round).

## Only an idea so far: a new Step 3. DON'T build it before Boaz's yes
Boaz, 30 December: work in front, "on the bottom shadow [we see] how it become all fixed". A first side version (R L D F, twelve rows) was "still not intuitive, even less". Then: **"In step 3 I want F the working area and R the store."** Side version 2, branch `claude/polaris-step3-side`, is that; he looks at it.

**The names:** Front = bottom front left, twist `f`; Right = the store, twist `r`; Back = top back left (NOT the old top back right), twist `b`; Left, turn `L`. Turns: only R (Step 2) and L. No `B D F l d`.

**One shape: L, a small twist, L'.**

| What | Moves | Get ready first, if needed |
|---|---|---|
| The leaf goes from the store to Front (its bottom gap) | `L f L'` | `r` or `r'`: the leaf to the top gap of the store. `f` or `f'`: the place for it to the bottom |
| The store is filled from Back | `L r L'` | `b` or `b'`: the leaf to the left gap of Back |
| A wrong leaf goes from Front up to the store | `L f L'` | `f` or `f'`: the leaf to the bottom |
| A corner has its own 3 leaves, each one place round: hold it at Right | `L f L' r L f L'` anticlockwise, `L f' L' r' L f' L'` clockwise | |

**The order:** the four bottom corners, each comes to Front; then the bottom goes to the back, and the last four are in front.

**Checked** on the app's cube, 160 mixed cubes, all solved (`test/side.mjs` there). On average for Step 3, today -> this: whole-puzzle turns 9 -> 8, twists 37 -> 55, turns 29 -> 49. So it is simpler, but longer. The last case comes 1.4 times per cube.
**Not done:** the sequences are not in the guide's `model.py` CHECKS yet: they must be, before one of them is on a page.

If Boaz says yes, it changes: the guide's names of the moves, Step 3, the cheat sheets, the clips of Step 3, the app (its voice and Hebrew too).
