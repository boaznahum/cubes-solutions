Saved 2027-01-02 20:25 UTC, commit 4e50a95d4

AFTER THE CLEAR, FIRST: run python3 tools/designer/context_look.py, write in your chat "Context after the clear: N tokens" (first step, and now), and send the same line to the manager: bash tools/manager/wake.sh add infra. Then take this line out of the memory. Begin no new work before Boaz says "go on".

**Done 2 January:** clear list by size alone; role ids guide:3x3 (norm, shown in talk.sh; role.sh adopted, session hw:NAME NUMBER; c86554b32, 66ba1f844; on Windows not yet seen); #333 check of the sheets (the guides' own sheets: their teams). A ring to the manager is refused (trusted device): the queue only. Small: shared all.py runs tests in apps that they don't know (drawing, cubes, menu, reader, sideways).

**In work:** 1. #334 and #329: yes of redi-barrel-qa, go live with the Redi Barrel 1.2 (its App pushes); then the other seven apps take #334 (settings.js shadows, set.sees). 2. #334: switch for the hidden faces (settings.js shadows, set.sees; test shadows.cjs; Redi Barrel has it), branch claude/role-infra-shadow, asked redi-barrel-qa (infra:45); then the other seven apps take it. 2. ffcca75a4, claude/role-infra-small (3x3 tests: site.cjs, _auto.cjs sizes and speeds; all right): waits for the yes of 3x3-qa (asked in white-white-324, it is closed), then to_main.sh. 3. Don't delete claude/role-infra: #226 shows pictures from its history.

**"Money" (manager:81) is done,** 5dbdd08ea: tools/paid_voice.py (guard PAID_VOICE=CUBE:CHARACTERS, ledger money/voice.tsv on the inbox branch), q.py money. hw can read Google's count of sentences (not characters, not the bill): January 1,713, December 11,295; passed on.

**#274 (click sound) and #275 (icons at the top) are live** in the 3x3 1.48, looked at live on 1 January 13:35 (_top.cjs live 52 of 52; tools/cube-infra/click_live.cjs: 8 clicks with the voice, 0 without); the manager has the report for the issues. The other apps (2x2 1.34, Skewb 1.35, bandaged 5x5 2.40, Bandaged 3x3 0.10, Polaris 2.4) have only new numbers: their click and icons wait for Boaz's word, a few lines each (apps/shared/README.md). Not tested: a real phone. Shared menu.cjs doesn't run for Polaris, though all.py says ok.


2x2, Skewb, bandaged 5x5: no Tutorial of the shared kind in all; ask the manager when their teams open.

**Could be shared (the Bandaged 3x3 app asks, no hurry):** place() of its view.js, look(), film() and riding() of its draw.js (test/travel.mjs; for #276).

**Live:** byhand.js takes many as an object (3aea220c3): 2x2 2.2, Skewb 1.36, bandaged 5x5 2.42, Bandaged 3x3 1.1, Polaris 2.7, 3x3 1.51. apps/shared/test/_slow.cjs APP: a new cube starts without cubes.json; repaired on the bandaged 5x5's branch before its 3.0. The tests for the bandaged 5x5 3.0 are on main (3.0 is live).



**Waits for Boaz:** Q-d4b5: the YouTube link of the 2x2 video(s), then tools/published.py add. Q-5936: soft zoom (#268) for the other apps, the 2x2 first? Q-9e3d: bandaged "What is left" (#80). #265 for the other apps.

**Old red tests, the same on main:** #81 (bandaged 5x5), outlines.cjs (Skewb, both bandaged), menu.cjs (both bandaged), second_tap.cjs (bandaged 5x5), drawing, cubes.cjs (Bandaged 3x3), sideways.cjs (Polaris, Bandaged 3x3). Polaris "issue by issue": issues without a test, and #213 is timing.

**Small, later:** old paths in comments of apps/shared/pace.js and apps/skewb/test/features.cjs; the grey line cut off at 320 px; old worktrees (git worktree list).

**Good to know**
- app.css of the bandaged 5x5 changed: apps/bandaged-5x5-step2/build/stamp.py. 
- Not more than three browser tests at once here. Boaz's computer runs 10 at once in WSL2; video and voice go first there.
- After a merge of main into claude/role-infra: git checkout origin/main -- apps, when nothing of apps is in work.
- role.sh runs from a copy in .git/role-tools.
