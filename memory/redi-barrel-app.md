Saved 2027-01-02 14:38 UTC, commit be917cc8f

Redi Barrel app, 2027-01-02. STOPPED by the manager's message (Boaz needs the guide first; app and video suspended). Nothing is lost: all is pushed on claude/role-redi-barrel-app at a7bd4d297.
- On main: lines 10, 11 (#326 #327). NOT on main, on purpose: lines 12, 13 (#328 #329), the whole app 1.0. The QA has not approved it, and the two app lists on that branch link to it, so a push would put it on the site. (dc0498b38, the first half of line 12, is approved; it is inside the branch.)
- State: 1.0 in English and Hebrew, apps/redi-barrel/test/qa.py all good (about 3 minutes, before the stop). Not tried on a real phone.
- QA's answer, blue-white-657:qa:24 (read it whole): tested, nearly ready; SIX POINTS before live, none begun: 1 the count on "Turn it over"; 2 launch position: the flat side must be seen (view from further left, also the wrong edge in the lesson); 3 by hand: the buttons jump 22 px, keep room for the longest sentence; 4 by hand: explain the light strip and the dark drop (= a long edge, yes); 5 Hebrew: "done" = מוכן, "המקום שממלאים"; 6 Moves: "left to front", same room for all.
- NEXT STEP, only when the manager or Boaz says go on: these six, merge main (test/page.mjs, turns.py), qa.py, push to the branch, tell the QA the commit and the changed pages. I also put the box "open the app" in the guide's page with app-versions.js, nothing else there, in the same push. After "approved, COMMIT": exactly that commit to main, never forced; live page; qa.py live; status by wake.sh add.
- Voice: the QA says the manager allows PAID_VOICE=redi-barrel:60000, only after points 4, 5 and the QA's yes to the words. 1.0 may go live before it. Check what the loudspeaker says when it is tapped. "cube" in shared files: the QA asks infra.
- Missing: voice (SPEAKS=false), photos (#330, wait for Boaz's), free play (todo).
- CAPABILITIES column: "todo: built in 1.0, the QA tests it"; the QA writes the yes.
- Recipes come from the guide's marks (src/page.js); its words changed: test/page.mjs says so, the number goes in src/recipe.js.
- To look: python3 -m http.server, apps/redi-barrel/; pictures: tools/redi-barrel/app_look.cjs DIR [he] [320x568].
