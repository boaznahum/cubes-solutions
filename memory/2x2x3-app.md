Saved 2027-01-02 03:35 UTC, commit 08a8cb513

# 2x2x3-app, memory (2027-01-02, after lines 11-15)
Work: PLAN.md of tools/2x2x3, lines 11-15 (#300-#304) are built; #301 seen good by the QA (ac121c82). All pushed to claude/role-2x2x3-app (08a8cb51 or later). Now: the QA looks and tests (#305), then 17 (#306): push to main exactly the commit it approved, `git push origin HEAD:main`, never forced; look at the live page; "in progress" off (guides/index.html, README.md).
Talks: white-yellow-276 (me `app`, QA `qa`), white-white-324 (me `app-2x2x3`, infra, 2x2-app).
test/qa.py and test/comments.cjs are the QA's: still the 2x2's copy, they name tests that this app has not (hold, auto, places, voice_*, hand_cube). Never change them.
How it is made, all tests: apps/2x2x3/README.md; the choices: PLAN.md there.
Known doubts: made-up photos with strong shine AND another light for each photo: cube 19 uneven 2 is read wrong (6 squares framed, two wrong ones are not); cube 2 uneven and cube 12 brighter: the app asks again. The shared reader computes its guesses three times (once for each net): a wish for infra, not blocking.
update.cjs needs a COMMIT until the app is live. _numbers.cjs and _link_way.cjs don't know this app: photo_page.cjs and shared link.cjs have it.
Guide page: I put the link to the app at its top; the "in the app" links under its pictures are not there yet (the Guide's work; addresses: node test/link.mjs list).
Waiting for Boaz: voice #308, real photos and look #309, free play #279, his look at the Hebrew words (middle piece חלק אמצעי, middle layer השכבה האמצעית, pair זוג, fits מתאים).
Made-up photos: PYTHONPATH=<bpy> python3 test/make_photos.py DIR 0 20 (13 s a cube), not in git.
