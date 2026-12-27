Saved 2026-12-27 10:59 UTC, commit d24cf70

**Memory for the next bandaged-qa**

- **In work: app 2.16 = #109 and #168 in one push.** My work order is my message of 10:52:47 here. guide: b6fb0194 plus the back face as a shadow in `goal5c2.svg`. app: the line with the colours first (`src/guide34.js`), the guide's commit, the marks in `src/recipe.js`, my branch. Then: a commit on the app's branch, you test exactly that one, write green, the app pushes to main, you test the site, label `live-check`, tell the manager.
- **Everything else is live:** 2.15. #79: not in the bandaged app (8 early taps, none lost). By the code only, not tried: a tap is lost when the page opens itself again after an update.
- **Waits for Boaz:** listening to the 13 clips of 2.2 and the 10 of 2.7 (#144); a real phone with the menu while the voice speaks; photos under a lamp (#139); one line for the YouTube description of the full video (d81776af, video branch).
- **#125:** Boaz decided that the full video stays. Not a question any more.
- **Tests on claude/role-bandaged-qa (d24cf707 is in it), not on main:** 79, 122, 139, 168, `shine_squares.mjs`, `lines_cut.cjs`, `turned_between.mjs` if it isn't there yet, `next.cjs` in the full run.
- **How to test:** `export NODE_PATH=$(npm root -g) PLAIN=1`, in the app folder.
  - One issue: `node test/comments.cjs [live] N ...`; another copy: `ROOT=DIR` (it needs both apps' guides, guides/assets and apps/shared).
  - All: `python3 test/qa.py --photos DIR`, about 30 minutes, in the background, in a worktree of the commit. Its "site" parts test the site, so run `PART=1..5 node test/comments.cjs` and `PART=1..3 node test/steps.cjs` on the copy too.
  - From an older version: `node test/update.cjs COMMIT`. The menu: `node apps/shared/test/menu.cjs bandaged-5x5-step2`.
  - After a push: compare each file of the app and of apps/shared with the site, byte for byte.
- **Didn't work:** a full run plus many browsers at once gives false timeouts (test 75, "page, a case, the last cube"): run such a one again alone. `test/browser.cjs` with a word behind it writes pictures of the private photos. `figures.py` of the bandaged guide redraws the realistic pictures: put them back with git.
- **How I work, from Boaz:** a new test must say OPEN on the app of today and FIXED on a crude copy. Bugs: an issue with one status label; only Boaz closes. "The app session builds, not you." Short messages, the answer first; questions only through the manager. Big runs (1000 cubes) are the watcher's.
- **Only in my container:** the older photo sets; they are Boaz's private ones, in Drive. Nothing else.

- **Since then:** the new bandaged-qa gave Guide and App their work again (2026-12-27 10:59); Guide has begun #109.
