# Star Square-1: who owns it, and where the work stopped

**Owner (Boaz, 2026-12-17):** session https://claude.ai/code/session_01YRgLpaNhoB17595JVkd5yD. Other sessions: don't change this guide; shared changes across all guides (layout, rules) are fine.

History: this session wrote the guide up to 2026-12-06. "Google indexing check" (session_01YRgLpYF2sWSRg8grh89oWU, now archived) did the Dec 11–12 rework: Print and Contents, beginner Step 3 with A only, Advanced section, animations, cheat sheet, H notation. "Void tutorial continuation" made phone-layout changes on Dec 16. Everything is on `main`.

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

Live: https://boaznahum.github.io/cubes-solutions/guides/star-square-1/ (and `cheat-sheet.html`)

- Sections: check, hold and notation, Step 1 (line up the slice), Step 2 (colours), Step 3 (order, beginner way with A only, 3a front and 3b back), Step 4 (parity and disc), Advanced (3-cycles), tips.
- Every step opens with a Goal line. Pictures and animations are drawn from `model.py` states.
- Not checked on the real puzzle: the assumptions in the README (60° clicks, 6 pieces per layer, how the centre disc behaves).
- What's next: Boaz's list and Claude's agreed suggestions under "Planned changes" in `README.md`. Ask Boaz which to do; don't start one on your own.

## Working notes

- `github.io` may be blocked by the session's network. Then screenshot the page with Playwright from `file://` (light and dark, 390 and 820 px; check every `img` has `naturalWidth > 0` and there's no horizontal scroll). After pushing, confirm the "pages build and deployment" run with `gh api repos/boaznahum/cubes-solutions/actions/runs`.
- If the push to `main` is rejected, another session pushed first (Polaris Cube work runs in parallel). Fetch and rebase, re-run `model.py`, push again.
