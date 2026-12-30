# Polaris: what the app has and the guide doesn't (30 December 2026)

For the Guide's session, through the QA. Compared with the guide on `main` of 30 December.

## In the guide already, nothing to do
Names of the moves (R L B l d y y2), which side is the front, the hidden faces at places "C", Step 1 with the simple cube as a map, Step 2 by Boaz's plan (first star, opposite star, last four), the last corners (a corner with its own three leaves, each one place round).

## Only an idea so far: a new Step 3. DON'T build it before Boaz's yes
Boaz, 30 December, after two side versions of the app ("still not intuitive"): **"F the target corner and T the source, using the back left corner to rotate"**, "left top back corner not bottom", "I want both target and source visible as much". Side version 3, branch `claude/polaris-step3-side`, is that; he looks at it.

**The names there:** Left (top front left, `l`) is the target, his F: it keeps its letter from Step 2. Top (top back right, `t`) is the store, his T. Back (top back LEFT, `B`; in today's guide Back is the top back right) is what every turn goes round. Under (bottom back left, `u`) only fills the store.

**One shape: B, a small twist, B'.**

| What | Moves | Get ready first, if needed |
|---|---|---|
| The leaf goes from the store to the target (its front gap) | `B l' B'` | `t` or `t'`: the leaf to the top gap of the store. `l` or `l'`: the place for it to the front |
| The store is filled from Under | `B t B'` | `u` or `u'`: the leaf to the left gap of Under |
| A wrong leaf goes from the target to the store | `B l' B'` | `l` or `l'`: the leaf to the front |
| The target has its own 3 leaves, each one place round | `B' t B l B' t B` anticlockwise, `B' t' B l' B' t' B` clockwise | |

**The order:** the four front corners, each comes to Left, and the front fills up; then the front goes to the bottom, and the last four are on top.

**The view:** in Step 3 from a little higher (pitch 34, not 22): the store is seen twice as well. Which pairs are seen how well: `tools/polaris-cube/step3_seen.cjs`. The best seen of all is another one: target bottom front left, source top front right, `D' f D`.

**Checked** on the app's cube, 120 mixed cubes, all solved (`test/side.mjs` there). On average for Step 3, today -> this: whole-puzzle turns 9 -> 8, twists 37 -> 55, turns 29 -> 49. So one shape, but longer.
**Not done:** the sequences are not in the guide's `model.py` CHECKS yet: they must be, before one of them is on a page.

If Boaz says yes, it changes: the guide's names of the moves, Step 3, the cheat sheets, the clips of Step 3, the app (its voice and Hebrew too).
