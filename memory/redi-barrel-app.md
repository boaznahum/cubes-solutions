Saved 2027-01-02 18:17 UTC, commit 4c5620b04

Redi Barrel app, 2027-01-02, evening. Work order: the QA's blue-white-657:qa:37 (app follows the new guide).
- DONE: app 1.1, commit e989594e on claude/role-redi-barrel-app (holds main and the guide branch). Waits for the QA's test.
- After "approved": guide and app go live in ONE push, exactly that commit, git push origin HEAD:main, never forced; look at the live page; python3 test/qa.py live; status to the manager by wake.sh add.
- Published ready barrels c01 to c10 keep their barrels for ever (links); c11, c12 are new. build/bank.mjs makes only missing ones.
- Edges settle: an edge takes the shape of its place, the two of a colour are identical (src/barrel.js settled, src/draw.js melt).
- Voice: no paid voice before the QA's yes to the words (then PAID_VOICE=redi-barrel:60000). SPEAKS=false.
- Missing: voice, photos (#330, waits for Boaz's), free play. Not tried on a real phone.
- The app is already in the lists of the site, "under construction". The older note "put back the list entries" is done with.
- Looks: node tools/redi-barrel/app_look.cjs DIR [he] [320x568]. Tests: python3 apps/redi-barrel/test/qa.py, about 5 minutes, in the background.
- After e989594e, the commit that the QA tests, the branch has one more: only the tool tools/redi-barrel/app_pages.mjs. To main goes the commit that the QA names.
- Boaz asked for a preview: https://boaznahum.github.io/cubes-solutions/preview/redi-barrel-app/ (on main, made by tools/app-preview.sh, no page links to it). When the app is live: delete preview/redi-barrel-app. His comments on it: wait for them.
- qa:39 APPROVED guide and app. 33462d2e holds its two small points, all tests good. The push to main was DENIED by auto mode; asked Boaz in chat. After his yes: git push origin HEAD:main (one push, flags stay), python3 test/qa.py live, commit to the QA, status to the manager. Then 1.2: infra's 'barrel' (721396eb6). No paid voice yet. Previews stay until Boaz has seen the live ones.
- LIVE 2027-01-02: 33462d2e on main after Boaz's yes; qa.py live all right; QA and manager told. Next: Boaz's comments; 1.2 (infra's 'barrel', 721396eb6) when the QA says so; then delete both previews after he has seen the live pages.
- 1.2 (qa:42): infra's 721396eb merged, 2df0f807 on my branch, not on main. 'barrel' everywhere (new test/word.cjs). Shared tests of all apps running: /tmp/claude-0/s/106699073221/scratchpad/shared.log. Then: report the commit to the QA, before main. To tell it: the help speaks of a voice ('Voice: on or off', 'the voice is still speaking') though the app has none; #329's label live is wrong, the manager is told.
- 1.2 is now 2be8858e on origin/claude/role-redi-barrel-app (help without a voice: menu({voice: SPEAKS})). My checkout is one behind until the shared tests end: then git merge --ff-only origin/claude/role-redi-barrel-app, python3 test/qa.py, report to the QA. Five shared tests fail on main too, not ours (drawing.cjs 2x2x3, tiles, redi-barrel; cubes.cjs and menu.cjs tiles): tell the QA, for infra. 2x2x3 has no voice either: voice: false would fit it.
- Boaz: "No need to ask me, it is part of app implementation": decide such things myself. He thought that the back shadow is rotated: it is right, seen through the barrel; I asked him: keep, or as turned round? No answer yet. His wish of a settings switch for shadow faces (all-apps issue) is in the manager's queue.
- Boaz 2027-01-02: 'keep it seen through the barrel': the back view stays.
- 1.2 reported to the QA: 76b4a54c. Wait for its approval, then push to main (it touches all apps; auto mode may ask for Boaz's yes). #334 (switch for shadow faces) waits for infra.
- 1.2 is now 0bd8b1c0 with infra's switch for hidden sides (#334). qa.py runs: /tmp/claude-0/s/106699073221/scratchpad/qa5.log; then tell the QA the result (and infra: merged).
- qa:44 approved 76b4a54c (1.2 WITHOUT the switch). Not pushed: 0bd8b1c0 with the switch waits for its own approval, so that all apps get only one new number.
