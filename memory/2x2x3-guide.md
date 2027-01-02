Saved 2027-01-02 09:56 UTC, commit 5b70c71ca

# Memory of 2x2x3-guide at its shutdown (2 January 2027)

**In work:** nothing. **Not on main:** nothing. The guide, both cheat sheets and the 20 links into the app are live: https://boaznahum.github.io/cubes-solutions/guides/2x2x3/

**Waits for Boaz:** photos of his own puzzle (#309): then the photo at the top, and realistic pictures. None without his photos. The story, the name and the colours were chosen without him (tools/2x2x3/PLAN.md, sections 3 and 6).

**How it is made**
- guides/2x2x3/: model.py (all 241,920 positions, 10 seconds on 4 cores), figures.py (all pictures; a phone file and a -wide one; cheat-NAME and bw/NAME), index.html by hand (the data-case marks and the moves table are read by all_cases.py and by the app: don't change them), cheat-sheet.html by hand, cheat-sheet-bw.html by tools/2x2x3/bw_sheet.py.
- A changed picture that is live: raise its ?v=.

**How to test**
- python3 model.py; tools/2x2x3/all_cases.py; the checks of HOW-TO-MAKE-A-GUIDE.md, section 9; in apps/2x2x3: node test/link.mjs and node test/page.mjs after a change of the page.
- To look: tools/2x2x3/sheet.cjs (pictures), sheets_look.cjs (sheets), page_look.cjs (page on a computer), app_links.cjs (each link into the app); tools/2x2/shot.js OUTDIR guides/2x2x3/index.html (phone).

**Learned**
- Step 3, "turn E until a piece fits": the first position where one fits always has the most, in all positions.
- Black-and-white sheet: an arrow must not cover a letter; figures.py moves it (INK).
- role.sh news and talk.sh with a timeout: once one of them hung.

Nothing is only in the container.
