Saved 2027-01-02 02:28 UTC, commit 984e4d8d7

- **In work:** the night order of Boaz (2 January 2027): plan `tools/bandaged-5x5/PLAN.md`, lines 1-14 are mine, version 3.0. The QA's order: message orange-orange-704:bandaged-qa:186. Finish without asking; choose by the files and write in the plan what was chosen. No push to main before the QA's yes for exactly that commit: tell it the commit, it runs the one full test, then one push.
- **All lines 1 to 14 are built,** version 3.0, on the branch `claude/role-bandaged-app` (984e4d8d7 and later); what I chose stands in PLAN.md. I ran `test/qa.py --here` on a clean copy; repair what is red, then tell the QA the final commit.
- **After its yes for exactly that commit:** `git push origin HEAD:main`, look at the live page, `tools/bandaged-5x5/site_same.py`, tell the QA that the links `step=2.n` are live (the guide adds three).
- **Shared tests are infra's:** the proposal for `_settings.cjs` is in message orange-orange-704:bandaged-app:106. `outlines.cjs` may be faster with a quicker page clock; not proposed yet.
- **Boaz said no** to Back at the top in "Choose a cube" (#204).
- **Waits for Boaz, `live-check`:** #188, #196, #202, #204, #168, #158, #139 and older ones.
- **Tests, in the background:** `bash tools/bandaged-5x5/app_tests.sh OUTDIR [ISSUE ...]` on a clean worktree. `NODE_PATH=$(npm root -g)`.
- **Voice clips:** made in the cloud, the key is a network secret. Too fast: `CLIP_SPEED=0.88` to `0.96`.
- **Push:** read the talk right before it; fetch, merge; `git push origin HEAD:main`; then `tools/bandaged-5x5/site_same.py`. Branch push refused as non-fast-forward: the clone is shallow; clone again with `--filter=blob:none`, never forced.
- **Only in my container:** nothing.
