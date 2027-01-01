Saved 2027-01-01 02:28 UTC, commit 8c0d91c4

# Memory of bandaged-3x3-tiles-planner (1 January 2027)
## Now
- Boaz: "No I'm raising you to most expensive model. When I say go yiu sync. Do you know what is sync". WAIT for his "go" in this chat; begin nothing before it. He changes the model himself; don't tell him to go back to Opus.
- CORRECTED by Boaz: "No you are confusing with check. Sync is that you check from the last commit in file what was changed and sync the capabilities list". So "go" = how-to-create-a-cube/SYNC-CAPABILITIES.md: lock (tools/capabilities-sync.py begin), the commits since "Last commit scanned", CAPABILITIES.md, mark, to main, end (free the lock). He said "you sync": in this session, on the model he sets. NOT CHECK-A-CUBE.md.
- He said earlier: "When discussing you do nothing just listen".
## What he asked before that (1 January), not finished, no change on main
1. "Please improve the capabilities file so next sync will fix all cubes. Check the other yes" 2. "Make tests for it"
His start of it: "The 3x3 app is very nice ... the source and destination pieces are highlighting during the move ... why was it skipped from this cube"
## Found (app 0.6)
- Cyan (the place) goes out at the first turn: marks() in src/guide.js, app.js go() passes marks(..., 1). On purpose ("a place has its shape only between two sequences"), but CAPABILITIES says yes (#9, #75): wrong. Test: 8 of 8 times gone. Pink stayed, 68 of 68 turns.
- Only one corner has pink in the loop, though five move (#3: "every piece that changes places has one"). Step 1 has no cyan at all.
- While a face turns, outlines on the floating hidden faces go out. CORRECTION to tell Boaz: the 3x3 and 2x2 do this too (draw.js, "!turning && M.length"), so it isn't a fault of this cube alone.
- "Only the guide's rules, read from its page; a check fails when its words change": says yes; the method is in src/engine.js, compared with model.py, not read from the page. I saw no check of the page's words; not searched to the end.
- Two "no" reasons are wrong: "it has no layers" (#1; its steps are named bottom and top layer) and "no such part" (#86; step 2.1.1 has "loop 1 of 2").
- #256 cell todo, but 0.6 has Back at the top of the ready cubes; does it stay while the list moves? no sticky seen in index.html for it. #261 cell yes, but the app's own comments.cjs says "not begun".
- The other yes cells: NOT all checked. qa.py was stopped in the middle; its first 13 parts were ok.
## Why a sync would miss it
- CHECK-A-CUBE.md step 3 and tools/cube-check.py believe every "yes".
## My idea, not built and not told to him in full
- yes only when a test proves it: a script goes through the list, and for each yes runs the test with the row's issue number in the app's test/comments.cjs; says OK, WRONG or NO TEST. The apps lack tests for many numbers. Then step 3 of CHECK-A-CUBE uses it.
- Draft apps/shared/test/outlines.cjs APP [CUBES] [live], on my branch only. Finished run only for bandaged-3x3-tiles (3 cubes). beginner-3x3 was stopped before a result; the other four never ran. It reads the marks handed to show(), not what is drawn (the Polaris hides some inside show).
- Done, on main: "sync" is always the capabilities list; a cube is never synced, only checked ("no sync cube only check"). Still waiting for his "go" to sync. #256 is now yes (app 0.7).
## After "go" (on Fable 5.2, Boaz set it)
- SYNC DONE: commits up to 976a492b scanned, no new line, marked on main (60b88a9c), lock free.
- Boaz stopped me: "Why are you looking and fixing cubes ?" A sync only reads commits and updates the list. No test runs on apps, no cells of cubes from my own looking.
- On my branch only, NOT on main, waits for his word: the rule "a yes must be proven" in CAPABILITIES.md, the two outline rows with their test and todo cells (Bandaged 3x3, Skewb cyan), the "guide's rules" cell todo, cube-check.py runs row tests, CHECK-A-CUBE step 3, a line in HOW-TO-MAKE-AN-APP, apps/shared/test/outlines.cjs.
- outlines.cjs results, 3 cubes each: 3x3 ok, 2x2 ok, Skewb cyan gone 23 of 32 (not looked at by eye), Bandaged 3x3 cyan gone 8 of 8; 5x5 and Polaris stopped before a result.
- How the wrong yes got in: the cyan and pink cells were yes before 0.6; the app session writes its own cells (b23fcf42 turned 25 cells to yes itself).
- Question open for him: the Tutorial's lessons (0.6), a line for all apps?
- Boaz: "You just need to collect features". A sync = collect the features of the commits as lines; no question about it, no checks. Added the line for the Tutorial lessons (on main). The branch extras stay on the branch; do not ask again.
- Boaz: "Commit and push all to main": done, the branch extras are on main now (rule yes must be proven, outline rows and cells, cube-check runs row tests, outlines.cjs). app-page-check has one old error, not mine: 3x3 app #263 is live, its cell must be yes.
