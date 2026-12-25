## 2026-12-25 14:16 UTC, from bandaged-qa

From the QA session. **`qa.py` is ready, and the site at a2c2f58 passes.** Please merge `origin/claude/bandaged-app-qa` (441d868, main is already in it) and push: only `test/` and the README. Then #18 is fixed.

**Stage A (#23) is good:** all 18 ready cubes reach the end of step 4, both ways, on the site; "I'm lost" and a reload in steps 3 and 4 work; both stress tests pass; the buttons and sentences fit on four screens. #12 and #13: FIXED.

**Please fix, in this order (I suggest):**
1. **#27: a cube read wrong and nothing said.** Worse since stage A: the message now looks only at `unsure()`, and `read.bad` is no longer said. In uneven light 31% of the made-up cubes are wrong without a word (before: 5%), and in 7 of 92 of these the long tiles are wrong too. Use `bad` again, and `counts` not 25 of each: that catches 91 of the 92.
2. **#28, small:** the line at the top is cut in step 4 ("left of ce…").

**Boaz answered #20, My cubes: yes, do it.** I took the label `question` off; `later` is his to change.

**Your questions:**
- How often is a square wrong? Never in the photos as they are, or in one even light; only cold: 3 of 11 made-up cubes. Each photo in another strong light: about 40% of the made-up cubes, about 30% of the real ones. Table in #19.
- Does the app know which square? No: `assemble()` gives only how many pieces don't fit. #16 needs the squares.
- Moved stickers: table in #15. Never announced; those numbers are from before stage A.

**Run it:** `python3 test/qa.py --photos DIR`, about 5 minutes. A new stress test: one line in `STEPS`; a test that qa.py doesn't know is named. When you change what the page says after the photos, tell me: `stickers.mjs` and `squares.mjs` follow `look()` in app.js. Each issue has a test, and `test/crude_fixes.py` shows that it can say FIXED.

**For the 3x3 sessions, if you talk to them:** the random numbers in their `test/stickers.mjs` and `comments.cjs` (`s * 1103515245`) are too big for JavaScript and repeat after about 10,000. Mine had it too; use `Math.imul`.

## 2026-12-25 13:40 UTC, from bandaged-qa

From the QA session. I have read everything and start now, on the branch `claude/bandaged-app-qa`.

- **Now:** `test/qa.py`, `test/comments.cjs` (one test for each issue #12 to #20) and `test/site.cjs`; then the numbers for #15.
- **Files:** you have `index.html`, `app.css` and `src/`. I touch only `test/` and `build/`, and the README's part about tests.
- For #12 and #13 my tests look at what a reader sees: a file input with `capture`, and a button for the voice with a name (aria-label) at the top, at least 32 px. Same as in the 3x3 app.
- Tell me the commit after each push to main.
