# Bandaged 5x5, step 2 only: prompt for a new session

**Status 2026-12-21 evening:** step 2 is written in full on branch `claude/affectionate-albattani-0ddiwh` (preview); see the folder README, "Step 2 on the page". The watcher's 1000 on a370c04: 984 solved, 16 stuck in step 2; three moves added since free all 16 (200/200 still pass). Next: the watcher's new 1000-cube runs (seeds 1 and 2), Boaz's review, publish, then tries on his cube.

Written 2026-12-21 at Boaz's request. He wants **a separate session that works only on step 2 problems** ("the long tiles up"), in parallel with another session that works on the rest of the bandaged 5x5 guide. Paste the block below into the new session as its first message (or say "read `guides/bandaged-5x5/HANDOFF-step2.md` and do what it says").

---

You work on **step 2 of the bandaged 5x5 guide only**, in the repository `boaznahum/cubes-solutions` (Boaz's site of twisty-puzzle solutions, GitHub Pages from `main`). Live page: https://boaznahum.github.io/cubes-solutions/guides/bandaged-5x5/#step2

## Read first

1. `CLAUDE.md` (house rules, all of them apply), `README.md` (repository root), `guides/bandaged-5x5/README.md` (the puzzle's full record: the long tiles, the plan, each step's design).
1b. `guides/bandaged-5x5/SEQUENCES.md`: every sequence and whether it works on Boaz's cube. Update its row whenever he tries one.
2. This file to the end.
3. Run `cd guides/bandaged-5x5 && python3 model.py` (every line must say `ok`) and `python3 figures.py` (redraws `img/`; must leave no change to existing pictures unless you meant one).
4. Look at Boaz's photo of the case below: `tools/bandaged-5x5/photos/step2-two-down-2026-12-21.jpg`.

## The puzzle and step 2 in short

- Calvin's Puzzle 5x5x5 Bandage Cube B455. 16 long tiles join pairs of pieces: 4 corner + edge half, 4 edge middle + T-centre, and **8 edge half + X-centre** (the ones step 2 is about). The model (`BARS` in `model.py`) matches his real cube (26 of 26 turn tests).
- A face turn plus its next layer (`Rw`, `Dw`, …) and the middle layers (`M`, `E`, `S`) are never blocked. Single outer or inner layers (`R`, `r`, `D`, `d`, `l`, …) can be blocked by a tile crossing their cut.
- **Step 1** solves the yellow layer of the big 3x3 (two-layer turns). **Step 2's goal:** the 8 edge-half + X tiles upright in the top two rows of the side faces, next to yellow, left or right of centre, on any face (step 4 sorts them). The yellow layer must stay solved. Nothing else matters.
- A tile "down" is somewhere below: **standing** in the bottom two rows of a side face, **lying** across row 4 of a side face, or **flat on white** (the bottom). Every tile keeps its side: "left stays left" (a tile left of centre, seen straight on, only ever fits a left-of-centre place).
- Hold for all of step 2: **yellow on top**. To see white, the reader tips the top away and back; never flips the cube (left and right would swap).
- Model coordinates: x to the right, y up, z towards you (front face z = 2, top y = 2, white bottom y = -2).

## What is on the page now (live)

1. **One tile down** (the other 7 up): six cases, always with the tile set up on the front by `Dw`, no back-face moves. Right-of-centre place: standing `r Dw2 r' Dw2 r'`, lying `Dw F d' F'`, flat `Fw d Fw'`; left: `l' Dw2 l Dw2 l`, `Dw' F' d F`, `Fw' d' Fw`. In the model: `STEP2`, `down_kind`, `step2_one`, `check_step2` (all 96 positions). Boaz confirmed two of the six on his cube; he doesn't remember which.
2. **Two tiles down** (section `#step2-two`, published 2026-12-21, commit a8f0f5b): **one case only**, Boaz's (below). Fix `Dw2 l Dw l`, then the one-tile moves. In the model: `STEP2_TWO`, `STEP2_TWO_DOWN`, `STEP2_TWO_MAKE`, `check_step2_two`. Picture `img/s2-two-down.svg` from `two_down_fig` in `figures.py`.

## Your first job: Boaz's two-tiles-down case

His words: "The state is that two tiles are down on the downside of the cube. I need a solution for it… Don't try to find all other solutions. That's this case, that I can continue." And: "The solution needs a step that reduces to the case of one tile, or a move that makes one tile not block the other."

**His photo** (`tools/bandaged-5x5/photos/step2-two-down-2026-12-21.jpg`): green face toward the camera, yellow at the top (away from the camera), white bottom tipped toward the camera. As I read it:
- Green face, top two rows: green tiles at columns 1, 3, 4, 5; column 2 (left of centre) has two separate small orange pieces = **the empty place, left of centre**.
- Green face, column 4, rows 4 and 5: a green tile **standing** in the bottom two rows, right of centre. Model: edge half (1,-2,2), X (1,-1,2).
- White face, row 2 from the green edge, columns 1 and 2: an orange tile **flat on white** across the left edge. Model: edge half (-2,-2,1), X (-1,-2,1).
- The second empty place is not in the photo (it must be a right-of-centre place: on the back, left or right face).

**Why he was stuck:** the one-tile case for this place is `l' Dw2 l Dw2 l`, but the flat orange tile crosses the cut of `l`, so `l` is blocked. And `D`/`d` are blocked by the standing tile.

**Fix found and published:** `Dw2 l Dw l`. `Dw2` turns the flat tile out of `l`'s way; the standing tile goes up into the empty place. Afterwards at most one tile is down (not always the orange one; a tile that was up can come down while the orange one goes up), and the one-tile rule finishes. Checked for all 4 faces the second empty place can be on (`STEP2_TWO_MAKE` rebuilds Boaz's state for each, by a search over the step 2 moves). **Not yet tried on his cube.**

So: **first ask Boaz whether `Dw2 l Dw l` worked.** If it did, mark it tried on the page and in the README. If it didn't, get a photo of where he is now (and of the faces not in the first photo), rebuild that state in the model, and find a short fix the same way (see "How the fix was found").

## Then, in this order (ask Boaz before starting each)

1. **Other two-tiles-down cases.** Classify them by kind (standing/lying/flat) and by whether one tile blocks the other's case. Boaz's idea: one general set-up move that stops one tile blocking the other, then the one-tile cases. Keep the cases few (see "How Boaz works").
2. **Three or more tiles down.**
3. **A tile flat on yellow** (no solution within 6 moves was found; Boaz: "I have some idea, not now").
4. **Teach the short moves.** Boaz reached "all 8 up" with `r Dw r' Dw' r'`, `l' Dw' l Dw l`, `R d2 R'`, `Dw Lw' f Lw`, `Rw' Fw' r2 Fw Rw`, `Dw R' b2 R`. He liked `R' b2 R` (face, inner half turn, face back) and wants the page to say **when such short moves work** (the conditions), as a rule a human can see.
5. Mark on the page which step 2 cases Boaz has tried.

## How the fix was found (reuse it)

- Build his state in the model: start from solved, apply inverses of the one-tile cases (conjugated by `y` and `Dw`) and of his short moves, keep states with exactly the wanted tiles down (`tile_places`, `down_kind`, `EDGE_TILES`), and turn the cube (`y`, `Dw`) until it matches the photo.
- Search: depth-first over a small move set (`F`, `Dw`, `d`, `D`, `l`, `r`, `Fw`, `Lw`, `Rw`, `f`, `E`, `M`, `S`, each with `'` and `2`), using `allowed(state, move, BARS)` so blocked turns are skipped. Goal: fewer tiles down, the yellow layer kept (corners and edge middles with y = 2 unchanged). Depth 4 runs in seconds. Keep only fixes that work for every possibility the photo leaves open.
- Every sequence on the page goes into `model.py` with a check, and `python3 model.py` must pass before you push.

## How Boaz works (keep to it)

- Short answers, lead with the moves. He is often on a voice call or a phone: open a reply with the result.
- Fewest cases to remember. Show patterns and say why something repeats ("human likes to see patterns, and if something is repeated he likes to know why"; e.g. `f F` written `Fw`).
- Bring the moving piece to the front first (`Dw`), no back-face moves, the cube drawn from the front and right with "front" marked; a bottom view is drawn "top tipped away" with its "front edge" marked. Pictures before → after, moves written in the picture, an orange arrow for the tile that moves, orange outlines on the tiles. Use `case_fig`, `two_down_fig`, `unit`, `bottom` in `figures.py`.
- Never guess a case without a photo. Say what is checked on the model and what is only read from a photo.
- **Preview before `main`:** render the section (Playwright, phone and desktop width), send the picture, ask "Publish?". Push to `main` only after he says so (fixes he asked for outright, like a missing contents link, can go straight in). Then check the live page.
- Every new `<h3>` gets an `id`, a contents entry and a "↑ Contents" link; run `python3 tools/guide-check.py` and `NODE_PATH=$(npm root -g) node tools/contents-links.js`.
- Don't touch `cheat-sheet.html` until Boaz says the guide is finished.

## Working in parallel with the other session

Another session works on the same folder (step 5 and the rest). To avoid clashes:
- Change only step 2: the `#step2` section of `index.html` (and its contents entries), the step 2 parts of `model.py` (`STEP2…`, `check_step2…`) and `figures.py` (`case_fig`, `two_down_fig`, the step 2 block in `main`), and the step 2 parts of the folder `README.md`.
- Commit small and often on your own `claude/…` branch. Before every push to `main`: `git fetch origin main && git merge origin/main`, re-run `python3 model.py` and `python3 figures.py`, and check that no other step's picture changed.
- Boaz's new photos go in `tools/bandaged-5x5/photos/`, resized (at most 1400 px) with EXIF removed.
