# Star Square-1: handoff to a new session

Written 2026-12-06 at Boaz's request. He wants to start over in a new session.

- **Old session:** https://claude.ai/code/session_01YRgLpaNhoB17595JVkd5yD
- **Repository:** `boaznahum/cubes-solutions`. Every commit is on **`main`** (the site is published from `main`). Nothing is left unpushed.

## Start here

1. Read `CLAUDE.md` and `README.md` in the repository root, then `guides/star-square-1/README.md`, then this file.
2. Run `python3 guides/star-square-1/model.py` (all checks must pass). Run `python3 figures.py` from the folder to redraw the pictures.
3. Ask Boaz what "start over" means before changing anything: the whole page, one section, or only the way of working.

## How Boaz wants the work done

- Short replies, lead with the answer, plain words, no over-claiming. Say what the model checks and what is only read from a photo.
- He reads the page as a learner. A picture must show the case the reader will meet. Example: the Step 2 map used to start from a solved puzzle, so `/ F /` looked like it made things worse. He asked for "before = the bad state, after = the desired state" (fixed in commit 16b5515).
- Ask before drawing new pictures.
- Commit and push to `main` (and the session branch). Keep the README current.

## State of the page

Live: https://boaznahum.github.io/cubes-solutions/guides/star-square-1/

- Done: how to hold it, notation, check, Step 1 (shape), Step 2 (colours), Step 3 (order), Step 4 (last swaps and parity), tips.
- Every step list has a picture drawn from `model.py` states.
- Not checked on the real puzzle: the assumptions in the README (60° clicks, 6 pieces per layer, how the centre disc behaves).

## Ideas for more pictures (ask Boaz first)

1. Step 4: the centre disc "split" after an odd number of `/`, and the one `/` that fixes it.
2. Tips: a practice strip showing `A F' A F` done three times returns to solved.
3. Step 1's 30° shape-restoring stays without a picture unless the puzzle turns out to have 30° steps.

## Working notes

- `github.io` may be blocked by the session's network. Then screenshot the page with Playwright from `file://` (light and dark, 390 and 820 px; check every `img` has `naturalWidth > 0` and there's no horizontal scroll). After pushing, confirm the "pages build and deployment" run with `gh api repos/boaznahum/cubes-solutions/actions/runs`.
- If the push to `main` is rejected, another session pushed first (Polaris Cube work runs in parallel). Fetch and rebase, re-run `model.py`, push again.
