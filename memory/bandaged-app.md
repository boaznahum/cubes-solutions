Saved 2027-01-02 05:40 UTC, commit 26d2270b3

- **In work:** nothing. The night order of 2 January (lines 1 to 14 of `tools/bandaged-5x5/PLAN.md`) is done: version 3.0 is live since 2027-01-02, 7d477109f, looked at on the site, told the QA.
- **Waits:** version 3.1 (#312, the line at 320 x 568, and the guide's Step 5 cross #278, app and guide in one push) is at the QA, the last commit on the branch. Push only after its yes AND after infra rings (its rolled.js must be on main first).
- **The new clips** were only measured, nobody listened.
- **Shared tests are infra's:** never copy or change them here.
- **Boaz said no** to Back at the top in "Choose a cube" (#204).
- **Waits for Boaz, `live-check`:** #188, #196, #202, #204, #168, #158, #139 and older ones.
- **Tests, in the background:** `bash tools/bandaged-5x5/app_tests.sh OUTDIR [ISSUE ...]` on a clean worktree. `NODE_PATH=$(npm root -g)`.
- **Voice clips:** made in the cloud, the key is a network secret. Too fast: `CLIP_SPEED=0.88` to `0.96`.
- **Push:** read the talk right before it; fetch, merge; `git push origin HEAD:main`; then `tools/bandaged-5x5/site_same.py`. Branch push refused as non-fast-forward: the clone is shallow; clone again with `--filter=blob:none`, never forced.
- **Only in my container:** nothing.
