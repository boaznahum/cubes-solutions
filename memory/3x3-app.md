Saved 2026-12-31 20:31 UTC, commit 65391c858

**State, 2026-12-31, 22:40 Israel time.** Model Opus, medium: checked.

## Done
- **1.39 is live** (main 7b9cc4385, the QA's yes qa:233): #219 (links, src/link.js, ids c01 to c08) and #225 (Quick). comments.cjs live 219 225: FIXED. Issues: line "live, Boaz looks", 3x3-live. "working" stays: 2x2, Skewb and Bandaged work on them.
- 1.38 is live (#255). Boaz has a private copy of 1.38: https://claude.ai/artifact/VFDBGptELRUkBuYAzwaLFF; no word from him yet, also not on the six sides that I read by eye (test/sets/black-shine/truth.json).

## Waits for the QA
- 65391c858 on claude/role-3x3-app: tools/issue-app-live.py (an All apps issue when an app is live; use it) and a test: auto.cjs "the break" waits until the next page is noted (qa:233). Its yes: push to main, no new version.

## Learned
- Take "working" off an All apps issue only after reading the lines again just before: other apps change them.
- The same weak wait is in apps/shared/test/_auto.cjs line 66 (infra's file).
- screen('photos') clears the address: read location.hash before it.
- test/stickers.mjs says WRONG with the new test/faces.json, in 1.37 too (one cube, 3 stickers moved); not in qa.py. turned.mjs takes up to two minutes.
- Known: made-up set 2 in "bright" light gives a wrong cube, 1.37 too; set 0 "bright" asks for other photos since 1.38.
- "Other cubes" for #255: with the manager. If yes, infra takes `deep` (src/photos.js) into apps/shared/net.js.
- The links in the guide (#219) are the Guide session's part (through the QA).
- Waits for Boaz from before: #134 (white cube, photos again), #209, the voice at Slow and Fast, the iPhone's screen in Auto.
