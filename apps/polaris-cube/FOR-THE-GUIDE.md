# Polaris: what the app has and the guide doesn't (30 December 2026)

For the Guide's session, through the QA. Compared with the guide on `main` of 30 December.

## In the guide already, nothing to do
Names of the moves (R L B l d y y2), which side is the front, the hidden faces at places "C", Step 1 with the simple cube as a map, Step 2 by Boaz's plan (first star, opposite star, last four), the last corners (a corner with its own three leaves, each one place round).

## Only an idea so far: Step 3 without B. DON'T build it before Boaz's yes
Boaz, 30 December: work on a corner at the bottom in front, bring the missing leaves to it from the top, with human moves, "R L moves and corners in the front"; "on the bottom shadow [we see] how it become all fixed"; then: "f is good so can't we use also F, can we solve with F R L and maybe D too?" He is looking at a side version of the app (branch `claude/polaris-step3-side`, a private copy that Boaz has).

**New names (his "f is good"):** `F` / `f` = the bottom front left corner, "Front"; `D` = a turn round the Down corner (until now only `d`). `B` is not used any more. So the four named corners are the four in front: R L above, F D below.

**The rule:** turn, twist, turn back. The turn brings the corner with the leaf to the place of yours, the twist puts the leaf into the gap there, the turn back takes that corner home, and the leaf stays.

| Your corner | The leaf comes from | It fills | Moves |
|---|---|---|---|
| F | top front right, top gap | bottom | `L f L'` |
| F | top front right, front gap | bottom | `L f' L'` |
| F | top front right, front gap | left | `D' f D` |
| F | top front right, right gap | left | `D' f' D` |
| D | top front left, front gap | bottom | `R' d R` |
| D | top front left, top gap | bottom | `R' d' R` |
| D | top front left, left gap | right | `F d F'` |
| D | top front left, front gap | right | `F d' F'` |
| F | bottom back right, right gap | left | `D f D'` |
| F | bottom back right, bottom gap | left | `D f' D'` |
| D | bottom back left, bottom gap | right | `F' d F` |
| D | bottom back left, left gap | right | `F' d' F` |

Before it, if needed: `f` or `d`, until the place that needs the leaf is at the bottom (or the side).

**The order:** first the four bottom corners, turning the whole puzzle; then the finished four go to the back, and the last four are in front.

**Special cases:**
- A leaf at its own corner in the wrong place, and no other leaf can come: the same moves take it to the other corner, and the next ones bring it back. About every second cube.
- The last corner has its own three leaves, each one place round (about every second cube). Hold it at the top front left: `R' d R l R' d R`, the leaves go anticlockwise; `R' d' R l' R' d' R`, clockwise. In today's guide this case is "The last corners", with `B l B' l B l B'`.

**Checked** on the app's cube, 120 mixed cubes, all solved (`test/side.mjs` on the side branch; the rows: `tools/polaris-cube/leaves_rl_try.mjs row "L f L'"`). On average for Step 3, now -> new: whole-puzzle turns 9 -> 7, twists 37 -> 25, turns 29 -> 34.
**Not done:** the sequences are not in the guide's `model.py` CHECKS yet: they must be, before one of them is on a page.

If Boaz says yes, it changes: the guide's names of the moves, Step 3, the cheat sheets, the clips of Step 3, the app (its voice and Hebrew too).
