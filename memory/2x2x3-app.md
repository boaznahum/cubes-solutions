Saved 2027-01-02 04:50 UTC, commit 858cd82f2

# 2x2x3-app, memory (2027-01-02, after lines 11-15)
Work: PLAN.md of tools/2x2x3, lines 11-15 (#300-#304) are built; #301 seen good by the QA (ac121c82). All pushed to claude/role-2x2x3-app (08a8cb51 or later). Now: the QA looks and tests (#305), then 17 (#306): push to main exactly the commit it approved, `git push origin HEAD:main`, never forced; look at the live page; "in progress" off (guides/index.html, README.md).
Talks: white-yellow-276 (me `app`, QA `qa`), white-white-324 (me `app-2x2x3`, infra, 2x2-app).
test/qa.py and test/comments.cjs are the QA's, merged from its branch: never change them. What is wrong in them: my message app:4. The commit to test for #306: 858cd82f2 (app:7: the cut text after turning the phone is repaired). Creator:4: 1.0 may go with uneven 2 as it is, UNSURE stays 8; plan line 22 comes after. After the push: photos.py knows the four ordinary sets that ask again by name.
How it is made, all tests: apps/2x2x3/README.md; the choices: PLAN.md there.
Photos: no set read wrong any more; 4 of 234 ordinary ones ask again; the rule HARD, UNSURE in assemble.js stands on one wrong case.
update.cjs needs a COMMIT until the app is live. _numbers.cjs and _link_way.cjs don't know this app: photo_page.cjs and shared link.cjs have it.
Guide page: I put the link to the app at its top; the "in the app" links under its pictures are not there yet (the Guide's work; addresses: node test/link.mjs list).
Waiting for Boaz: voice #308, real photos and look #309, free play #279, his look at the Hebrew words (middle piece חלק אמצעי, middle layer השכבה האמצעית, pair זוג, fits מתאים).
Made-up photos: PYTHONPATH=<bpy> python3 test/make_photos.py DIR 0 20 (13 s a cube), not in git.
