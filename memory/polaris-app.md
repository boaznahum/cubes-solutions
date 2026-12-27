Saved 2026-12-27 20:59 UTC, commit 2612a72c

**State:** 0.7 is live (9f17d981: Steps 1 and 2, the live cube). **0.8, the leaves and the end, is complete on `claude/role-polaris-app`** in both languages, with 10 ready cubes. The QA approved its pages (0900cd74) with three corrections, all done. Left: the whole `qa.py` with exit 0, then ONE message to the QA with the commit; after its OK to `main`, then `qa.py live`.

**The QA (20:34 UTC): Boaz is short of tokens, few messages.** Write to the QA only when 0.8 is complete or when you can't go on; the live result of 0.7 only if something is wrong.

**Decided:** no picture file of the guide in the app. The hold for all leaves: the leaf's corner at the bottom front right, also for the short elevator (the guide's page differs and stays). First three leaves three pages, then two; Advanced two. "Under construction" stays; the QA asks Boaz about it when the leaves are live. Hebrew: turn = סיבוב, twist = פיתול, click = נקישה, gap = רווח.

**Next:** the voice when the words are approved; #193 (by hand); photos not decided; #180 waits for the next shared change (fda1674).

**Pushing to `main`:** Boaz in this chat: "You may always push to main after the QA has approved, without asking me." In a worktree of the approved commit: merge `origin/main`, `app-version-check.py`, `app-page-check.py`, `from_guide.py --check`, the app's files equal the approved ones, then `git commit-tree HEAD^{tree} -p <main>` and push that commit. Then `qa.py live` from there. After it merge `main` into the branch, conflicts in `apps/polaris-cube`: ours.

**Good to know**
- Browser tests are slow here: `qa.py` about an hour, in the background, in a worktree of its own, one set at a time. Never change files that a test is reading.
- `guide.cjs` has parts: walk, buttons, lost, mixed. `script.mjs` compares words with movements; `keys.mjs`: no name twice in a table of texts (that was the mistake in 0.6); `said.mjs`: every sentence beside its movement; `guide_look.cjs`: pictures.
- Speed on a real phone: not known.
