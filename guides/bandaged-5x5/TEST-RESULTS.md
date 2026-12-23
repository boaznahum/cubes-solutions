# Bandaged 5x5: test results (watcher session)

Results of the "Bandaged cube the watcher" session, 2026-12-21. Every number is from a script in this repository; rerun it to check. Use these numbers as the **baseline** when you try a different approach to a step: run the same script, same seeds, and compare.

## Latest: step 2 as 11 pictures, with the Picture 7 rule

On `main` 722aca3, cases version 0e12ca53 (62 algs on the page). Picture 7 (s2-unblock-stand-L/R) is not played when its moves only take four tiles round. Same tests as below.

| Run | Cubes | Finished | Loop / stuck | Blocked turn |
|---|---|---|---|---|
| Step 2 list, `step2_list_search.py stuck 5000 <seed>`, seeds 1, 2, 3 | 15000 | **15000** | 0 | — |
| Step 2 list, other reader choices, `test "<page order>" 5000 1` (2 tries each) | 10000 | **10000** | 0 | — |
| Whole guide, `solve_test.py 5000 --seed 1` | 5000 | **5000** | 0 | 0 |
| Whole guide, `solve_test.py 5000 --seed 2` | 5000 | **5000** | 0 (`full:2:3771` now solves) | 0 |
| Cubes with all tiles up, seeds 1 and 2 | 10000 | **10000** | 0 | 0 |

Whole guide, real scrambles: 328-642 turns, mean 491.

## Step 2 as 11 pictures, before the Picture 7 rule (90cb79d7)

On `main` e231af5, cases version 90cb79d7 (62 algs on the page). Page step order: 1 yellow layer, 2 long tiles up, 3 long tiles home, 4 yellow centres, 5 finish the 3x3, 6a side edges, 6b white edges, 6c last centres. Only the page's algs, each where its check holds; step 1 = the linked beginner guide; step 2 follows the page's list (first picture that matches with no turn blocked, then look again from Picture 1; a loop counts as stuck).

| Run | Cubes | Finished | Loop / stuck | Blocked turn |
|---|---|---|---|---|
| Step 2 list, `step2_list_search.py stuck 5000 <seed>`, seeds 1, 2, 3 | 15000 | **15000** | 0 | — |
| Step 2 list, other reader choices, `test "<page order>" 5000 1` (2 tries each) | 10000 | **10000** | 0 | — |
| Whole guide, `solve_test.py 5000 --seed 1` | 5000 | **5000** | 0 | 0 |
| Whole guide, `solve_test.py 5000 --seed 2` | 5000 | 4999 | 1 loop in step 2 (`full:2:3771`) | 0 |
| Cubes with all tiles up, seeds 1 and 2 | 10000 | **10000** | 0 | 0 |

The one loop, `full:2:3771`: 6 tiles down; the reader plays Picture 3 (s2-flat-R) twice, then Picture 7 (s2-unblock-stand-R) five times and comes back to a position it had. It happens when Picture 7 matches in more than one way and the reader always takes the same (first) way; with random choices (the list runs) the same cube finishes. Replay: `python3 guides/bandaged-5x5/solve_test.py --replay full:2:3771`.

Whole guide, real scrambles: 333-642 turns, mean 491.

## Whole guide in the new step order (13-picture step 2 list, 5f5484c4)

`python3 guides/bandaged-5x5/solve_test.py 1000 --seed 1|2 --no-cache` and `5000 --seed 1`, on `main` 466937c, cases version 5f5484c4 (63 algs on the page). Page step order since 2026-12-21: 1 yellow layer, 2 long tiles up, 3 long tiles home, 4 yellow centres, 5 finish the 3x3 (turned over), 6a side edges, 6b white edges (with parity), 6c last centres.

Rules (`ALG-RULES.md`): only algs that are on the page with a current stamp **and** in `algs.json` with conditions; each played only in a hold and set-up where its `check` holds (also in step 5, which the beginner solver plays); every move verified as hold + set-up + alg; no model search. Step 1 is the linked 3x3 beginner guide (Boaz). **Step 2 follows the page's one list**: the first picture that matches with no turn blocked, then look again from Picture 1; a loop counts as stuck. A cube no page alg can move on is **stuck** (a gap in the guide).

| Cubes | Solved | Stuck | Blocked turn (FAIL) | Turns (mean) |
|---|---|---|---|---|
| Real scrambles, 1000, seed 1 | **1000** | 0 | 0 | 352-606 (491) |
| Real scrambles, 1000, seed 2 | **1000** | 0 | 0 | 328-610 (492) |
| Real scrambles, 5000, seed 1 | **5000** | 0 | 0 | 333-607 (491) |
| All 8 tiles up, 1000 + 1000 + 5000 | **all** | 0 | 0 | 289-625 (462) |

Turns per step, 1000 real scrambles, seed 1 (`python3 tools/bandaged-5x5/step_turns.py 1000 1`):

| Page step | Mean turns | Share |
|---|---|---|
| 1 yellow layer | 56.0 | 11% |
| 2 long tiles up | 21.8 | 4% |
| 3 long tiles home | 14.0 | 3% |
| 4 yellow centres | 54.7 | 11% |
| 5 finish the 3x3 | 105.5 | 21% |
| 6a side edges | 31.1 | 6% |
| 6b white edges | 60.6 | 12% |
| 6c last centres | 147.8 | 30% |
| **Whole solve** | **491.5** | |

- Step 3 (tiles home), now right after step 2: 14.0 turns, was 16.7 as old step 4; the new s3-two-swaps is used in 379 of 1000 cubes.
- 6c (last centres) is still the biggest step, 30%.
- History, real scrambles, seed 1: 0/1000 before c89abdc; 513 (e36b3a00, step 2 gaps); 984 (62ce6de9); 1000/1000 (692cbf2a); step 2 as one list, 25000/25000 (8b73662b); new step order, 5000/5000 (5f5484c4).
- To clean up: 12 old step 2 cases are in `algs.json` but no longer on the page (s2-lying-*, s2-p1-lying-*, s2-p1-flat-yellow-*, s2-unblock-flat/flip/turn-*). The test ignores them.

## Step 2 as one list (the reader goes down the pictures from Picture 1)

`python3 tools/bandaged-5x5/step2_list_search.py stuck 5000 <seed>` and `test "<page order>" 5000 1` on `main` a76f0ab, cases version 8b73662b (74 algs). Real scrambles, step 1 done by the beginner guide; the reader plays the first picture that matches with its outlines clear, then looks again from Picture 1.

| 5000 cubes | Finished | Loop | Stuck |
|---|---|---|---|
| Seeds 1, 2, 3, 4, 5 | **5000 each (25000)** | 0 | 0 |
| Seed 1, 2 reader choices each (10000 tries) | **10000** | 0 | 0 |

Before (8cecee7c): 3 loops in 15000 cubes, all Picture 10 swapping two tiles back and forth; fixed in a40f1d3 (Picture 10 only when no tile stands right under the empty place). Mean 6.1 pictures played per cube.

## Earlier results (model level)

The numbers below are older. They let `model.py`'s own search functions do step 2 (`step2_phase1`, `step2_phase2`) and let any case play anywhere in 5c and 5d. They show what the model can do, **not** what a reader with the page can do. Keep them as a baseline for turn counts.

## How the tests work

- `guides/bandaged-5x5/algs.py`: `algs.json` lists every case on the page with an id and a secret id (a hash of step, id and moves); the page carries `data-alg="id:secret"`. `python3 algs.py` before each push that adds or changes a sequence.
- `guides/bandaged-5x5/solve_test.py`: follows the page on random cubes. Steps 1 and 3: the 3x3 beginner solver with two-layer turns; 2, 4, 5a, 5b: `model.py`'s page-rule functions; 5c and 5d: any of the page's cases (from `algs.json`), in any hold, each one bringing the step closer. Every turn is checked against the long tiles.
- A real scramble = `solve_test.make("full", seed, i)` (120 random turns the tiles allow). Seeds 1 to 4, cubes 0 to 999.
- GitHub Action `.github/workflows/bandaged-5x5.yml`: on each push to the folder, `algs.py check`, `model.py`, 10 + 100 cubes; every night 1000 + 5000.

## Whole guide, end to end

`python3 tools/bandaged-5x5/archive/watcher/whole_guide_real.py <folder> 1000 1`, step 2 from the step 2 design (branch `claude/affectionate-albattani-0ddiwh`, commit 0cbde14: `step2_phase1` + `step2_phase2`):

**1000 of 1000 real scrambles solved**, no turn blocked. Turns per cube 403 to 672, mean 530.

| Step | Mean turns | Share |
|---|---|---|
| 1 yellow layer | 55 | 10% |
| 2 long tiles up | 24 | 5% |
| 3 finish the 3x3 | 117 | 22% |
| 4 long tiles home | 17 | 3% |
| 5a yellow centres | 48 | 9% |
| 5b side edges | 27 | 5% |
| 5c white edges (with parity) | 69 | 13% |
| 5d last centres | 171 | 32% |

**5d is a third of the solve.** It fixes one centre at a time (8 moves each) with 5 cases of one shape, the white top as the store. A different approach to the centres (fewer, longer cases; or solving centres earlier, e.g. with 5a) is the biggest place to save turns. Steps 3 (beginner 3x3, two-layer) and 5c are next.

Note on 5c and 5d: the test lets any page case be used in any hold if it makes progress, so the turn counts are close to, but not exactly, a reader following the page's recipe step by step.

## With the page as it is on `main` now

Since commit c89abdc both step 2 phases are on the page, and `solve_test.py` follows them (`step2_phase1`, `step2_phase2`, every turn replayed). `python3 guides/bandaged-5x5/solve_test.py 10 100` (cases version 8f9760af):

- Real scrambles: **110 of 110 solved** end to end, 439 to 672 turns, mean 531.
- Cubes with all 8 edge-half tiles already up: 110 of 110 solved, mean 481 turns.

Before c89abdc (cases version b383b9e9) real scrambles stopped at step 2: 0 of 1000 got past it.

## Step 2 design (phases 1 and 2), branch `claude/affectionate-albattani-0ddiwh`

`python3 tools/bandaged-5x5/step2_phase1_real.py <folder> 1000 <seed>` and `python3 tools/bandaged-5x5/step2_verify_real.py <folder> 1 2 3 4` (replays every turn with the tile check, then checks all 8 tiles up and yellow whole):

- Tiles down after step 1 (seed 1): 2: 1, 3: 30, 4: 151, 5: 352, 6: 334, 7: 112, 8: 20.
- Phase 1: 83 of 1000 stuck at first (commit 992a7ff), 2 after the two-layer unblocks (c42fc4e), **0 of 4000** after the last fallback (f13c1fe). About 6 turns, at most 31. Left for phase 2: mostly 3 or 4 empty places.
- Phase 1 + 2 (c6201b0): **4000 of 4000** all tiles up. 4 to 48 turns, mean 24.

Which moves real cubes use (`python3 tools/bandaged-5x5/step2_family_counts.py <folder> 1 2 3 4`, commit d9be7f8, 4000 cubes; number of cubes using each at least once):

| Phase 1 | cubes | Phase 2 | cubes |
|---|---|---|---|
| easy standing | 2853 | one-tile flat | 2522 |
| easy flat | 2266 | lying | 2370 |
| easy flat-yellow | 466 | one-tile standing | 2314 |
| unblock layer Dw back | 442 | wide | 1834 |
| lying | 393 | easy standing | 68 |
| wide | 333 | easy flat | 57 |
| unblock D | 314 | unblock layer Dw back | 21 |
| one-tile flat | 24 | | |
| wide around 3 | 4 | | |

- "Wide around 3" (the last fallback) is used by 4 cubes in 4000; "wide" is needed in almost half the cubes (phase 2).
- Open point: when stuck, phase 1 searches up to 3 unblock moves in a row among 30, then 216 two-layer ones, then 3240. The model always finds one, but a reader can't search like that: before it goes on the page, the unblock part needs to become a few cases a reader can see.

## Not yet tried on Boaz's cube

5a, 5c, 5c parity, 5d, the step 2 design. See `SEQUENCES.md`.
