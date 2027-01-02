# The goal: every cube finished, app, guide and videos

Boaz, 2 January 2027, to the manager: "You job is to make all teams done why every time I get new list of open items the goal is all cubes video app and guide". "No more then 6 workers opus, so if team need only the app then there can be more than two teams don't count the infra". "You don't stop tests running". "Leave the 1 hour timer permanently to do this housekeeping". "Stop ask me about cost just do it".

## The finish line

Fixed on 2 January 2027. **It gets shorter, never longer:** something new that a team finds goes in an issue and waits for the next round; only a fault that breaks a live page, or Boaz's own word, adds a line here. A line is done when it is on the site, or the film in Drive, with the QA's yes: then `[x]` and the version.

**At most 6 workers on Opus at the same time** (App, Guide, Video, creator; a QA on Sonnet and infra don't count), in as many teams as that gives. In this order:

1. **Bicube 3x3: finished, 2 January**
   - [x] app 1.3: the loop lesson, the picture after the background (live, 2 January)
   - [x] "Launch position", "עמדת זינוק" (#316) in the text and the voice (1.4, 2 January)
   - [x] the drawn films with a voice (#252)
   - [x] the films with the realistic cube (#253), logo and descriptions (#216, #264): in Drive, 2 January
2. **2x2x3: finished, 2 January**
   - [x] app 1.2: the voice (#308); photos in uneven light better (#311 stays open: the worst light asks for new photos a little too often); the picture after the background
   - [x] the films with a voice, with the drawn cube (#310): in Drive, 2 January
3. **Skewb: finished, 2 January**
   - [x] the films with a voice (#315): in Drive, 2 January
   - [x] "Launch position" (#316): it never said "home gate", nothing to replace
4. **3x3: finished, 2 January** (Boaz, 2 January: "launch the 3x3 qa and 3x3 only and implement it", begun before the Skewb; App only)
   - [x] app: play with the cube (#279), live in 1.53, 2 January; the other cubes wait for his word
   - [x] app: lessons on the page of the guiding (#250), #316: nothing to change
   - [x] app: the lock and the tick travel with the piece (#276), 1.55
   - [x] guide: the picture with the numbers (#285), live 2 January
5. **Polaris: finished, 2 January**
   - [x] guide: no step repeats one sequence, so no picture with numbers (#285)
   - [x] app 2.9: the picture after the background; #316: nothing to replace
6. **2x2: finished, 2 January**
   - [x] app: the picture after the background (2.4); #316: nothing to replace
7. **Bandaged 5x5: finished, 2 January**
   - [x] app 3.2: the outlines to the last turn, checked (#280), #316
8. **Redi Barrel, the new cube** (Boaz, 2 January, 14:47: "Start the cube creator to crate design a new cube [...] Stop only in critical questions [...] if capacity allows start the team"; working name "New cube", role `new-cube-creator`)
   - [x] the plan, `tools/redi-barrel/PLAN.md`, issues, its QA (2 January)
   - [x] guide: live, 2 January; with realistic pictures (#325)
   - [ ] guide: Boaz's own fixes; the new one, by the leaflet's method, is live (2 January, 19:30)
   - [ ] app: 1.1 live, follows the new guide (Boaz, 2 January, 18:16: "ask qa to restart app to follow the new guide"); voice, photos (#330) and free play are missing
   - [ ] videos: **suspended** (Boaz, 2 January, 16:30); not started again before his word
9. **Big cubes: commutators and edge pairing** (Boaz, 2 January, 19:37: "create a team for communicators and edge pairing for bug cube this will be used as reference in the 4x4 and all other big cubes"; the source is his `cubesolve`, no new algorithm)
   - [x] the plan, `tools/big-cubes/PLAN.md`, issues #335 to #342, its QA (2 January)
   - [x] the guide, live 2 January, 20:58; its team is closed
10. **4x4, reduction method** (the same message: "Ask the cube creator to design abd write documents for nex cube 4x4")
   - [x] design and documents, `tools/4x4/PLAN.md` (2 January)
   - [x] his "Short one, start 4x4" (2 January, 20:14), its issues, its QA and Guide
   - [x] the guide, live 2 January, 21:17; its Guide is closed
   - [ ] the app (after the guide)
   - [ ] the videos (after the app)

**Only Boaz can do these; no team waits for them, and they don't keep a cube from being finished:** upload to YouTube, try a real phone, listen, photograph a puzzle (#309), close issues. They stand in his queue, once. "Play with the cube" (#279) in the other cubes is not part of this goal before his word.

## Every hour (the scheduled task "Hourly housekeeping of the cube teams"), and at every ring

1. `wake.sh take`; tick what is done here.
2. Look once at each team at work. Stuck, or waiting for an answer that the files give: ring it with the answer. A running test is never stopped.
3. **Done, or blocked: suspend it.** All its work goes on `main` first, also unfinished work, in a way that leaves the live page right (a new file that nothing loads yet, or behind a switch that is off; the QA says so). Check that `git diff --stat origin/main...origin/claude/role-ID` is empty, then `archive_session` and `role.sh free`. It starts again from its memory as a new session, or with `unarchive_session`.
   **Never a worker without its QA** (Boaz, 2 January 2027: "I don't want workers without qa"): the QA is opened first and closed last.
4. Fewer than 6 workers on Opus, and the next team's workers fit: open the next QA from the list, with its lines from here. Nobody stops for a question that isn't critical: the QA decides, and writes down what it chose.
5. Money: see below.
6. Nothing changed: end the turn with one line. Boaz hears what is finished, not a new list of what is open.

## Money

Boaz, 2 January 2027: "Stop ask me about cost just do it and add a category to queue "money", you approve qa request and add check balance at google and add to the queue the fact that used balance if you can".

- A QA asks the manager before a paid job: what, how many characters, the price. The manager says yes at once when it belongs to a line above, and the clips don't exist yet. Boaz isn't asked.
- After the job: one line in the queue, `q.py add money "[Cube] what, characters, price"`, and what Google's account shows, if it can be read. The tools speak only with `PAID_VOICE=CUBE:CHARACTERS` before the command: the manager gives the QA that number with the yes. Each run writes its line in the ledger by itself: `python3 tools/paid_voice.py month`. A test never speaks with the paid voice.
- Still his own yes: deleting, closing an issue, YouTube.
