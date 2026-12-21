# Bandaged 5x5: test results (watcher session)

Results of the "Bandaged cube the watcher" session, 2026-12-21. Every number is from a script in this repository; rerun it to check. Use these numbers as the **baseline** when you try a different approach to a step: run the same script, same seeds, and compare.

## Strict test (the page's algs only): latest

`python3 guides/bandaged-5x5/solve_test.py 1000 --seed 1|2 --no-cache` on `main` c2ff53d, cases version 692cbf2a (68 algs). Rules (`ALG-RULES.md`): only algs that are on the page with a current stamp **and** in `algs.json` with conditions; each one played only in a hold and set-up where its `check` holds (in step 3, which the beginner solver plays, too); every move verified as hold + set-up + alg; no model search. Step 1 is the linked 3x3 beginner guide (Boaz, 2026-12-21). A cube no page alg can move on is **stuck** (a gap in the guide).

| Cubes | Solved | Stuck | Blocked turn (FAIL) | Turns (mean) |
|---|---|---|---|---|
| Real scrambles, seed 1 | **1000** | 0 | 0 | 361-605 (490) |
| Real scrambles, seed 2 | **1000** | 0 | 0 | 366-601 (490) |
| Real scrambles, 5000, seed 1 | **4999** | 1 (step 2: `full:1:1948`) | 0 | 311-617 (491) |
| All 8 tiles up, seed 1 | 1000 | 0 | 0 | 284-605 (448) |
| All 8 tiles up, 5000, seed 1 | 5000 | 0 | 0 | 276-631 (449) |
| All 8 tiles up, seed 2 | 1000 | 0 | 0 | 282-587 (452) |

How step 2 got there (seed 1, real scrambles): 0 of 1000 before c89abdc; 513 with the page's phase 1 and 2 cases (e36b3a00); 984 with the blocked-turn and flat-on-yellow cases (a370c04, 62ce6de9); 1000 with the last 16 freed (c2ff53d). Steps 3 to 5: 13 cubes stuck in 5c fixed in 9502c635; step 3's middle-layer fallback added in 856e56a8.

## Step 2 as one list (the reader goes down the pictures from Picture 1)

`python3 tools/bandaged-5x5/step2_list_search.py stuck 5000 <seed>` and `test "<page order>" 5000 1` on `main` b36e78a, cases version 8cecee7c (74 algs). Real scrambles, step 1 done by the beginner guide; the reader plays the first picture that matches with its outlines clear, then looks again from Picture 1.

| 5000 cubes | Finished | Loop | Stuck |
|---|---|---|---|
| Seed 1 | 4998 | 2 (`1:899`, `1:1689`) | 0 |
| Seed 2 | **5000** | 0 | 0 |
| Seed 3 | 4999 | 1 (`3:2987`) | 0 |
| Seed 1, 2 reader choices each (10000 tries) | 9997 | 3 (cubes 899, 1689) | 0 |

All 3 loops are one group: 4 tiles down (1 flat, 3 standing); the pictures that match (s2-flat-L, s2-full-standing-L/R, s2-standing-L/R, s2-unblock-stand-L/R) are blocked, and no other step 2 alg is free there.

## Earlier results (model level)

The numbers below are older. They let `model.py`'s own search functions do step 2 (`step2_phase1`, `step2_phase2`) and let any case play anywhere in 5c and 5d. They show what the model can do, **not** what a reader with the page can do. Keep them as a baseline for turn counts.

## How the tests work

- `guides/bandaged-5x5/algs.py`: `algs.json` lists every case on the page with an id and a secret id (a hash of step, id and moves); the page carries `data-alg="id:secret"`. `python3 algs.py` before each push that adds or changes a sequence.
- `guides/bandaged-5x5/solve_test.py`: follows the page on random cubes. Steps 1 and 3: the 3x3 beginner solver with two-layer turns; 2, 4, 5a, 5b: `model.py`'s page-rule functions; 5c and 5d: any of the page's cases (from `algs.json`), in any hold, each one bringing the step closer. Every turn is checked against the long tiles.
- A real scramble = `solve_test.make("full", seed, i)` (120 random turns the tiles allow). Seeds 1 to 4, cubes 0 to 999.
- GitHub Action `.github/workflows/bandaged-5x5.yml`: on each push to the folder, `algs.py check`, `model.py`, 10 + 100 cubes; every night 1000 + 5000.

## Whole guide, end to end

`python3 tools/bandaged-5x5/whole_guide_real.py <folder> 1000 1`, step 2 from the step 2 design (branch `claude/affectionate-albattani-0ddiwh`, commit 0cbde14: `step2_phase1` + `step2_phase2`):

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
