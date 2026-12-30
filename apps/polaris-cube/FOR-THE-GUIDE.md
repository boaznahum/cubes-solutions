# Polaris: what the app has and the guide and the clips don't (31 December 2026)

For the Guide and the Video, through the QA. App 1.19, branch `claude/role-polaris-app`, compared with the guide and `tools/polaris-cube/video/clips-script.md` on `main`. The issue: #227.

## 1. The letters: settled by Boaz
"Because we use f let's maintain also F, and replace T with B."

| Letter | Corner | What | Where it is used | In the guide and clips now |
|---|---|---|---|---|
| `R` | Right, top front right (URF) | half the puzzle | Steps 1 and 2 | the same |
| `L` | Left, top front left (ULF) | half the puzzle | Step 2 | the same |
| `B` | **Back, top back LEFT (ULB)** | half the puzzle | Step 3 | **another corner:** top back right (URB) |
| `F` | Front, **bottom front left** (DLF) | half the puzzle | never in the solve; only so that `f` has its capital | not there |
| `r` | Right | only the corner | Step 3 | not there |
| `f` | Front | only the corner | Step 3 | not there |
| `l`, `d` | | | **gone** | in Step 3 |

- The names of the corners are Left, Right, Front, Back. "Down" (bottom front right) stays in Step 1 as the name of a place; it has no letter.
- **Careful in Step 1:** the guide says "It is at the Back corner: `R`" and means the top back RIGHT. The app now says "It is at the top back right. So the move is R."
- A picture with all letters: `node tools/polaris-cube/corner_names.cjs OUT.png letters`.

## 2. Step 3 is new: settled by Boaz ("3 target 2 source", "rotate only 5", the last corner "Yes")
Front is the target, Right the source, and only the half round Back turns. Front and Right stay where they are.

| What | Moves | Get ready first, if needed |
|---|---|---|
| The leaf goes from Right to Front (its left gap) | `B' r B` | `r` or `r'`: the leaf to the front of Right. `f` or `f'`: the place for it to the left |
| The leaf waits at another corner | none | turn the whole puzzle round Front, until that corner is at Right |
| A wrong leaf goes from Front to Right | `B' r B` | `f` or `f'`: the leaf to the left |
| **The very end: a corner has its own three leaves in the wrong order.** It is at Right | `B' r B r B' r B`, or with `r'` in place of every `r` | |

- **The idea:** the left star is the elevator. `B'` brings it up to the source, `r` puts the leaf into it, `B` takes it down to the target.
- **Why the last one works:** it is the known move twice, with one more `r` between. The first puts one leaf of Right into Front, the second brings it back, and Front has its own leaf again.
- **The order:** the four bottom corners, each comes to Front; then they go to the back and the last four are in front; corners in the wrong order wait for the very end (Boaz: "at the end of step three, I want this special case").
- **Gone:** `B l' B'`, the leaf at its own corner in the wrong place, `B l B' l B l B'`.
- **The words** are in `src/say.js`, `leaf`.
- **Before a page has them,** the sequences go in `model.py`, CHECKS. Checked until now: the app's engine against the guide's `model.py`, 200 mixed cubes (`test/way.py`), and 60 more (`test/leaves.mjs`), all solved. Rows: `tools/polaris-cube/leaves_rl_try.mjs`, `leaves_round.mjs`.

## 3. The view of Step 3: settled ("Yes agree, but remember also the previous view")
10 degrees from the left in place of 25 (yaw -10, pitch 22), so that all three leaves at Right show on the puzzle and the left star still does. The hidden faces keep their usual look. The view before: yaw -25; measured with `tools/polaris-cube/step3_view.cjs`.

## 4. What finished stays in colour: settled
In Step 3 a corner that is finished keeps its colours in all the pictures after it. Grey is only what isn't done yet (Boaz: "every step that finished should keep its color").

## 5. The clips that this changes
- **3, the elevator `B l' B'`:** another corner, other letters, another star. New: `B' r B`, the left star, from Right to Front.
- **The clip of all the moves:** without `l` and `d`, with the new `B`, `F`, `f`, `r`.
- 1 (`R`) and 2 (the star moves) stay.

## 6. The order of the introduction: settled
Boaz, 31 December: "faces are part of cube parts and names", so "Which side is the front?" comes right after the pieces, before any move. And the moves belong to the part that describes the pieces ("combine them"), each one played, with its straight arrow ("the perpendicular vector is good, keep it").

The app's order now, 16 pages: check your puzzle, the pieces, which side is the front, the turning position, the gaps of a star, four corners have a name, `R R'`, what turns and what stays (with `R`), `L L'`, `B B'`, `F F'`, `r r'`, `f f'`, `y y2`, read a sequence, three steps. The guide has "Which side is the front" after the turns and twists.

Links to one move (#220): `#learn=moves&step=R`, `Rp` for `R'`, and so on; `front`, `star`, `corners` open the introduction there.

## 7. Nothing for the guide
Step 1 stays as it is (Boaz: "Step 1 is ok"). Step 2 is the guide's.
