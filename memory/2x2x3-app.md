Saved 2027-01-02 06:17 UTC, commit 613192089

# 2x2x3-app, memory (2027-01-02, after lines 11-15)
Work: 1.0 is LIVE (ed36f387a). #311 is finished: 613192089, version 1.1, sent to the QA (app:10, app:11); wait for 'approved', then push exactly that. Not met: 'brighter' 21 of 24 on the cubes kept aside. 1.0 reads cube 89 uneven 3 WRONG, 1.1 right. Later: shared/rolled.js in place of rolledAgain. The manager ends teams soon.
Talks: white-yellow-276 (me `app`, QA `qa`), white-white-324 (me `app-2x2x3`, infra, 2x2-app).
test/qa.py and test/comments.cjs are the QA's, merged from its branch: never change them. What is wrong in them: my message app:4. The commit to test for #306: 858cd82f2 (app:7: the cut text after turning the phone is repaired). Creator:4: 1.0 may go with uneven 2 as it is, UNSURE stays 8; plan line 22 comes after. After the push: photos.py knows the four ordinary sets that ask again by name.
How it is made, all tests: apps/2x2x3/README.md; the choices: PLAN.md there.
Photos: apps/2x2x3/PLAN.md, 'The photos'; HARD 110, UNSURE 8, RIVAL 20. Cubes used up: 0-20, 21-30, 33-82 every 7th, 89-152, 201-278. New unseen ones: from 301.
update.cjs needs a COMMIT until the app is live. _numbers.cjs and _link_way.cjs don't know this app: photo_page.cjs and shared link.cjs have it.
Guide page: I put the link to the app at its top; the "in the app" links under its pictures are not there yet (the Guide's work; addresses: node test/link.mjs list).
Waiting for Boaz: voice #308, real photos and look #309, free play #279, his look at the Hebrew words (middle piece חלק אמצעי, middle layer השכבה האמצעית, pair זוג, fits מתאים).
Made-up photos: PYTHONPATH=<bpy> python3 test/make_photos.py DIR 0 20 (13 s a cube), not in git.
