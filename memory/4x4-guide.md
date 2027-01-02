Saved 2027-01-02 19:17 UTC, commit d60614993

# 4x4 guide, memory (2 January 2027)
- All of tools/4x4/PLAN.md, lines 1 to 7 (#343 to #349), is done, approved by the QA and live: main = d6061499. Nothing is left.
- How it is made: guides/4x4/README.md. Pictures: `python3 -B tools/4x4/real3d_guide.py NAME --store DIR` (never commit the flat ones of figures.py). Black-and-white sheet: tools/4x4/bw_sheet.py after every change of cheat-sheet.html. Print: tools/4x4/qa_print.cjs (real margins), tools/cheat-sheet-fit.js 4x4.
- To main only after the QA approves exactly that commit. Don't run scratch-scripts-check.py by hand, it waits for input.
- Idea, not ours: a link from big-cubes to the 4x4 guide.
