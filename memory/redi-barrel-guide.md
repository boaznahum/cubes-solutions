Saved 2027-01-02 17:33 UTC, commit 4d94bcad

redi-barrel-guide. IN WORK (2 Jan, evening): Boaz asked to rewrite model and guide with "the new" method (the leaflet: first, middle, last layer): "When done give me review and ask qa to restart app to follow the new guide give me link to cheat pages". WRITTEN on this branch: model.py (9 recipes, letters R L D), figures.py, index.html, cheat-sheet.html, bw_sheet.py, README (words), tools/redi-barrel/solve_by_page.py (all solved), LEAFLET.md (all reasons: read it first). ?v=0102g.
DONE: all checks, commit ddee4dd1 on the role branch; preview on main, https://boaznahum.github.io/cubes-solutions/preview/redi-barrel/ (855d8401); the QA told in guide:19 (test the page; restart the app session); review and links given to Boaz.
The QA approved (qa:36), its one word is changed. Waiting for: the app's new version, Boaz's remarks. A change: figures (real3d_guide.py), raise ?v= (0102g), bw_sheet.py, commit, tools/preview-to-site.sh again.
Guide and app go live together, after the QA's approval. Delete preview/redi-barrel then.
Boaz's wishes: never say that an edge "sticks out" or is "flat" (only a corner has a flat side); colours and "two identical edges"; very short simple words; "Under construction" stays until he says ready. The name stays Redi Barrel.
main moves often: fetch right before the push; only the guide's own files there (worktree from origin/main): this branch also holds files of the App and the QA.
Ring the QA: send_message to session_01YRgLpbF1UQcMEDPAJnqq3r. qa_page.py and qa_sheet.cjs are the QA's and still fit the old page.
17:05 UTC: qa:40: the App pushes the new guide (fdf376d6, approved) to main together with its 1.1. Push nothing of guides/redi-barrel to main until it is live. Then: look at the live page and both sheets, delete preview/redi-barrel from main, give Boaz the live links.
17:35 UTC: LIVE with app 1.1 (33462d2e), all files compared. Links given to Boaz. The preview stays until the QA says (app:15).
