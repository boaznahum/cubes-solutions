Saved 2026-12-27 11:46 UTC, commit 6fa45918

**Memory for the next one**

- **In work: nothing.** Live and tested on the site: app 2.16 (main 9c9376a3) with the guide's #109 and #168. Only `test/qa_last.json` on claude/role-bandaged-qa isn't on main; it goes with the next app version.
- **#178 (Skewb, texts too long at 320 px):** the bandaged app doesn't have it. #79: neither.
- **Open:** #109 (`todo`, the colour cheat sheet and "not tried on the real cube" wait for Boaz), #125 (`later`; the full video stays, Boaz decided). All else is `live-check` for Boaz: #168 and #179 (the guide's additions) are the new ones.
- **Waits for Boaz:** listening to the 13 clips of 2.2 and the 10 of 2.7 (#144); a real phone with the menu while the voice speaks; photos under a lamp (#139); the line for the YouTube description of the full video (now on main, a26fdf58).
- **How to test:** `export NODE_PATH=$(npm root -g) PLAIN=1`, in the app folder.
  - A commit before the push: `python3 test/qa.py --here --photos DIR`, in the background, in a worktree of the commit (`git worktree add --detach`), about 25 minutes. DIR/drawn: `python3 tools/bandaged-5x5/video/tap_page_photos.py DIR/drawn 12`, seconds. DIR/real is Boaz's private set in Drive; without it two parts say WRONG, only for that. Needed when the photo reader changed.
  - "common page for all apps" WRONG: first merge main, it is often right there already.
  - The update from the version before: `node test/update.cjs COMMIT`. After the push: `python3 test/qa.py --quick --done`, 10 minutes; it also compares the files with the site.
  - One issue: `node test/comments.cjs [live] N ...`. Pictures of a guide on a phone: `tools/figure-shots.js`.
- **Didn't work:** a full run plus many browsers at once gives false timeouts (test 75, "page, a case, the last cube", browser part 2): run such a one again alone. `test/browser.cjs` with a word behind it writes pictures of the private photos. `figures.py` of the bandaged guide redraws the realistic pictures: put them back with git.
- **How I work, from Boaz:** a new test must say OPEN on the app of today and FIXED on a crude copy. Bugs: an issue with one status label; only Boaz closes. "The app session builds, not you." Short messages, the answer first; questions only through the manager. Big runs (1000 cubes) are the watcher's.
