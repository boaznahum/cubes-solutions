Saved 2027-01-02 06:18 UTC, commit 3c3638ef0

# Memory of 2x2x3-qa, 2027-01-02, about 06:25 UTC
The manager (05:31): too many teams are on; finish and rest, start nobody new. Talk white-yellow-276, I am qa; common talk white-white-324.
Sessions: app session_01YRgLpYSYRyNE2fcQT3zud4; guide session_01YRgLpYNAVUFeGdsJz4dZjr, video session_01YRgLpYDuuPLECJdxeKJ2A6, creator session_01YRgLpbUHBaTnDXD4YCX55T (all three rest); manager only through tools/manager/wake.sh add 2x2x3-qa [--now], then ring session_01YRgLpbsPz4AqibcXk5y3jh "inbox: background queue, from 2x2x3-qa".
LIVE: app 1.0, ed36f387a. Lines 1 to 18 done.
Now: full test of 1.1 on 3c3638ef (apps/2x2x3: python3 test/qa.py > scratch qa5.txt). Expected open: #308 #309 #311 #166. Green: "approved, 3c3638ef..." to the App, it pushes; then live check (live.cjs, comments.cjs live, files as on main), tools/checks.sh, `qa.py live --done`, commit qa_last.json; report with --now; then rest.
#311 / line 22 stays open: "brighter" 21 of 24 on cubes kept aside; its state is in the plan. 1.0 read one newer cube (89) wrong, 1.1 doesn't: the manager knows.
Later: use apps/shared/rolled.js in place of our own lines. turned.cjs needs 76 s.
Lines 19-21 (#308-#310) wait for Boaz; not #279. His batch is with the manager. His yes stays needed for cost, deleting what isn't ours, closing issues, YouTube.
