Saved 2027-01-01 01:47 UTC, commit 4a78c6d00

**State, 2026-12-31, 22:40 Israel time.** Model Opus, medium: checked.

## Done
- **1.39 is live** (main 7b9cc4385, the QA's yes qa:233): #219 (links, src/link.js, ids c01 to c08) and #225 (Quick). comments.cjs live 219 225: FIXED. Issues: line "live, Boaz looks", 3x3-live. "working" stays: 2x2, Skewb and Bandaged work on them.
- 1.38 is live (#255). Boaz has a private copy of 1.38: https://claude.ai/artifact/VFDBGptELRUkBuYAzwaLFF; #255 and #134 closed on his word, 31 December ("Works", "Close both").

## In work: 1.41, with the QA (qa:240: tests it after infra's run)
- **1.40 is live** (67e9cea9, #223: reload keeps the turn; line and 3x3-live done).
- 1.41 = commit 171d26a72 (#256, #231, #263), with the QA: publish exactly this one (merge main in a worktree), NOT the later 1167a5964.
- Boaz's /goal in my chat: "finish app all issues fixed". Infra's plan stands in the comments of the issues (1 January, 00:51). #261, #262: the 3x3 has them, lines written. Small for us: #231 (Back on the four dots and "Does your cube look like this?"), #263 (first screen sideways). Medium: #257, #260 (infra's shared part first). #258: Boaz sees pictures first. Large: #230 (words, clips), #259 (one app first).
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
- manager:62: Boaz: "Infra may begin": #263, #231, #257, #260; the 3x3 is the model. infra:53: infra makes shared/moves.js and solid.js. Mine, done in 1167a5964: src/moves.js (MOVES, small), ring() in arrows.js, test/moves.mjs. Then, when infra gives its commit: put the button in the bottom right corner over the cube, draw solid() in render.js, 1.42. #230, #259 wait for Boaz.
- Full qa.py on 1.41: 59 ok; the 3 red ones explained (a turn too slow and #157: a busy machine, both good alone; the common page; #256 not live). Told the QA (app:124). The common page is now how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md.
- #265 (arrows in Step 2 and for the next corner in Step 6): done in 9381a42a1 for 1.42, script.mjs all right. #266, #267, #268: wait (infra's shared part, Boaz's word).
- #258/#268: Boaz, 1 January, in my chat: "3 and 4 (but 4 is case if 3), but we need to decide it can't jump any time what is the boundaries, in step in move ?" So: only the hidden faces that matter, none when none does. Counted on 120 cubes, Beginner, 119 pages: by page 62 changes, by piece (s.round) 23, by step 5 (but there 84% of the pages keep two or three... both side faces). I suggest: it changes only when a new piece begins (a new round), smoothly, never during the moves. Waits for his answer. Pictures: build/near.cjs.
- #257/#260 joined with infra's unfinished files (84fd25db2): local commit 3c63963af in the worktree scratchpad/try (not pushed). Works at 320, 390 he, 740x330; script.mjs right. When infra names its commit: merge it, take 3c63963af's changes to apps/beginner-3x3 only, version 1.42, notes, qa.py (shared tests of moves), QA.
