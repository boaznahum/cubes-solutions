# Star Square-1

Page: https://boaznahum.github.io/cubes-solutions/guides/star-square-1/

A Square-1 variant with a six-pointed star face: 6 pieces per layer and one slice through the centre. It's sold as a "Star" or "Hexagonal" Square-1.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The solution page: how to hold it, notation, 4 beginner steps (Step 4 has two fixes: `(A H')`×5 and the shorter P), an Advanced section (Step 3 with the two front 3-cycles and the rule for choosing one, the back layer by flipping, how it ends: one pair → Step 4, both layers → A once; the both-layers tip), practice |
| `cheat-sheet.html` | Every sequence on one printed A4 page, with small before/after pictures (`img/cheat-*.svg`, drawn by `figures.py`). Orange arrows on each before picture show where every moving piece goes, read from the model; the two 3-cycles are one picture each with arrows, no after (no room). Check it still prints on one page after any change |
| `model.py` | The puzzle model; asserts what every sequence on the page does |
| `figures.py` | Draws every picture in `img/`: `check`, `hold`, `notation`, `slice`, `step1`, `step2`, `step2-use`, `step3-a`, `step3a-example`, `step3b-example`, `step3-cycles`, `adv-example`, `step3-align`, `step4-a`, `step4`, `step3-both`, `step4-flip` (`.svg`). The `step2` map and the worked examples are drawn from `model.py` states. Multi-picture figures (`check`, `slice`, `step1`, `step2-use`, `step3-a`, `step3-cycles`, `step3a-example`, `step3b-example`, `adv-example`, `step4-flip`) come in two layouts: `NAME.svg` (2 wide, or 3 for front/back columns; for phones) and `NAME-wide.svg` (3+ wide, for screens 700px and up, and in print; the page's `<picture>` picks it). Arrows between pictures are drawn only within a row; a picture that starts a row carries its move in its title. Drawings with side text (`hold`, `notation`, `step2`, `step4`) also come as `NAME.svg` (side text moved under the drawing, for phones) and `NAME-wide.svg` (side by side, for screens 700px and up and print) |
| `anim.js` | Animation data for the page's players (A, the 3a and 3b examples, the Advanced example, A H' five times): every state after every move, from `model.py`. Written by `figures.py`; the player is `guides/assets/player.js` |
| `HANDOFF.md` | Notes for a new session: where the work stopped and how Boaz wants it done |
| `img/photo.jpg` | Boaz's puzzle (used on the main page card) |

## How it is held, and the notation

The page, the model and the pictures all use one way of holding the puzzle. It's how Boaz holds it:

- The **star face points at you**, like a picture. That's the **front layer**. The other layer is the **back layer**.
- The slice line runs **up and down** through the centre disc. The left hand holds the left half still. The right hand turns the right half.

Moves:

| Move | Meaning |
| --- | --- |
| `F` | Front layer one click (60°) clockwise, as you look at it |
| `H` | Back layer one click clockwise **as seen from the front**. Not the 3x3 `B`: `H` = `B'`, `H'` = `B`. Boaz chose `H` (2026-12-12) so every turn is described from the front, and a new letter so cubers don't read it as `B` by habit. The page never writes `B`; `model.py` still accepts `B` only to check `H` = `B'` |
| `'`, `2` | Turn the other way, turn two clicks |
| `/` | Right half turned 180° about the left-right axis; its front and back pieces trade places |
| `flip` | Not a puzzle move: roll the whole puzzle over, top edge towards you, so the back layer faces you and the slice stays on the right |

Positions in each layer, named as you look at the star face: RU (right-up), R (right), RD (right-down), LD (left-down), L (left), LU (left-up). Back-layer pictures are drawn as if seen through the front layer, so back RU is right behind front RU.

These names are this site's own. Square-1 puzzles have no standard names for piece positions. An earlier version of the page held the puzzle star-up (`U`/`D`, top/bottom, RB/RF/LF/LB); it was changed because that was confusing in the hand. The model logic did not change, only the names.

## Colours (from Boaz's photos of both faces)

- Front layer: blue. Back layer: green. Step 2 sorts the pieces by this.
- The centre disc is the other way round: green on the blue side, blue on the green side.
- The sides of the pieces carry other colours (orange, red, white, yellow, grey); Step 3 uses them.

## Side colours in the pictures

From Step 3 on, every numbered piece has a strip on its outer edge in its side colour (`SIDE` in `figures.py`; the animations get it through `anim.js`). Boaz chose stand-in colours (2026-12-12): orange, red, white, yellow, grey, purple, clockwise from RU when solved, one colour per piece, the back piece behind each front piece the same colour. They are not the real puzzle's colours, and the page says so. To use the real ones, change `SIDE` and re-run `figures.py`.

## Assumptions (checked on Boaz's puzzle, 2026-12-17)

- 6 equal 60° pieces per layer, so the puzzle can't change shape.
- Layers turn in 60° clicks.
- The slice turns the right half 180° and swaps 3 front pieces with 3 back pieces.
- The centre disc turns with the slice. Sequences with an even number of `/` leave it as it was.
- No middle layer that changes during a solve.

## The sequences (all in `model.py`)

| Name | Moves | Effect |
| --- | --- | --- |
| Exchange | `/ F /` | front LU goes to back RD; back RU comes to front LD |
| A | `/ H' / F' H / F /` | swaps front RD↔LD and back RD↔LD |
| Front 3-cycles | `A F' A F`, `A F A F'` | three front pieces, back unchanged |
| Back 3-cycles | `A H A H'`, `A H' A H` | three back pieces, front unchanged. Checked but no longer on the page: Advanced flips and uses the front ones |
| P (parity) | `F' H' / H2' / H / F / H2' / H' / H2' / H2' /` | swaps front RD↔LD only |
| Beginner parity | `(A H')` × 5 | swaps front RD↔LD only; a back pair: flip first |
| Worked examples | `F' F' H / F / H3 / F /`, `F' A F' A F F`, `H2'`, the 3a/3b rounds (`EX_3A`, `EX_3B`), the Advanced rounds (`EX_ADV`: `A F A F'`, `F2 A F' A F`, `F2' A F A F'`), `flip F' P F flip` | the examples drawn on the page. The `/ F /` map starts from the bad state it fixes (`S_STEP2_MAP`: green at front LU, blue at back RU). The Step 2 example starts from a drawn state (`S_STEP2`: 2 wrong pieces per layer); the others start from the state the sequence solves |

## Open items

- None. Boaz checked the build on his puzzle (2026-12-17): 6 clicks per full turn, 6 pieces in the back layer, the disc shows two colours after one `/` and one colour after a second, no middle layer.

## Sources

No outside source is known. Boaz (2026-12-04): "I don't know where it comes from, I think Claude found the algorithm." The Claude Doc the page started from (https://claude.ai/artifact/HNtGP32FrAnxrRhCPxPfif) names no source either; it only says the sequences were checked on a computer model. The page's opening credit says this. If a source turns up, put it there.

## Planned changes (Boaz, 2026-12-12)

These notes were written before the H notation: a `B` in them is the 3x3 `B` (= `H'`).

Boaz's priorities:

1. **Split Step 3 (put each layer in order): it is too complicated.** Make a beginner version first. Being worked out with Boaz question by question. Checked so far: `A` with F setup turns (`F^k A F^-k`) can put the front layer in any order, because `A` swaps two neighbouring front pieces (RD, LD); at most 6 `A`s are needed (model check, 2026-12-12). Each `A` also swaps back RD and LD, so the back gets shuffled while you do the front.
   Boaz's beginner layout so far (2026-12-12): sub-step 1: with `A` (+ F setups), get the front layer in order except two swapped pieces; the last pair is left for a later step. Beginners ignore the back. Note for advanced solvers: turn B before `A` (and back after) to choose which back pair swaps, so the back gets useful swaps too. Sub-step 2 (back), Boaz's correction: flip the puzzle so the back layer faces you and sort it the same way, all the way (no pair left). Before each `A`, B puts the leftover pair of the first layer (now at the back) at RD/LD, so every `A` toggles it. Result: two possible states, solved, or only that one pair of the first layer swapped. Model check (2026-12-12): `A` with F and B turns reaches all 6!·6! = 518400 layer-sorted states, so `P` is not needed: a lone front swap is fixed by 5 `A`s that move every back piece one place (now written `(A H')` × 5). Each `A` toggles the front pair, 5 is odd. Step 4 (2026-12-12, Boaz): beginners never end with a pair in both layers (one more A in Step 3 fixes that), so Step 4 has only the one-layer case. Beginner fix with A only (on the page): `(A H')` x5 (was `(A B)` x5 before the H notation) swaps front RD/LD only, 45 moves; a back pair: flip first (Boaz: fewest sequences to memorise, so no `(A F)` x5); `P` kept as the shorter fix; the both-layers A fix is in Step 3's 3-cycle part. Written on the page 2026-12-12 as Step 3, parts 3a and 3b, with the 3-cycles kept as "Faster way". `model.py` runs the beginner method on 3000 random puzzles (`beginner_step3`).
2. **Every step opens with its target** (now a rule in `CLAUDE.md`).
3. **Advanced material in its own section after Step 4** (Boaz, 2026-12-12). Steps 1–4 are the beginner path only, with a pointer to Advanced. Next: Boaz leads the advanced layout, question by question.
4. **Advanced = only the 3-cycles** (Boaz, 2026-12-12). P stays in Step 4 next to `(A H')`×5, because it is much shorter. Advanced adds only the new sequence (3-cycles) and how it ends: solved, one pair swapped in one layer (→ Step 4), or a pair in each layer (→ A once). The cheat sheet follows: P is a Step 4 card; the Advanced card is the 3-cycles and their end cases.
5. **The rule for choosing a 3-cycle** (Boaz chose option 1, 2026-12-12: Advanced is framed as simpler, not faster). Block = longest run in order; the next piece goes to LD with F; spot at RD → `A F' A F`, at R or farther → `A F A F'` (farther: repeat); stop at 4. The back: flip and do the same, so only the two front 3-cycles are needed. `model.py` (`cycle_sort_front`, `advanced_step3`) runs the rule on 3000 puzzles: about 9 A's on average (beginner 9.5), at most 20; a third end solved, half with one pair, one in six with a pair in each layer. The best possible with these 3-cycles is about 6 A's; no easy rule found near that.

Other suggestions from Claude, agreed to remember and decide later:

- Section numbers clash with step numbers ("3. Step 1"). Boaz (2026-12-17): keep them; every guide numbers its sections the same way.
- The centre disc is explained in Step 1 and again in Step 4. Keep it in one place (Step 1). Boaz (2026-12-17): keep the page as it is.
- Step 1 is tiny: fold it into a "Before you start" part of Step 2 (three steps instead of four). Boaz (2026-12-17): keep the page as it is.
- Add a "Sequences at a glance" cheat sheet (`/ F /`, `A`, the 3-cycles, `P`); good for printing. Top or end: not decided.
- Move practice ("try each sequence on a solved puzzle") before the steps, or give each step a one-line "try it". Boaz (2026-12-17): keep the page as it is.
- The 30° shape-changing version is mentioned but not modelled: keep as a note or remove. Ask Boaz which build his puzzle is.
- Ask Boaz what he found confusing on the real puzzle.
