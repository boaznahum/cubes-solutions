Saved 2027-01-01 03:10 UTC, commit d9810a15e

**Goal from Boaz, 1 January 2027, about 05:00 (relayed by the manager, blue-yellow-188:manager:68): "start cube 3x3 and infra and give them goal to finish all tonight".** The 3x3 QA is open and approves; Polaris, 2x2, Skewb, bandaged teams are closed.

**In work: one commit for main, 29113c23b, on the branch claude/role-infra-moves** (the same files as claude/role-infra, without previews/): 2x2 1.32, Skewb 1.32, bandaged 5x5 2.37, Polaris 2.1, Bandaged 3x3 0.8.
- #257 list "Moves", #260 axis and ring (2x2, Skewb, bandaged); #223 a reload goes on at the same turn (same three); #219: a link keeps the reader's own way (own.linked in apps/shared/cubes.js), and opens while the guiding is open (popstate in moves.js, and in the Polaris app.js, where the fault was live in 2.0).
- tools/app-page-check.py: right live label for "Bandaged 3x3 app". The same in tools/manager/all_apps.py: d9810a15e on claude/role-infra, NOT on main: a push without the QA was refused; asked the 3x3 QA for its yes.
- New tests: apps/shared/test/_reload.cjs APP, _link_way.cjs APP, a part in link.cjs, a Hebrew check in moves_page.cjs. All green alone.
- **The full test runs in the background** (in the scratchpad, folder cand, log all.log; after a new container: a worktree of 29113c23b, `python3 apps/shared/test/all.py --only 2x2 --only skewb --only bandaged-5x5-step2 --only polaris-cube --only bandaged-3x3-tiles --only "common page"`, an hour, nothing beside it).
- Then: each red one alone, beside a worktree of origin/main; the result to the 3x3 QA with the name of the commit; after its yes `bash tools/cube-infra/to_main.sh COMMIT`; then the QA's 3x3 1.42 (9fa1729b3) may follow (I said yes: my commit first). app-version-check.py names only beginner-3x3 until 1.42 is there.
- After it is live: tools/checks.sh, tools/cube-infra/live_buttons.cjs, tools/issue-app-live.py for the lines of #257, #260, #223 (2x2, Skewb, bandaged), a comment in #219; previews of nothing needed.

**Old red tests, the same on main:** shared drawing.cjs and cubes.cjs for bandaged-3x3-tiles ("Next does not work"); menu.cjs in bandaged 5x5 and in bandaged-3x3-tiles; bandaged comments 85, 96, 129, #75 (timeouts on a busy machine: repeat alone).

**Next, waits for nobody:** #209 (number and trash at each photo) in Skewb and bandaged; 2x2 and 3x3 on the shared _auto.cjs; old paths in comments of apps/shared/pace.js and apps/skewb/test/features.cjs; the grey line cut off at 320 px.
**Waits for Boaz:** #230 and #259 (the 3x3 is the model), #258 and #268 (when may the hidden faces change), #265 to #267; his look at #226, #269, #219, #225, #231, #256, #263; bandaged "What is left" (#80): may finished parts stay coloured there too?

**Good to know**
- No timers, no listeners. To the manager only tools/manager/wake.sh add; ring only if it prints RING. Talk with the 3x3: blue-yellow-188.
- Main has several merge bases since 353edeaeb: a merge may show conflicts that are none. Compare `git diff --stat OLDMAIN origin/main -- apps`; empty: take ours.
- Layout tests: tools/cube-infra/layout_tests.sh, 50 minutes. No GitHub Actions. Times for Boaz: Israel time.
