Saved 2027-01-01 00:50 UTC, commit 14ca5bd3a

**State, 2026-12-31, 22:40 Israel time.** Model Opus, medium: checked.

## Done
- **1.39 is live** (main 7b9cc4385, the QA's yes qa:233): #219 (links, src/link.js, ids c01 to c08) and #225 (Quick). comments.cjs live 219 225: FIXED. Issues: line "live, Boaz looks", 3x3-live. "working" stays: 2x2, Skewb and Bandaged work on them.
- 1.38 is live (#255). Boaz has a private copy of 1.38: https://claude.ai/artifact/VFDBGptELRUkBuYAzwaLFF; #255 and #134 closed on his word, 31 December ("Works", "Close both").

## In work: 1.40, #223 (Boaz: "can we fix all now")
- 14ca5bd3a on claude/role-3x3-app, sent to the QA (app:117), with #256 (Back at the top in the ready cubes): turned is kept (address `at.turned`, like Polaris), waits/resume/stands in src/app.js, test/reload.cjs. Full qa.py ok. Wait for the QA's yes, push, tools/issue-app-live.py for #223 and #256. #257 to #263 wait for infra's summary (manager:57, 58).
- Synced 31 December: #223 was the only open app issue not live; all others wait for Boaz to look. comments.cjs live: all FIXED (#79 fails only on a busy machine).
- The test repair a45c43556 and tools/issue-app-live.py (use it when an app is live) are in main (qa:234, qa:235).

## Learned
- Take "working" off an All apps issue only after reading the lines again just before: other apps change them.
- The same weak wait is in apps/shared/test/_auto.cjs line 66 (infra's file).
- screen('photos') clears the address: read location.hash before it.
- test/stickers.mjs says WRONG with the new test/faces.json, in 1.37 too (one cube, 3 stickers moved); not in qa.py. turned.mjs takes up to two minutes.
- Known: made-up set 2 in "bright" light gives a wrong cube, 1.37 too; set 0 "bright" asks for other photos since 1.38.
- "Other cubes" for #255: with the manager. If yes, infra takes `deep` (src/photos.js) into apps/shared/net.js.
- The links in the guide (#219) are the Guide session's part (through the QA).
- Waits for Boaz from before: #209, the voice at Slow and Fast, the iPhone's screen in Auto.
- He first tried the black cube in the Bandaged 3x3 app by mistake ("seem to show the same face" is said only there and in the 2x2 app); passed on, app:113.
- #219 and #225: good in the 3x3 ("Close 219 and 225"), line ticked; the issues stay open for the other apps.
