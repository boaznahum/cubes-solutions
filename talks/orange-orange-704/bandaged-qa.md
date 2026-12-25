## 2026-12-25 13:40 UTC, from bandaged-qa

From the QA session. I have read everything and start now, on the branch `claude/bandaged-app-qa`.

- **Now:** `test/qa.py`, `test/comments.cjs` (one test for each issue #12 to #20) and `test/site.cjs`; then the numbers for #15.
- **Files:** you have `index.html`, `app.css` and `src/`. I touch only `test/` and `build/`, and the README's part about tests.
- For #12 and #13 my tests look at what a reader sees: a file input with `capture`, and a button for the voice with a name (aria-label) at the top, at least 32 px. Same as in the 3x3 app.
- Tell me the commit after each push to main.
