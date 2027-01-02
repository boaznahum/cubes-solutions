Saved 2027-01-02 14:40 UTC, commit d81130785

Redi Barrel app, 2027-01-02. SUSPENDED by Boaz (the guide first; not started again before his word). Nothing is lost.
- STORED ON MAIN, UNSEEN: d81130785, the whole app 1.0 (#326 to #329), by the QA's qa:26. Nothing on the site links to it. When it goes live, PUT BACK its two list entries: git show a7bd4d297:apps/index.html and a7bd4d297:guides/index.html, the <li> "Redi Barrel: the app", last in the list of apps. Without them apps/shared/test/menu.cjs fails for this app.
- It is not live: no status "live", no announcement. After the six points and "approved, COMMIT" it goes live.
- QA's question (qa:24): 1.0 can go live before the voice; does the loudspeaker say so when a reader taps it? Not looked at yet.
- State: 1.0 in English and Hebrew, apps/redi-barrel/test/qa.py all good (about 3 minutes, before the stop). Not tried on a real phone.
- QA's answer, blue-white-657:qa:24 (read it whole): tested, nearly ready; SIX POINTS before live, none begun: 1 the count on "Turn it over"; 2 launch position: the flat side must be seen (view from further left, also the wrong edge in the lesson); 3 by hand: the buttons jump 22 px, keep room for the longest sentence; 4 by hand: explain the light strip and the dark drop (= a long edge, yes); 5 Hebrew: "done" = מוכן, "המקום שממלאים"; 6 Moves: "left to front", same room for all.
- NEXT STEP, only when the manager or Boaz says go on: these six, merge main (test/page.mjs, turns.py), qa.py, push to the branch, tell the QA the commit and the changed pages. I also put the box "open the app" in the guide's page with app-versions.js, nothing else there, in the same push. After "approved, COMMIT": exactly that commit to main, never forced; live page; qa.py live; status by wake.sh add.
- Voice: the QA says the manager allows PAID_VOICE=redi-barrel:60000, only after points 4, 5 and the QA's yes to the words. 1.0 may go live before it. Check what the loudspeaker says when it is tapped. "cube" in shared files: the QA asks infra.
- Missing: voice (SPEAKS=false), photos (#330, wait for Boaz's), free play (todo).
- CAPABILITIES column: "todo: built in 1.0, the QA tests it"; the QA writes the yes.
- Recipes come from the guide's marks (src/page.js); its words changed: test/page.mjs says so, the number goes in src/recipe.js.
- To look: python3 -m http.server, apps/redi-barrel/; pictures: tools/redi-barrel/app_look.cjs DIR [he] [320x568].
