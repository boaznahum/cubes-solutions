Saved 2027-01-02 20:22 UTC, commit cd18ac5a

# 4x4 QA, memory (2027-01-02)

- Lead by `tools/4x4/PLAN.md`. Talk orange-red-189 (I am qa). App: session_01YRgLpcg4tCYRVscprpvgME. Manager: only `tools/manager/wake.sh add 4x4-qa`. The worker pushes to main, not I.
- **Guide #343 to #349:** approved, live; the Guide session is closed. A change to the guide needs a new one: ask the manager.
- **Engine #350:** approved, on main and live (71945b22).
- **#351 part a, 3ee58410 on claude/role-4x4-app:** not approved. Sent qa:25: 1 scramble moves cut off at the right edge (must); 2 yellow centre grey in special case A and yellow cross; 3 Auto box over the bottom face; "?" help speaks of a voice that isn't there. Next: the App sends a new commit; test these, the app's `qa.py` and `test/screen.cjs`, then approve the exact commit for main.
- Then part b (free play, inner layers, apps/PLAY-MODE.md), c (colours by hand, never refuse because of A or B), d (the other app rows of CAPABILITIES.md).
- **#352 photos:** waits for six photos of Boaz's mixed 4x4 (asked through the manager). **#353 video:** after the app; ask the manager before opening a session. **#354:** links between guide, app, videos.
- Boaz reads all Hebrew before any voice; the number of characters goes to the manager before a paid voice.
- Nobody has tried the method on a real 4x4 yet, nor the app on a real phone.
- My tests, `tools/4x4/`: `qa_model.py [ROOT]`, `qa_look.cjs`, `qa_print.cjs`, `qa_engine.py [ROOT] [COUNT] [SEED]`, `qa_app.cjs OUT [ROOT] [COUNT]`, `qa_mix.py "MOVES"`. Commits of others: a detached worktree in the scratch folder.
