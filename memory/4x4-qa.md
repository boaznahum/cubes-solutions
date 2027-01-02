Saved 2027-01-02 20:36 UTC, commit 98ff4070

# 4x4 QA, memory (2027-01-02)

- Lead by `tools/4x4/PLAN.md`. Talk orange-red-189 (I am qa). App: session_01YRgLpcg4tCYRVscprpvgME. Manager: only `tools/manager/wake.sh add 4x4-qa`. The worker pushes to main, not I.
- **Guide #343 to #349:** approved, live; the Guide session is closed. A change to the guide needs a new one: ask the manager.
- **Engine #350:** approved, on main and live (71945b22).
- **#351 part a: 4a8771b5 approved** (qa:26); the App pushes it to main and tells me the commit. Next: look at the live app, tell the manager, then test part b. Asked too: screen.cjs must wait until the cube stands still (failed once under load).
- Then part b (free play, inner layers, apps/PLAY-MODE.md), c (colours by hand, never refuse because of A or B), d (the other app rows of CAPABILITIES.md).
- **#352 photos:** waits for six photos of Boaz's mixed 4x4 (asked through the manager). **#353 video:** after the app; ask the manager before opening a session. **#354:** links between guide, app, videos.
- Boaz reads all Hebrew before any voice; the number of characters goes to the manager before a paid voice.
- Nobody has tried the method on a real 4x4 yet, nor the app on a real phone.
- My tests, `tools/4x4/`: `qa_model.py [ROOT]`, `qa_look.cjs`, `qa_print.cjs`, `qa_engine.py [ROOT] [COUNT] [SEED]`, `qa_app.cjs OUT [ROOT] [COUNT]`, `qa_mix.py "MOVES"`, `qa_solved.cjs OUT [ROOT]`. Commits of others: a detached worktree in the scratch folder.
