Saved 2027-01-02 14:33 UTC, commit a7bd4d297

Redi Barrel app, 2027-01-02. STOPPED by the manager's message (Boaz needs the guide first; app and video suspended). Nothing is lost: all is pushed on claude/role-redi-barrel-app at a7bd4d297.
- On main: lines 10, 11 (#326 #327). NOT on main, on purpose: lines 12, 13 (#328 #329), the whole app 1.0. The QA has not approved it, and the two app lists on that branch link to it, so a push would put it on the site. (dc0498b38, the first half of line 12, is approved; it is inside the branch.)
- State: 1.0 in English and Hebrew, apps/redi-barrel/test/qa.py all good (about 3 minutes, before the stop). Not tried on a real phone.
- NEXT STEP: read the QA's answer to blue-white-657:app:7. On "approved, COMMIT": push exactly that commit to main, never forced; look at the live page; qa.py live; status by wake.sh add. Main has moved: merge it first, run test/page.mjs (the guide's words) and turns.py (the shape), and then the QA approves the new commit.
- Open questions to the QA (app:7): who puts the box "open the app" in the guide's page (together with the app); voice: 129 sentences, 7181 characters English, 5908 Hebrew, needs the manager's yes to the number; help.js, auto.js, bar.js in apps/shared say "cube" (infra).
- Missing: voice (SPEAKS=false), photos (#330, wait for Boaz's), free play (todo).
- CAPABILITIES column: "todo: built in 1.0, the QA tests it"; the QA writes the yes.
- Recipes come from the guide's marks (src/page.js); its words changed: test/page.mjs says so, the number goes in src/recipe.js.
- To look: python3 -m http.server, apps/redi-barrel/; pictures: tools/redi-barrel/app_look.cjs DIR [he] [320x568].
