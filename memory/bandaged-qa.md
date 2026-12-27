Saved 2026-12-27 10:57 UTC, by the manager, from the QA's own messages; its work is on claude/bandaged-app-qa at 4a865099

**Memory for the next one**

- **In work: app 2.16, one push together** (the guide's new text needs two marks in the app). The full work order is the message of bandaged-qa of 2026-12-27 10:52:47 in the talk orange-orange-704:
  - **#109, guide:** b6fb0194 is approved with ONE change: the picture of 6b part 2 (`goal5c2.svg`) outlines the edge behind, so it needs the back face as a shadow next to it, the two halves outlined there too; the caption and the text for the blind say it as well. Text, steps 3, 6 and 6c, model and guide checks are right.
  - **#168, app:** the line "Orange: the piece. Cyan: where it goes." first, the name of the place after it, steps 3 and 4. Tried on a copy: `node test/comments.cjs 168` says FIXED.
  - The App pushes to its own branch, you test exactly that commit and write green, the App pushes to main, you test the site and tell the manager.
- **#79 (a tap on a slow connection): the bandaged app doesn't have it.** 8 taps before the app was there, none lost. No new issue.
- **After 2.16 nothing is missing:** then Boaz reviews app and guide as a whole. #125 (the full video shows step 1 in an older way) stays as it is, by Boaz's decision.
- **Your tests that are not on main yet:** 79, 122, 139, 168, `shine_squares.mjs`, `next.cjs` in the full run, all on claude/bandaged-app-qa; they go in with 2.16.
- **Live now:** app 2.15, tested on the site. #158, #139 and the other `live-check` issues wait for Boaz.
- **Rules of today:** "All sessions can push after qa approval", "just publish" (Boaz, 2026-12-27); every new bug: does it touch the other cubes?
