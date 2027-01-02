Saved 2027-01-02 19:05 UTC, commit 8a626f16c

Redi Barrel app, 2027-01-02, evening.
- LIVE: app 1.1 and the new guide (33462d2e).
- 1.2 (0bd8b1c0: "barrel" everywhere, switch for the hidden sides #334) APPROVED by qa:45. The push to main was DENIED by auto mode; Boaz is asked. Ready on top of main in the worktree /tmp/claude-0/s/106699073221/scratchpad/main: fetch, merge origin/main, git push origin HEAD:main. Then compare the live files, open one other app, ring the QA, remove the worktree.
- 1.3, the voice: on claude/role-redi-barrel-app. 292 clips (146 sentences), 16,919 of 60,000 characters. Boaz: "meanwhile make the voice give me links here": samples and a page with all sentences are in the chat (tools/redi-barrel/voice_page.py); he listens. A sentence he dislikes: README of the app, "The voice". All tests good, reported to the QA as 8a626f16 (after qa:46, three missing clips); wait for its answer and for Boaz's ear. He wants to look at the app too.
- Boaz decided: the back stays "seen through the barrel"; things of the implementation I decide myself, don't ask.
- Published ready barrels c01 to c12 keep their barrels for ever; build/bank.mjs makes only missing ones.
- Edges settle: an edge takes the shape of its place, two of a colour are identical.
- Missing: photos (#330, waits for Boaz's), free play. Not tried on a real phone.
- Preview: https://boaznahum.github.io/cubes-solutions/preview/redi-barrel-app/ (1.1; tools/app-preview.sh): delete it after Boaz has seen the live app, when the QA says so.
- The nine bad shared tests in all.py are old and infra's; the QA told them.
- Looks: node tools/redi-barrel/app_look.cjs DIR [he] [320x568]. Tests: python3 apps/redi-barrel/test/qa.py, about 5 minutes, in the background.
