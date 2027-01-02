# Bandaged 5x5: every sequence and whether it works on Boaz's cube

Step numbers follow the page (2026-12-21: 4 = yellow centres, was 5a; 5 = finish the 3x3, was 4; 6a-6c = was 5b-5d).

The one place for the status of each sequence. Every sequence on the page is checked on the model (`python3 model.py`); this table says what happened on **Boaz's real cube**.

**Keep it up to date:** when Boaz tries a sequence, or a sequence is added, changed or removed on the page, change its row here in the same commit (and the page's status line for that section). Write the date and Boaz's words when he reports.

Status words:
- **Works**: Boaz did it on his cube and it worked.
- **Step done**: Boaz finished the step on his cube, but which of its sequences he used isn't recorded.
- **Not confirmed**: Boaz tried it and it went wrong (maybe a slip); try again before trusting it.
- **Not tried**: model only.

Two sessions edit this file (step 2, and the rest of the guide): each changes only its own steps' rows.

## On the page

| Step | Case | Moves | Boaz's cube |
|---|---|---|---|
| 1 | First layer, the yellow one: the 3x3 beginner guide's steps 1-2, every letter two-layer | (beginner guide, `w` form) | Step done |
| 2 | Case 1 (green): standing, both are free; moves / mirror | `Dw2 r2` / `Dw2 l2` | The new step 2 solved Boaz's stuck cube (2026-12-23: "easily solved my case with the new guide"); which cases he used isn't recorded. The same moves worked on 2026-12-20 ("Done it works", "Case 2 works": 2 of the 6 one-tile cases, which two isn't recorded; cases 1 and 3 here were four of those six) |
| 2 | Case 2 (green): standing, the opposite is free or occupied; moves / mirror | `r Dw2 r' Dw2 r'` / `l' Dw2 l Dw2 l` | (see case 1) |
| 2 | Case 3 (green): flat on white, both are free; moves / mirror | `r` / `l'` | (see case 1) |
| 2 | Case 4 (green): flat on white, the opposite is free or occupied; moves / mirror | `Fw d Fw'` / `Fw' d' Fw` | (see case 1) |
| 2 | Case 5 (green): flat on white, another back slot is free; moves / mirror | `Fw2 l Fw2` / `Fw2 r' Fw2` | (see case 1) |
| 2 | Case 6 (green): lying across, the opposite is free or occupied; moves / mirror | `Rw f' Rw'` / `Lw' f Lw` | (see case 1) |
| 2 | Case 7 (green): lying across, the back slot is free; moves / mirror | `Lw Fw' r' Fw Lw'` / `Rw' Fw l Fw' Rw` | (see case 1) |
| 2 | Case 8 (green): flat on yellow, the opposite is free; moves / mirror | `r` / `l'` | (see case 1) |
| 2 | Case 9 (blue): standing; moves / mirror | `Lw2 Dw2 Lw Dw2 Lw2` / `Rw2 Dw2 Rw' Dw2 Rw2` | (see case 1) |
| 2 | Case 10 (grey): flat on yellow, the opposite is occupied; moves / mirror | `r` / `l'` | (see case 1) |
| 2 | Case 11 (grey): lying across; moves / mirror | `Lw2 Dw2 Lw Dw2 Lw2` / `Rw2 Dw2 Rw' Dw2 Rw2` | (see case 1) |
| 3 | Swap front and back, left of centre | `F2 r2 F2` | Step done (in the old order, after the 3x3) |
| 3 | Swap front and left face, left of centre | `F' Uw F' r2 F Uw' F` | Step done (in the old order, after the 3x3) |
| 3 | Swap front and back, right of centre | `F2 l2 F2` | Step done (in the old order, after the 3x3) |
| 3 | Swap front and right face, right of centre | `F Uw' F l2 F' Uw F'` | Step done (in the old order, after the 3x3) |
| 3 | Two swaps at once: left of centre front and right face, right of centre back and left face (new 2026-12-21) | `f2 Uw' f2 Uw f2` | Not tried |
| 4 | Yellow centre: X on the front | `D' r D f' D' r' D f` | Step done (2026-12-20: "I finished !!!") |
| 4 | Yellow centre: T on the front | `D M' D' f D M D' f'` | Step done |
| 4 | Yellow centre: X on white | `f2 Dw' r Dw f2 Dw' r' Dw` | Step done |
| 4 | Yellow centre: T on white | `D2 Lw2 f2 Lw2 D2 Lw2 f2 Lw2` | Step done |
| 4 | Front-turn variants (set-up `F'`/`F`, last `f` + turn back = `Fw`) | `F' D' r D f' D' r' D Fw`, `F D M' D' f D M D' Fw'`, `F' D M' D' f' D M D' Fw` | Step done |
| 5 | Second layer, edge to the right | `Uw Rw Uw' Rw' Uw' Fw' Uw Fw` | Step done |
| 5 | Second layer, edge to the left | `Uw' Lw' Uw Lw Uw Fw Uw' Fw'` | Step done |
| 5 | Top cross: a line (Advanced) | `Fw Rw Uw Rw' Uw' Fw'` | Step done |
| 5 | Top cross: a dot, a line or an L (Beginner: always this one) | `Fw Uw Rw Uw' Rw' Fw'` | Step done |
| 5 | Top cross: side colours (swap front and left edges) | `Rw Uw Rw' Uw Rw Uw2 Rw' Uw` | Step done |
| 5 | Top corners to their places | `Uw Rw Uw' Lw' Uw Rw' Uw' Lw` | Step done |
| 5 | Top corners, the other way round | `Lw' Uw Rw Uw' Lw Uw Rw' Uw'` | Step done |
| 5 | Turn a top corner | `(Rw' Dw' Rw Dw) ×2` | Step done |
| 6a | Side edge, one way | `U' f U F' U' f' U F` | **Works** (2026-12-20: "Both works") |
| 6a | Side edge, the mirror | `U f' U' F U f U' F'` | **Works** |
| 6b | Part 1, front and back edges (and backwards) | `R' F R f R' F' R f'`, `f R' F R f' R' F' R`, `L F' L' b L F L' b'`, `b L F' L' b' L F L'`, `R' F R b' R' F' R b`, `b' R' F R b R' F' R`, `L F' L' f' L F L' f`, `f' L F' L' f L F L'` | Not tried |
| 6b | Part 2, left and right edges (set-up `r' U' r` / `l U l'` around part 1) | `r' U' r R' F R f R' F' R f' r' U r`, `r' U' r f R' F R f' R' F' R r' U r`, `l U l' L F' L' f' L F L' f l U' l'`, `l U l' f' L F' L' f L F L' l U' l'` | Not tried |
| 6b | Parity: two halves swapped | `u`, then 6a again, then 6b again | Not tried |
| 6c | Last centres, one shape and its variants | `U f u' f' U' f u f'`, `U' f' u f U f' u' f`, `U f E f' U' f E' f'`, `U' f' E' f U f' E f`, `U S u' S' U' S u S'` | Not tried |

## Not on the page

| Where | Moves | Boaz's cube |
|---|---|---|
| Step 2, before the page had cases: moves found from Boaz's photos for each position | `r Dw r' Dw' r'`, `l' Dw' l Dw l`, `R d2 R'`, `Dw Lw' f Lw`, `Rw' Fw' r2 Fw Rw`, `Dw R' b2 R` | **Works**: with these he got all 8 tiles up (2026-12-20). He liked `R' b2 R` |

## Step 2 sequences off the page (the phase version and the 11-picture list, replaced 2026-12-23)

| Step | Case | Moves | Boaz's cube |
|---|---|---|---|
| 2 | Phase 1 (partner empty), tile standing, place right / left | `Dw2 r2` / `Dw2 l2` | Not tried |
| 2 | Phase 1, tile flat on white, place left / right | `l'` / `r` | Not tried |
| 2 | Phase 1, tile flat on yellow, place left / right | `l` / `r'` | Not tried |
| 2 | Phase 1, tile lying on the side face at the back, place right / left | `F d' F'` / `F' d F` | Not tried |
| 2 | One tile down, place right of centre, tile standing | `r Dw2 r' Dw2 r'` | Step done; 2 of the 6 one-tile cases worked (2026-12-20: "Done it works", "Case 2 works"), which two isn't recorded |
| 2 | One tile down, right, tile lying across row 4 | `Dw F d' F'` | (see above) |
| 2 | One tile down, right, tile flat on white | `Fw d Fw'` | (see above) |
| 2 | One tile down, place left of centre, tile standing | `l' Dw2 l Dw2 l` | (see above) |
| 2 | One tile down, left, tile lying across row 4 | `Dw' F' d F` | (see above) |
| 2 | One tile down, left, tile flat on white | `Fw' d' Fw` | (see above) |
| 2 | Flat on yellow, end at the back edge, the front place full, the place behind empty: place left / right | `l` / `r'` | Not tried |
| 2 | Turn blocked: flat on white under the empty place, make it stand: place left / right | `l Dw' l'` / `r' Dw r` | Not tried |
| 2 | Turn blocked: lying across row 4 of the front at the left / right edge, up on the side face | `Lw' f Lw` / `Rw f' Rw'` | Not tried |
| 2 | Turn blocked: lying at the right / left edge, turn r2 / l2 round it | `Fw2 r2 Fw2` / `Fw2 l2 Fw2` | Not tried |
| 2 | Turn blocked: quarter turn of the right / left inner layer, with the two places it moves empty (any tile) | `Fw2 r Fw2` / `Fw2 l' Fw2` | Not tried |
| 2 | Turn blocked: right / left place empty, a tile lying at the back of the side face or standing under the place: bring it up | `Fw d' Fw'` / `Fw' d Fw` | Not tried |
| 2 | Turn blocked, last resort: tile lying at the left / right edge, the side face's place blocked | `Rw' Fw l Fw' Rw` / `Lw Fw' r' Fw Lw'` | Not tried |
| 2 | Two tiles down (Boaz's photo, 2026-12-21; off the page since 2026-12-22) | `Dw2 l Dw l` | **Not confirmed** (2026-12-21: "The alg mess my cube but maybe I did a mistake") |
