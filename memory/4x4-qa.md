Saved 2027-01-02 20:43 UTC, commit 17135d34

# 4x4 QA, memory (2027-01-02)

- Lead by `tools/4x4/PLAN.md`. Talk orange-red-189 (I am qa). App: session_01YRgLpcg4tCYRVscprpvgME. Manager: only `tools/manager/wake.sh add 4x4-qa`. The worker pushes to main, not I.
- **Guide #343 to #349:** approved, live; the Guide session is closed. A change to the guide needs a new one: ask the manager.
- **Engine #350:** approved, on main and live (71945b22).
- **#351 part a: live** (ffbf03ff), checked byte for byte. The App puts it in both lists (link and flag "Under construction", qa:27). **Now: part c, colours by hand** (qa:28); then d. Free play waits for Boaz's word (#279), question Q-9207; ANSWERED goes to the manager, his words to the App.
- Part c: never refuse because of A or B; d: the other app rows of CAPABILITIES.md.
- **#352 photos:** waits for six photos of Boaz's mixed 4x4 (asked through the manager). **#353 video:** after the app; ask the manager before opening a session. **#354:** links between guide, app, videos.
- Boaz reads all Hebrew before any voice; the number of characters goes to the manager before a paid voice.
- Nobody has tried the method on a real 4x4 yet, nor the app on a real phone.
- My tests, `tools/4x4/`: `qa_model.py [ROOT]`, `qa_look.cjs`, `qa_print.cjs`, `qa_engine.py [ROOT] [COUNT] [SEED]`, `qa_app.cjs OUT [ROOT] [COUNT]`, `qa_mix.py "MOVES"`, `qa_solved.cjs OUT [ROOT]`. Commits of others: a detached worktree in the scratch folder.
