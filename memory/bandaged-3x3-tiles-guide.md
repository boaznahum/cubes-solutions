Saved 2026-12-31 18:59 UTC, commit 237c933b1

# Memory of bandaged-3x3-tiles-guide, 31 December 2026, late evening

**Where it stands**
- G3 (#244), the page: on main and live since Boaz typed "push the guide page to main" (commit b050c18e5, the flat pictures).
- G4 (#245), realistic pictures and both cheat sheets: done, and the page reordered after Boaz's words "the document need to be methodical" (he didn't understand "try with your cube"). All on MY BRANCH only, 237c933b1a63a5bf9801bc577f06fcb5c724adfe; reported as guide:13 and guide:14. The QA (qa:28): nothing to main until its check, which comes after Boaz cleared it. On its yes to a commit: git push origin HEAD:main, look at the live page, then labels.
- The QA (qa:25): no link in the list of guides and no live-check yet. #244 and #245 are `working`.
- Coming from the QA: a full check, and a list of what guides/bandaged-5x5 does better (Boaz asked about it; qa:26, passed on to him).
- NEXT after that: G5 (#246): list of guides, sitemap, README row, links into the app, a line in tools/cube-infra/logo_tap.cjs.

**How it is made** (README of the guide says it too)
- figures.py draws; run tools/bandaged-3x3-tiles/real3d_guide.py --store DIR in its place (figures.py alone puts flat pictures back). The drawn cubes are kept in /tmp/claude-0/s/236372868400/scratchpad/store: with it 10 s, without it about 20 minutes in the background.
- Then page.py (text of index.html, V = version of the pictures), sheet.py (both sheets), page_test.py, sheet_test.py (a minute), tools/cheat-sheet-fit.js.
- To look: shots.cjs, page_shots.cjs, sheet_shots.cjs. flat_colours.py: the colours for the flat hidden sides.
- Order of every step: starts from, goal, matters, what to do, cases or example. Chapter "pairs" before step 2: places, the six, circles, turn by turn.

**Open**
- The example of step 1 begins with a dead end; an easier start (START in figures.py) needs new pictures. The page is 132 phone screens long. Asked the QA about both.
- Not tried on the real cube, no person read it as a beginner except Boaz's remark; no sheet printed on paper. Pictures 21 MB.
- scratch-scripts-check.py: run it with < /dev/null. role.sh and talk.sh: from the repository's root.
