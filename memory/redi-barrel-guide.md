Saved 2027-01-02 14:10 UTC, commit dcaaaed43

redi-barrel-guide. Lines 1 to 9 are on main and live (line 9: 9f89ac83, #325). No open line: rest until the QA rings for line 16 (#332, when the app and the videos are there), or the App or the Video needs something of the guide.
Pictures: tools/redi-barrel/real3d_guide.py INSTEAD of figures.py (pip: bpy numpy scipy scikit-image pillow; --seconds 45, again until nothing is missing; about 5 minutes for all). Then raise ?v= (now 0102e) in index.html, cheat-sheet.html, tools/redi-barrel/bw_sheet.py, and run bw_sheet.py.
"Right" is only the direction in this guide; else "correct", "done", "this one fits" (qa_page.py looks for these words). The marks data-case in index.html belong to the app.
main moves often: fetch right before the push; put only the guide's own files there (worktree from origin/main).
Ring the QA: send_message to session_01YRgLpbF1UQcMEDPAJnqq3r; the App: session_01YRgLpYJmMSZSQmdoShM9ug.
For line 16 (#332): links from the guide to the app and the videos, when they are there; no more is known here, ask the QA.
Order of the scripts after a change in the pictures: pip install; guides/redi-barrel/model.py; real3d_guide.py; raise ?v=; bw_sheet.py; then the checks qa_page.py, qa_sheet.cjs, solve_by_page.py, tools/pictures-sharp.cjs redi-barrel (3 points on a phone; the large pictures need 3.7 pixels for a point), guide-rules-check, guide-check, cheat-sheet-fit, contents-links, contact, app-version-check.
To compare with the photos: heic_to_jpg.py into a folder outside the repository, then real3d.py OUT.png --beside PHOTOS.
Tried and given up: 24 samples and 12 light bounces (twice as slow, looks the same as 12 and 3); leaving the flat side in the same colour (not to be told on the picture).
The branch also holds files of the App and the QA that aren't on main yet (merged from the QA's branch); they aren't the guide's.
