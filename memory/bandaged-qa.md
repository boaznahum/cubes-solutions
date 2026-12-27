Saved 2026-12-27 14:22 UTC, commit f7bf6898

**Memory for the next one**

- **In work: nothing.** Live and tested on the site: app 2.16, the guide's #109 and #168. All my work is on main, the tests too.
- **#178 (texts too long at 320 px), #79 (early taps):** the bandaged app has neither. **Second tap on Next with the voice off (Boaz's rule for all apps, #182):** it works in 2.16, 104 of 104 pages on the site; test `second_tap.cjs`, in the full run.
- **Open:** #109 (`todo`, what is left waits for Boaz: the colour cheat sheet, the real cube), #125 (`later`; the full video stays, Boaz decided). All else is `live-check` for Boaz; the newest are #168 and #179 (the guide's additions).
- **Waits for Boaz:** his review of app 2.16 and guide; listening to the 13 clips of 2.2 and the 10 of 2.7 (#144); a real phone with the menu while the voice speaks; photos under a lamp (#139); the line for the YouTube description of the full video (on main, a26fdf58).
- **How to test:** `export NODE_PATH=$(npm root -g) PLAIN=1`, in the app folder.
  - A commit before the push: `python3 test/qa.py --here --photos DIR`, in the background, in a worktree of the commit (`git worktree add --detach`), about 25 minutes. `--here` itself was not run as a whole yet, only the same list by hand. DIR/drawn: `python3 tools/bandaged-5x5/video/tap_page_photos.py DIR/drawn 12`, seconds. DIR/real is Boaz's private set in Drive; without it two parts say WRONG, only for that. Needed when the photo reader changed.
  - "common page for all apps" WRONG: first merge main, it is often right there already.
  - The update from the version before: `node test/update.cjs COMMIT`. After the push: `python3 test/qa.py --quick --done`, 10 minutes; it also compares the files with the site.
  - One issue: `node test/comments.cjs [live] N ...`. Pictures of a guide on a phone: `tools/figure-shots.js`.
  - The Stop hook names test files of the worktree as "scripts left behind": not ours to move; remove the worktree after the test.
- **Didn't work:** a full run plus many browsers at once gives false timeouts (test 75, "page, a case, the last cube", browser part 2): run such a one again alone. `test/browser.cjs` with a word behind it writes pictures of the private photos. `figures.py` of the bandaged guide redraws the realistic pictures: put them back with git.
- **How I work, from Boaz:** a new test must say OPEN on the app of today and FIXED on a crude copy. Bugs: an issue with one status label; only Boaz closes. "The app session builds, not you." Short messages, the answer first; questions only through the manager. Big runs (1000 cubes) are the watcher's.
- **Only in my container:** nothing.
