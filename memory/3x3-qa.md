Saved 2027-01-01 02:32 UTC, commit dd8fa907d

**3x3 QA, shutting down on the manager's order (Boaz 2027-01-01: "Kill all cubes ... commit remembered and push").** Order sent to the app (session_01YRgLpcrL1yDjfq5XQB2v8m) with priority now; waiting for its "ready", then: check its branch against main, read its last message, archive and free it (role.sh free 3x3-app), role.sh down, tell manager (wake.sh add 3x3-qa --now).

**Live:** 3x3 app 1.41, checked. **Not approved:** 3x3 app 1.42 = 8df9b8f41 on claude/role-3x3-app (#257 #260 #265, infra files of 847ed6d9). qa.py --photos stopped early: 6 ok, 1 WRONG "common page" (not looked into). Next time: run qa.py whole, comments.cjs 257 260 265, look at the Moves page and arrows, then yes/no to app.
**Photo sets** for --photos were only in my scratchpad: fetch again from Drive as test/qa.py and photo_sets.cjs describe.
**Also:** a Video session, when open: #216, #264.
