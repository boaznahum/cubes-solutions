# 4x4: the work plan

By the creator, 2 January 2027. **Name** "4x4", **slug** `4x4` (guide `guides/4x4/`, app `apps/4x4/`, tools `tools/4x4/`). **Boaz, 2 January 2027: "Short one, start 4x4"**: the team starts, and special case A has the short sequence as the main one.

Boaz, 2 January 2027: "design and write documents for next cube 4x4 the reduction method use the simplest algorithm for parity edge and corner swap, use my cubesolve repo as reference don't invite any new algorithm" (invent; typing mistakes corrected).

## 1. What is known

The source ([cubesolve](https://github.com/boaznahum/cubesolve) at `fe71fab2`), notation, colours, his photos and the check program are the same as in the plan of the [big cubes](../big-cubes/PLAN.md), section 1. Check program: `python3 tools/big-cubes/sequences.py`.

**The cube:** 8 corners, 24 edge pieces (12 pairs), 24 centre pieces. No centre is fixed. Boaz's has no stickers; maker's logo on one white centre piece.

**What is new compared with a 3x3:** centres, pairs, and two cases that a 3x3 never shows.

## 2. The story

Boaz has said start with this plan: the steps can be written.

| Step | Start, goal | How | Where |
| --- | --- | --- | --- |
| **1. Centres** | mixed; each side has its 2x2 middle, the colours in the right order | rows first, then the commutator | short here, with the link to `big-cubes`, `#centres` |
| **2. Edge pairs** | centres done; 12 pairs | slice, flip, slice back | short here, link to `#edges` and `#last-edges` |
| **3. Like a 3x3** | pairs count as one edge, the four centre pieces as one centre; only outer layers turn | link to the [3x3 guide](../../guides/beginner-3x3/), steps 1 to 6; **not written again** | the 3x3 guide |
| **4. Special case A, one pair flipped** | the 3x3 guide's step 4: **one or three** yellow pairs face up (a 3x3 has none, two or four) | the sequence below | here |
| **5. Special case B, two corners to swap** | the 3x3 guide's step 5: **just two corners** are in their places. None is: do that step's sequence once or twice, until one or two are right (checked: never more than twice) | the sequence below | here |

Steps 4 and 5 are not "after step 3": the page says at which step of the 3x3 guide to look, with a picture of each.

### Special case A: one pair flipped

**`(r' U2) ×4 r'`**, the pair to turn at the top front. Source: `EdgeSliceParity.py`, lines 139 to 156 (there from the left side). After it four pairs are open: top front, top back, bottom front, bottom back. The corners and all centres stay. Pair them again (step 2) and go through the 3x3 once more.

| Compared (all checked on 4x4) | Turns | To remember | What is lost |
| --- | --- | --- | --- |
| **`(r' U2) ×4 r'`**, cubesolve's basic one | 9 | one pair of turns, repeated | four pairs open; the 3x3 part again |
| `r' U2 l F2 l' F2 r2 U2 r U2 r' U2 F2 r2 F2`, cubesolve's advanced one | 15 | no pattern; both inner layers | nothing |
| `Rw U2 x Rw U2 Rw U2 Rw' U2 Lw U2 Rw' U2 Rw U2 Rw' U2 Rw'`, well known ([J Perm](https://jperm.net/4x4), from search results, the page itself could not be opened) | 15 and a cube turn | half a pattern; only wide turns | two corners and the left and right pairs at the top change places |
| `Rw U2 Rw' U2 Rw U2 Rw U2 Lw' U2 Rw U2 Rw' U2 x' U2 Rw2`, [Ruwix](https://ruwix.com/twisty-puzzles/big-cubes-nxnxn-solution/) | 15 and a cube turn | the same | top layer only |
| `r2 B2 U2 l U2 r' U2 r U2 F2 r F2 l' B2 r2`, [Ruwix's 4x4 page](https://ruwix.com/twisty-puzzles/4x4x4-rubiks-cube-rubiks-revenge/) | 15 | no pattern | nothing |

**Why the first:** it is the only one that a reader knows by heart after one look, and it is the basic one of Boaz's own solver. Its price is real: much is done twice. So the second one stands under it, in Advanced: "keeps everything". Boaz chose the short one (2 January 2027), and the same day: **"the long one is in the advanced section in the guide and in the application"**. So in both: Beginner has only the short one, Advanced the long one.

### Special case B: two corners, or two pairs, to swap

**`r2 U2 r2 Uw2 r2 Uw2 U2`**: 7 turns, only half turns, so no direction to remember. It swaps the top front pair and the top back pair, and nothing else. Source: `CornerSwapParity.py`, lines 89 to 116, without the last `U2`; with it on [Ruwix](https://ruwix.com/twisty-puzzles/big-cubes-nxnxn-solution/). **One sequence for both swaps:**

- **two pairs** opposite each other are wrong: the sequence, done;
- **two corners** are wrong: the same sequence; then again from the 3x3 guide's step 4, the side colours of the cross. Then the corners come right with its step 5. The first two layers stay.

cubesolve solves the whole 3x3 again at this point. That isn't needed: with the last `U2` only the two pairs move (checked, and also that the 3x3 guide goes on from there).

| Compared (all checked) | Turns | To remember | After it |
| --- | --- | --- | --- |
| **`r2 U2 r2 Uw2 r2 Uw2 U2`** | 7 | half turns, two layers take turns | side colours of the cross and corners again |
| `Rw2 f2 U2 Fw2 U' Rw2 U2 Fw2 U Fw2 R2 U2 F2 Rw2 U`, two diagonal corners, cubesolve's advanced one (lines 286 to 330) | 15 | hard | nothing |
| `z r2 U2 R' U2 R' U2 R x U2 Rw2 U2 B2 L U2 L' U2 Rw2 U2 z' y'`, two corners side by side, the same (lines 334 to 393) | 17 and cube turns | hard | nothing |

The two long ones need two different cases and are not on the page; the README names them.

## 3. The work

**Lines 1 to 7 are done, the guide is live (2 January 2027).** Next: 8.

All of [`CAPABILITIES.md`](../../how-to-create-a-cube/CAPABILITIES.md) is in these lines. App and videos begin when the guide is final and on `main`.

| No. | Work | Who | Waits for | Done when |
| --- | --- | --- | --- | --- |
| 1 | `guides/4x4/model.py` on the model of `big-cubes`, with the sequences of section 2 in `CHECKS` | Guide | big-cubes 1 | `python3 model.py` passes |
| 2 | The whole method by the page's rules, with the 3x3 guide's own steps for step 3 | Guide | 1, big-cubes 2 | 2,000 mixed cubes solved; A and B each come up in about half of them; the turns with the simple and the long sequence A are printed |
| 3 | The story on the page | Guide | - | the QA reads it against section 2 |
| 4 | Pictures, realistic, with the cube of `big-cubes`; how to see A and B, beside the 3x3 picture of the same step | Guide | 1, big-cubes 4 | as in `CAPABILITIES.md`, the QA on a phone |
| 5 | The page with steps 1 to 5; links into `big-cubes` and the 3x3 guide, which open at the right step | Guide | 2, 3, 4, big-cubes 8 | the guide lines of `CAPABILITIES.md` |
| 6 | Cheat sheets: centres, pairs, A, B, and the 3x3 steps in short, one page each | Guide | 5 | `tools/cheat-sheet-fit.js` |
| 7 | Icon, README, list, `sitemap.xml`; link from `big-cubes`; live | Guide, QA | 5, 6 | live on a phone |
| 8 | App: the engine: model, solver by the guide's steps, ready cubes, Scramble | App | 7 | the engine's own test, 1,000 cubes |
| 9 | App: 3D, free play with the inner layers (a swipe on an inner layer), colours by hand, guiding in both languages, voice; special case A: Beginner the short sequence, Advanced the long one, as in the guide; the 3x3 steps from the code of the 3x3 app | App | 8 | each row of the app's table: yes, or why not |
| 10 | App: photos | App | 8, photos of a mixed cube from Boaz | his photos are read without a mistake |
| 11 | Videos, English and Hebrew | Video | 7, 9 | the videos' part of `CAPABILITIES.md` |
| 12 | Guide, app and videos link to each other | QA | 9, 11 | every link tapped |

## 4. What went wrong elsewhere, and what is done here

- **"Parity" says nothing to a beginner.** The page says "one pair is flipped" and "two corners to swap"; the word parity stands once beside each, for those who search for it.
- **A 3x3 reader looks for the mistake in the 3x3 part.** Say at the start of step 3 that these two cases can come, and that no mistake was made.
- **The centres' colours in a wrong order** show at the white corners (step 2 of the 3x3 guide): at least two of them fit nowhere, because a corner has its three colours in a fixed order round it. Step 1 ends with a check by eye.

## 5. What still needs Boaz

Only line 10 waits for him: six photos of the mixed cube, for the app. For nicer pictures, not needed: one with a layer half turned.
