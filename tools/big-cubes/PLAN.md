# Big cubes, commutators and edge pairing: the work plan

By the creator, 2 January 2027. **Name** "Big cubes: commutators and edge pairing", **slug** `big-cubes` (guide `guides/big-cubes/`, tools `tools/big-cubes/`). Roles: QA and Guide. **No app and no videos** unless Boaz says so.

Boaz, 2 January 2027: "create a team for communicators and edge pairing for bug cube this will be used as reference in the 4x4 and all other big cubes" (commutators, big cube). "use my cubesolve repo as reference don't invite any new algorithm" (invent). The order says: no round of questions; what the creator decided alone is in section 2, and Boaz sees it on the site.

## 1. What is known

**What it is:** a reference page, not one puzzle. The 4x4 ([its plan](../4x4/PLAN.md)) and every later big cube link to its steps, so **the ids of its headings never change**: `notation`, `commutator`, `centres`, `edges`, `last-edges`, `flipped-edge`, `which-cube`.

**The source:** Boaz's [cubesolve](https://github.com/boaznahum/cubesolve), read at commit `fe71fab2`; only read, never changed. Below, `BC/` is `src/cube/domain/solver/common/big_cube/` there. Second source, for what is well known: [Ruwix, big cubes](https://ruwix.com/twisty-puzzles/big-cubes-nxnxn-solution/) and [Ruwix, 4x4](https://ruwix.com/twisty-puzzles/4x4x4-rubiks-cube-rubiks-revenge/). Both go in the credit under the title.

**Every sequence is checked:** `python3 tools/big-cubes/sequences.py`, on 4x4, 5x5, 6x6 and 7x7. It follows every single sticker, so "nothing else moves" is exact. `sequences.py show 5 "d R F' U R' F d'"` prints what any moves do.

**Notation, as in the guide of the bandaged 5x5:** `R` the outer layer; `r` **only** the layer next to it; `Rw` both together; `M E S` the middle layer of an odd cube; `3R` only the third layer. Ruwix writes the same. Many pages use `r` for two layers: say so on the page.
On a 4x4, `3L'` and `r` are the same turn: in the 4x4 examples write `r`.
cubesolve counts inner layers from 1: its `M[1]` is `l`, `E[1]` is `d`, `M[2]` is `3L`.

**Colours:** the site's: yellow up, white down, blue front, green back, red right, orange left. Boaz's 4x4 has the same.

**His photos:** Drive, folder "4x4" (`1ZbOlpBM0KNlGfRrWzbjRiI1CWrYAiVTg`), HEIC, 3024 x 4032, most of them there several times; seven different ones, all of the solved cube:

| Photo | Shows |
| --- | --- |
| 5024, 5025, 5026, 5027, 5028 | blue, red, green, white, yellow, each from straight above. Orange alone is not there; its colour is seen at the rims of 5026 and 5027 |
| 5029 | corner view: red, blue, yellow |
| 5030 | corner view: white, green, red |

The cube has no stickers, the plastic itself is coloured; the pieces have round corners where four meet, and small dark holes there. One white centre piece has the maker's logo: **don't draw it.** No photo of a turned layer, none of a 5x5: draw both with the same shape. To open them: `tools/redi-barrel/heic_to_jpg.py`. They stay in Drive.

## 2. The story, decided by the creator

**The order is that of cubesolve** (`reducers/beginner/BeginnerReducer.py`): all centres, then all edges; then the cube is solved like a 3x3.

| Part | Start, goal | What the page says |
| --- | --- | --- |
| **1. What a commutator is** | nothing; the reader understands one idea | Do A, do B, undo A, undo B: `A B A' B'`. If A and B have only one place in common, only three pieces move. Example that he can try on a solved cube: part 2's sequence, in four pictures |
| **2. Centres** | any cube; goal: each side has one colour in the middle | **First the easy way,** while nothing needs to be saved: bring a row, turn the face, take the row back: `l' F2 l`. **Then the commutator,** which moves three centre pieces and nothing else |
| **3. Edges** | centres done; goal: the pieces of each edge have the same two colours, the same way round | The edge to build at front left, its missing piece at front right: **slice, flip, slice back.** If the piece at the right is the wrong way round, do the flip alone first |
| **4. The last edges** | two edges open | The same sequence; it repairs both |
| **5. One edge left with a piece turned round** | only on cubes from 5x5 up | The simple sequence; it opens four edges, so pair again. Nothing is built on them yet, so this costs little |
| **6. Which cube needs what** | | A table, 4x4 to 7x7: which centre pieces, how many pieces in an edge, which special cases. The two cases in the last layer of a 4x4 and 6x6 are in the 4x4 guide: link it when it is there |

Even cubes (4x4, 6x6) have no fixed centre: the order of the colours must be made right by the reader. Say it in part 2, with the picture: white opposite yellow, blue opposite green, red opposite orange; yellow up and blue in front: red is right.

### The sequences, each with its source

| For | Sequence | Source | What it does (checked) |
| --- | --- | --- | --- |
| centres, from the bottom | `l' F 3L' F' l F 3L F'` (4x4: `l' F r F' l F r' F'`) | `BC/commutator/CommutatorHelper.py`, lines 762 to 772: `[M', F, M', F', M, F, M, F']` | three centre pieces, nothing else |
| centres, from the top | `l F 3L F' l' F 3L' F'` (4x4: `l F r' F' l' F r F'`) | the same, for the other source side | the same |
| the same for any two different inner layers | another pair of layers in the place of `l` and `3L`; the middle layer too: `l' F M' F' l F M F'` | the same | the same, every pair on 4x4 to 7x7 |
| a whole row of centres | `l' F2 l` | `BC/commutator/block_by_slice_swap_helper.md`, lines 253 to 258 | swaps the row, **and moves edges and corners**: only before the edges |
| edges: slice, flip, slice back | `d R F' U R' F d'` | `BC/NxNEdges.py`, lines 276 to 281 and 449; the same on Ruwix's 4x4 page for the last edges, with `Dw` | the lower piece at front left and the upper one at front right change places, turned the right way. Centres and all finished edges stay whole; edges and corners change places |
| the flip alone | `R F' U R' F` | `BC/NxNEdges.py`, line 449 | turns the edge at front right round |
| one single edge piece | `U R U' l' U R' U' l`, mirror `U' L' U l' U' L U l` | `BC/commutator/E2ECommutator.py`, lines 232 to 252 | three edge pieces, nothing else. In the page's box "for the curious" and as the second example of a commutator; the steps don't need it |
| one edge, a piece turned round | `(r' U2) ×4 r'` | `BC/EdgeSliceParity.py`, lines 139 to 156 | turns it; opens the edges front top, back top, front bottom, back bottom; centres stay |
| the same, third layer (6x6, 7x7) | `(3R' U2) ×4 3R'` | the same | the same |

His code writes the last one with `M[1]'`, which is `l'`; the page uses `r'`, the same idea from the right side, as in most published versions. Both are checked. They open different pieces of the same four edges, so don't mix them in one example.

**Simplest, and why:** for one edge with a piece turned round cubesolve has two: the simple one above (9 turns, one pattern) and `r' U2 l F2 l' F2 r2 U2 r U2 r' U2 F2 r2 F2` (15 turns, no pattern, opens nothing; `EdgeSliceParity.py`, lines 158 to 182, from [SpeedCubeDB](https://speedcubedb.com/a/6x6/6x6L2E)). Here the simple one: easy to remember, and only edges are lost. The other one is named on the page for those who want to lose nothing.

## 3. The work

| No. | Work | Who | Waits for | Done when |
| --- | --- | --- | --- | --- |
| 1 | `guides/big-cubes/model.py`, any size from 4, built on `sequences.py`; all sequences of section 2 in its `CHECKS` | Guide | - | `python3 model.py` passes for 4 to 7; `sequences.py` imports the model and still ends with "all right" |
| 2 | The whole method by the page's rules only: a program centres and pairs mixed cubes | Guide | 1 | 1,000 mixed cubes each of 4x4 and 5x5, 100 of 6x6: centres and edges done every time; how often part 5 came up is printed |
| 3 | The story on the page: title, credit, contents, parts 1 to 6, the fixed ids | Guide | - | the QA reads it against section 2 |
| 4 | The shape of the realistic cube from his photos, any size from 4; first look at the renderer of `tools/beginner-3x3/cube3d.py` and `tools/bandaged-5x5/real3d_guide.py` | Guide | - | a 4x4 beside photos 5029 and 5030; a 5x5 with the same shape |
| 5 | Pictures: notation (`R`, `r`, `Rw`, `3R`, `M`); a commutator in four pictures; before and after for every sequence; what doesn't matter grey; shadow faces where a hidden face matters (bottom and back in parts 1 to 5) | Guide | 1, 4 | `tools/guide-rules-check.py`, and the QA looks at each on a phone |
| 6 | The rest of the page: each part with goal, matters / doesn't matter, cases in the order to try, examples on 4x4 and on 5x5 | Guide | 2, 3, 5 | every guide line of `CAPABILITIES.md` but the app's |
| 7 | Cheat sheets in colour and black and white, one page each | Guide | 6 | `tools/cheat-sheet-fit.js` |
| 8 | Icon, `README.md`, line in the list of guides, `sitemap.xml`, description, canonical link; on the site | Guide, then QA | 6, 7 | live, looked at on a phone; the QA tells `4x4-creator` |

Not for this guide, and why: app and videos (not asked for); "a link to its app" (there is none). Issues: one for each line, "Big cubes guide: ...", by the manager.

## 4. What went wrong elsewhere, and what is done here

- **The letters for the layers** differ between web pages. Each sequence taken from a page is first run in `sequences.py`.
- **A commutator looks like magic when only the moves are shown.** First the picture of the three pieces with arrows, then the moves.
- **Same-colour centres hide mistakes.** The model tells them apart; a check by colours alone says too little.
- **Words of cubesolve's comments are not proof.** In `CornerSwapParity.py` the basic sequence is called a swap of two corners; it swaps four corners in two pairs and two edges. The model decides.

## 5. What still needs Boaz

Nothing stops the work. A photo of the cube with a layer half turned would make line 4 better.
