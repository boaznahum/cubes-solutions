Saved 2027-01-02 16:54 UTC, commit cc4f7864

Redi Barrel app, 2027-01-02, evening. Work order: the QA's blue-white-657:qa:37 (app follows the new guide).
- DONE: app 1.1, commit cc4f7864 on claude/role-redi-barrel-app (holds main and the guide branch). Waits for the QA's test.
- After "approved": guide and app go live in ONE push, exactly that commit, git push origin HEAD:main, never forced; look at the live page; python3 test/qa.py live; status to the manager by wake.sh add.
- Published ready barrels c01 to c10 keep their barrels for ever (links); c11, c12 are new. build/bank.mjs makes only missing ones.
- Edges settle: an edge takes the shape of its place, the two of a colour are identical (src/barrel.js settled, src/draw.js melt).
- Voice: no paid voice before the QA's yes to the words (then PAID_VOICE=redi-barrel:60000). SPEAKS=false.
- Missing: voice, photos (#330, waits for Boaz's), free play. Not tried on a real phone.
- The app is already in the lists of the site, "under construction". The older note "put back the list entries" is done with.
- Looks: node tools/redi-barrel/app_look.cjs DIR [he] [320x568]. Tests: python3 apps/redi-barrel/test/qa.py, about 5 minutes, in the background.
