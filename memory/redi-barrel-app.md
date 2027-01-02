Saved 2027-01-02 14:31 UTC, commit a7bd4d297

Redi Barrel app, 2027-01-02. Branch claude/role-redi-barrel-app, pushed at a7bd4d297 (main merged in).
- Lines 10, 11 on main. Lines 12, 13 (#328 #329): the whole app 1.0, built, all of test/qa.py good; reported to the QA (questions: the guide's box "open the app", characters of the voice, shared words that say "cube"). Waits for "approved, COMMIT": push exactly that commit to main, then look at the live page, qa.py live, status by wake.sh add.
- Open: voice (SPEAKS=false; paid voice only after the manager's yes to a number), photos (#330, wait for Boaz's), free play (todo). Not tried on a real phone.
- CAPABILITIES column: "todo: built in 1.0, the QA tests it"; the QA writes the yes.
- recipes come from the guide's marks (src/page.js); words changed: test/page.mjs says so, number in src/recipe.js.
- Nothing on main before the QA writes "approved, COMMIT".
