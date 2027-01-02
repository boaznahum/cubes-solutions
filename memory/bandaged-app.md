Saved 2027-01-02 03:52 UTC, commit 6b1713a21

- **In work:** the night order of Boaz (2 January 2027): plan `tools/bandaged-5x5/PLAN.md`, lines 1-14 are mine, version 3.0. The QA's order: message orange-orange-704:bandaged-qa:186. Finish without asking; choose by the files and write in the plan what was chosen. No push to main before the QA's yes for exactly that commit: tell it the commit, it runs the one full test, then one push.
- **All lines 1 to 14 are built and handed over:** version 3.0, commit 526599566 on the branch; the QA has the report (my last message in orange-orange-704) and runs the full test. Repair what it finds, then a new commit to it.
- **After its yes for exactly that commit:** `git push origin HEAD:main`, look at the live page, `tools/bandaged-5x5/site_same.py`, tell the QA that the links `step=2.n` are live (the guide adds three).
- **Shared tests are infra's:** the requests (_auto.cjs, menu.cjs, outlines.cjs) are in that report.
- **Boaz said no** to Back at the top in "Choose a cube" (#204).
- **Waits for Boaz, `live-check`:** #188, #196, #202, #204, #168, #158, #139 and older ones.
- **Tests, in the background:** `bash tools/bandaged-5x5/app_tests.sh OUTDIR [ISSUE ...]` on a clean worktree. `NODE_PATH=$(npm root -g)`.
- **Voice clips:** made in the cloud, the key is a network secret. Too fast: `CLIP_SPEED=0.88` to `0.96`.
- **Push:** read the talk right before it; fetch, merge; `git push origin HEAD:main`; then `tools/bandaged-5x5/site_same.py`. Branch push refused as non-fast-forward: the clone is shallow; clone again with `--filter=blob:none`, never forced.
- **Only in my container:** nothing.
