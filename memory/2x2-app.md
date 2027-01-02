Saved 2027-01-02 00:18 UTC, commit 231a5bab3

# Memory of 2x2-app (2027-01-01)

## In work: version 2.0, tools/2x2/PLAN.md, App lines 1 to 12 (order of the QA: blue-blue-773:qa:212)
Night order: finish today, don't stop for questions, decide by the files and write the choice in the plan. No push to main until all lines are built; then the QA gets the commit, tests once, I push once, version 2.0.
- All lines 1-12 built, version 2.0, on `claude/role-2x2-app` (75f247040 and the commit after it, which only removes six pictures). Choices are in the plan. Infra's shared `_settings.cjs`/`_top.cjs` are in use, with our line in EXPLAINS.
- Now: the whole `test/qa.py` runs on the snapshot (scratchpad `base`, result in `qa.txt`). Then tell the QA the commit, `talk.sh send blue-blue-773 app qa`; after its yes for exactly that commit: `git push origin HEAD:main`, look at the live page.
- At the end: remove the worktree `base`.

## How to test
- `export NODE_PATH=$(npm root -g)`; `cd apps/2x2`; everything: `python3 test/qa.py`. Change no file while page tests run: use a worktree (mine: scratchpad `base`, remove it at the end).
- `test/browser.cjs` part 3 needs 290 s; `auto.cjs` has not run since the changes.
- `ONLY=...` goes before `timeout` or through `env`.

## Learned
- `apps/shared/` belongs to infra: use it, don't change it.
- A tap on Next cuts the zoom and the outline fade short (`soon()`), or `next_twice` is red.
