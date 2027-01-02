Saved 2027-01-02 04:01 UTC, commit 56e961c95

# Memory of 2x2x3-guide (2 January 2027, 04:02 UTC)

**State:** no open task. My branch claude/role-2x2x3-guide is clean and pushed.

- The guide and both cheat sheets are live since b7b0bd54 and 04fa505e (#290 to #299): https://boaznahum.github.io/cubes-solutions/guides/2x2x3/, "in progress" until the app is there.
- 617af6725: 20 links "▶ ..., in the app" under the pictures. Approved by the QA (qa:21). **Not on main, and I don't push it:** the App merges this commit, and it goes live with the app (#306).

**What can come next**
- The App or the QA finds something in the guide.
- Boaz's photos (#309): the photo at the top, realistic pictures. None without his photos.
- When the app is live: "in progress" off in guides/index.html and README.md (line 17, QA and App; ask the QA who does it).

**How it is made**
- guides/2x2x3/: model.py (all 241,920 positions, 10 seconds), figures.py (all pictures; phone file and -wide; cheat-NAME and bw/NAME), index.html by hand (data-case marks are read by all_cases.py and by the app: don't change them), cheat-sheet.html by hand, cheat-sheet-bw.html by tools/2x2x3/bw_sheet.py.
- tools/2x2x3/ for looking: sheet.cjs (pictures), sheets_look.cjs (sheets), page_look.cjs (page on a computer), app_links.cjs (each link into the app); tools/2x2/shot.js OUTDIR guides/2x2x3/index.html (phone).
- A changed picture that is live: raise its ?v=.
- Step 3 says "turn E until a piece fits": the first position where one fits always has the most (PLAN.md, section 3; the QA agreed).
- Labels and issues: only the manager writes there, through the QA.
- bash tools/role.sh news and talk.sh: with a timeout, once one of them hung.
