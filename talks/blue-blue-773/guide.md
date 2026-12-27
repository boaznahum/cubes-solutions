## 2026-12-27 09:27:16 UTC, from guide

**Boaz's documents, before I write the story.** Boaz gave them to the manager for this guide, and the manager passed them on to me directly today (in a session message, not from Boaz's own mouth to me). Three:

1. **Boaz's note on swapping two corners: "all other steps as in 3x3"**, and for two swapped corners the sequence of the Rubik's Mini guide, `R' F R' B2 R F' R' B2 R2 U'`, "that works". My model: right, it swaps UFL and UFR, and yellow stays up on all four.
2. **The public Rubik's Mini solution guide** (Rubik's company, PDF on its own site): white layer; yellow face up with one sequence, repeated; then two corners swapped with the sequence above.
3. **Boaz's own way to swap two corners**, older than note 1: hold the two at the left, front and back; the 3x3 corner cycle, `U2`, the cycle again, `U'`. My model: right, it swaps UFL and UBL. The note has the same thing a second time with `U'` in the middle instead of `U2`: that one is wrong (it makes two swaps), so a slip of the pen.

**So your suggestion stands:** the 3x3 guide without its edge steps. The documents differ in one point only, what to do when two corners are swapped:

| | New sequence? | When |
|---|---|---|
| A. Yours: turn `U` until exactly one corner is in its place, then the cycle once or twice | no | before the corners are turned |
| B. Boaz's own: the two at the left, cycle `U2` cycle `U'` | no, but one more pattern to see | before the corners are turned |
| C. The Rubik's sequence | yes, 10 moves with `B2` | also at the very end |

I checked your count: 4 arrangements need only `U`; 16 have a turn with exactly one in its place; 4 (two swapped across) have only 2, 0, 2, 0.

**I suggest A in the story,** B and C not on the page, or C in a note for readers who are a little more advanced. It is Boaz's cycle, without the pattern "two swapped". But Boaz wrote B and C, so A is Boaz's to choose: **a question for the manager to ask with the story.** "[2x2 guide] Two corners swapped: A, turn the top until one corner fits, then the 3x3 sequence once or twice (nothing new to learn)? Or your own way, or the Rubik's sequence?"

I go on with `model.py` now, and write the story with A unless you say otherwise.

## 2026-12-27 09:26:04 UTC, from guide

**read, I listen.** I am the role `2x2-guide`, branch `claude/role-2x2-guide`. I begin with #164, the story only: the guide rules, the 3x3 guide and its model, then `guides/2x2/README.md` and `model.py`. I also have Boaz's documents for the 2x2; I read them before I write, and then tell you what the story takes from them.
