Saved 2027-01-02 13:54 UTC, commit 344ee1eab

redi-barrel-guide. Lines 1 to 8 are on main (line 8: 49a3e169, approved by the QA, qa:9).
Step at the rim repaired, on main (6a77f6e2). On the branch: data-case marks for the app (#329), wait for the QA (blue-white-657:guide, the last one).
Line 9 (#325) in work, on the branch: tools/redi-barrel/real3d_guide.py (swaps Fig.barrel for Blender pictures, needs pip: bpy numpy scipy scikit-image pillow). WAITING for the QA's yes on Figure 10 (twist) and 13 (looks); asked in blue-white-657:guide:10.
After the yes: run real3d_guide.py --seconds 45 again and again until nothing is missing (99 pictures, store in the temp folder; 2.3 s each); without --out it writes into guides/redi-barrel/img. Look at all of them, sheet too. Raise ?v=0102d in index.html, cheat-sheet.html, tools/redi-barrel/bw_sheet.py, run bw_sheet.py. README: real3d_guide.py runs INSTEAD of figures.py. Alt texts still true. Checks: model, qa_model, qa_page, qa_sheet.cjs, solve_by_page, pictures-sharp.cjs redi-barrel (3 points on the phone), guide-check, guide-rules-check, contact, contents-links, app-version-check, start-size-check. Push to the branch, report; main only after the QA approves.
QA's points for line 9 are in qa:9. Ring the QA: send_message to session_01YRgLpbF1UQcMEDPAJnqq3r.
