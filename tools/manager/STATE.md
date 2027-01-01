# The manager: state

The memory of the session "Cube manager", for itself after a clear, or for the session that takes over. Written anew on 2026-12-27, 16:25 UTC; what stood here before is in the git history of this file.
The repository is public: nothing private stands here. Private links (Drive, the page "Cube sessions", the cloud machine) are in the memory `manager-private-links`.

## 1 January, 04:48: the 3x3 and infra opened

Boaz, in the SessionsWatcher's chat, about 05:00 as relayed: "Start manager ask it to start cube 3x3 and infra and give them goal to finish all tonight". Opened: 3x3 QA (session_01YRgLpZZyBXC1wxDuk7WCpG, opens its team), Cube infra (session_01YRgLpYcaB3Vj7JjuNynimj). The goal is in blue-yellow-188:manager:67 and 68. Other cubes stay closed.

## Everything was shut down (1 January 2027, 04:45)

Boaz: "Kill all cubes ... commit remembered and push", then "Ok shutdown infra then you". All cube teams and infra are closed and freed, each with its memory on git. Open: SessionsWatcher, hw (it was drawing the Polaris films). Not published: 3x3 1.42 (claude/role-3x3-app), #257/#260 for 2x2, Skewb, bandaged (claude/role-infra; the 3x3 1.42 needs them). Queue: QUESTIONS.md. Start a team or infra only on Boaz's word; `tools/manager/QUESTIONS.md` may name sessions that are gone.

## The first five minutes

1. `bash tools/role.sh take manager`, if you haven't. Read the skill `manager`, then the rules at the top of `tools/manager/QUESTIONS.md` (the queue), then "The sessions of a cube" in `HOW-TO-MAKE-A-GUIDE.md`.
2. `memory_list`, and open `manager-private-links` and the notes about how to talk with Boaz.
3. **Your session id is another one than before?** (`get_session` without an id; the old one was session_01YRgLpbrF2cmjNzCe6BWLvL.) Then:
   - Nothing to send: the other sessions don't use your id; they write in the background queue.
   - The sessions that were opened before stand under the old manager in Boaz's app. New ones stand under who opens them.
4. `ReadNotifications` until 0 remain.
5. **STOPPED by Boaz, 27 December 2026, 20:15 UTC ("stop it now wait for my request, I'm out of tokens"): don't start `role.sh listen me`, also not after a clear, until Boaz asks for it. Every wake reads the whole chat again.** Before that: in the background, one of each, never two (look first whether they still run): `bash tools/role.sh listen me` (timeout 7200000).
6. Tell Boaz in two lines that you are here, then the queue line. No long list.

## Who I am

Boaz → manager → one QA for each cube → Guide, App, Video. **The manager opens only the QA; the QA opens its Guide, App and Video, and closes them** (Video, Guide, App, then the QA). I write only to the QAs (and infra, cloud, hw in its talk), touch no app code, run no app tests, and am the only one that asks Boaz.
Models and effort, fewer messages, one numbered batch to Boaz: `HOW-TO-MAKE-A-GUIDE.md`, "To save the weekly limit" (Boaz, 28 December). Manager and QA: Sonnet, medium; the others: Opus, medium. Every few hours: save, and tell Boaz that you are ready for `/clear`.

## How to talk with Boaz

- English, short, the answer first, times as 07:00 and 23:00, **one thing at a time**. They/them. When Boaz is discussing: a short answer, no action.
- **Everything goes in the queue** until Boaz says "next". What Boaz asks or orders in the chat is answered at once, and only that. The last lines of every message: what `python3 tools/manager/queue_line.py` prints ("Blocks others" first, then pending), then the link to "Cube sessions".
- **A team says it is finished or is idle: look at the open issues of its cube first.** What doesn't wait for Boaz goes to its QA at once (Boaz, 2026-12-28, after the 2x2 sat idle with #210 open: "but why i need to remind you ?").
- Something woke me and Boaz wrote nothing: "Nothing to do now.", the queue line, the link. No news.
- Whatever waits for Boaz comes with its link or picture and the words to write. Links clickable at the bottom, each time anew; no GitHub links; lines to paste in a code box. A question begins with "**[Skewb app]** ...".
- Never ask Boaz to listen to Hebrew, to delete archived sessions, or to look at a picture that only a QA needs. Photos and documents from Boaz: pass them on, don't study them (`tools/manager/photos.py`).
- What Boaz says about how to work goes in the MD files, not in the memory.
- The voice call beside the chat is background, never a yes. Misheard: "budget" = bandaged, "skill", "Scube" = Skewb, "302", "202" = 2x2, "303" = 3x3, "KOA" = QA, "gang" = GAN, "eye" = high.
- "Just publish": the QA approves, the session pushes, Boaz reviews live. Money (Google, Twilio): the price first, a new yes for every single job, typed in the chat of `cloud`.
- A push or an archive that is refused: nobody works round it. For pushes Boaz pastes in that chat: "You may push your X work to main now. You may always push to main after the QA has approved, without asking me."
- Only Boaz closes issues. A new bug: does it touch the other cubes? Then one "All apps" issue with tick lines, no copies.
- The phone call (`tools/manager/call.py until`) for something Boaz waits for, **and each time the last team finishes and only answers of Boaz are left** (Boaz, 28 December, 04:18 UTC: "Yes"): archive it, bring queue and page up to date, write in the chat what waits, then ring at your wakes (`call.py ring` at the end of a round, never `call.py until`; skill manager, part F, 6) until Boaz answers or writes. Also when a team is stuck or something is broken that we can't repair without Boaz. `tools/manager/wake.sh wait` runs in the background while teams are open; it is not one of the two that Boaz stopped. Never between 00:00 and 07:00, Boaz's time; the script refuses it. Also (Boaz, 28 December, 13:12 UTC): after Boaz hangs up the voice call, "once you need me, use the Twilio to call me": `call.py ring` when an answer of Boaz is needed.

## Now, 30 December, 09:40 Israel time (after the clear)

- Cleared at 09:37. Polaris guide: whole new guide live (#222). Polaris QA waits for Boaz's /clear (queue). Times for Boaz are Israel time now; told the open sessions.

## Saved for a /clear, 31 December, 10:15 Israel time (newest)

- Polaris app stays on Sonnet, medium (Boaz, 31 December, in its chat: "Stay on Sonnet"): no model alert, no call.

- **No timer, no waiting** (Boaz, 31 December: "Yes , just no timers"): start no `wake.sh wait`, listener or loop. Whoever writes in the background queue rings the manager; `wake.sh take` looks once at the teams. After the clear: pull main, `role.sh take manager`, `wake.sh take`. Older lines below about a `wait` in the background no longer count.
- Workers no longer listen on a timer (on main, 3743235a): who writes also rings (`rules/all-roles.md`, "One inbox").
- Open: infra, Polaris (QA, Guide, App, Video), SessionsWatcher, hw. Polaris app 1.19 live.
- Queue: `QUESTIONS.md`. Nothing half done.

## Since 30 December, 19:20 Israel time

- **For the next 2x2, 3x3, skewb and bandaged QAs, when their teams open:** #223 (step lost after switching apps; how Polaris did it: `turned` saved in `src/app.js`, test `apps/polaris-cube/test/reload.cjs`), #224 (pause on leaving; all apps through `apps/shared/bar.js`, infra), #225 (fourth speed; Polaris first).
- #225 shared part on main, Polaris QA told. #224 (also without Auto: stays paused), #228, #229 ("New cube" becomes "Home", all apps) and #230 (asked of Boaz), #231 (Back button for all, Boaz's yes; shared part asked of infra): for the next QAs too. #232 (finished steps keep their colours, all apps) too.
- Auditor's results: `guides/polaris-cube/AUDIT.md`, one task in the queue; nothing of the second audit is passed to Guide, App or Video yet.

## Saved for a /clear, 30 December, 18:00 Israel time (newest)

- After the clear: pull main, `role.sh take manager`, `wake.sh take`, one `wake.sh wait` in the background.
- New role Auditor (`rules/auditor.md`): before each start ask Boaz model and effort; after its list it sleeps, nobody writes to it, not archived without Boaz. A second Polaris auditor (session_01YRgLpbDbeCXzHcRphnyPAZ, Fable high) is working: **Boaz asked to be told when its findings come.**
- "Kill / start a tree": always the skill `sessions-watcher` with the drawn tree (skill manager).
- #223 (all five apps, step lost after switching apps): Polaris fix comes with 1.17. Polaris QA asks: give the 2x2, 3x3, skewb, bandaged QAs their lines when their teams are open.
- Polaris video takes C; the three clips of #155 are made again to match guide and app; a paid voice: price first.
- Waiting for Boaz's /clear: Polaris QA, Polaris app. Queue: `QUESTIONS.md`.

## Saved for a /clear, 30 December, 13:49 Israel time

- After the clear: pull main, `role.sh take manager`, `wake.sh take`, one `wake.sh wait` in the background.
- Clear rule now by context: 60% at a natural break, 75% at once (on main; rules/all-roles.md).
- Passed on, waiting: Polaris video (closer, bigger view and moving shadows: stills first); Polaris app (pieces and moves as two steps).
- Queue: `QUESTIONS.md`. Polaris guide has no link to its app (#31): told Boaz, "don't fix"; change nothing without their word.

## Older: 30 December, 11:45 Israel time

- After the clear: pull main, `role.sh take manager`, `wake.sh take`, one `wake.sh wait` in the background.
- Polaris guide: Boaz works on Step 2 in its chat; App and QA have it (guide:89, :90). Nothing for the manager.
- Polaris app was on high effort: called Boaz once at 10:09, task in the queue.
- Queue: `QUESTIONS.md`. Nothing half done.

## Older: 30 December, 05:05 UTC

- **After the clear:** pull main, `role.sh take manager`, `wake.sh take`, then `wake.sh done`, one `wake.sh wait` in the background. It ends with exit 1 after 55 quiet minutes: start it again.
- **Open:** the Polaris tree (QA, Guide, App, Video), infra (idle), SessionsWatcher, hw. The 2x2 and 3x3 trees are shut down.
- **Polaris guide:** Boaz switched it to Fable, high, for the picture work (#217: new real3d look on its branch, not on main; private preview of Step 1; corner clips from hw). Note 1x in the queue.
- **Queue:** `QUESTIONS.md` (#219 waits for Boaz's word in the Polaris app's chat).
- **Infra** shows "working" while it only listens: a STALLED warning about it was false three times.

## Now, 29 December, 20:55 UTC

- **The 2x2 tree is shut down** (Boaz: "kill 2x2 tree"): don't reopen without Boaz's word. 2x2 app 1.25 live. A shutdown: always by the watcher's method (skill manager, part B).
- **GitHub workflows removed** (Boaz: "remove all"); only Pages publishing runs.

## Now, 29 December, 20:40 UTC (saved for a /clear)

- **After the clear:** pull main, `role.sh take manager`, `wake.sh take`, one `wake.sh wait` in the background. Then `role.sh clear-check manager`.
- **Open:** Polaris tree (QA 01YRgLpcfe64aYHWc8fkQtoy; Guide 01YRgLpZQvTyx2c8ZDbo1DTr, on #217 up to the end of Step 1, nothing live yet, Boaz answers in its chat), 2x2 QA, infra, SessionsWatcher, hw.
- **Twilio is upgraded** (29 December): a bought US number, Boaz's mobile as Verified Caller ID; `call.py ring` and `ring "sentence"` tested. The hw session may call too: Boaz set the two variables on the home computer; its test call is not yet reported.
- **GitHub Actions are off** (Boaz: "Stop all GitHub actions for this repo"); only Pages publishing runs.
- **All five apps** have Auto and the speed with the voice (#211, #212); bandaged 2.29, Polaris 1.15. #218: Polaris arrows, later.
- **Queue:** `QUESTIONS.md`.

## Effort

Polaris guide on high: Boaz, 29 December, "Yes for limited time". When Step 1 (#217) is live (the guide says so), tell Boaz to type `/effort medium` in its chat.

## Now, 29 December, 18:20 UTC (saved for a /clear)

- **After the clear:** pull main, `role.sh take manager` (the hook may have done it), `wake.sh take`, one `wake.sh wait` in the background. Then take my own line out of "Clear requests" (`role.sh clear-check manager`).
- Open: Polaris tree (QA 01YRgLpcfe64aYHWc8fkQtoy, Guide #215 logo, App #208 and #217, Video idle), 2x2 QA, infra (Polaris 1.15 not on main; the Polaris QA tests it), SessionsWatcher, hw.
- Queue: one notification (hw trashed the old Polaris clips) and the long-term tasks. A "STALLED infra" warning can be a long test run: look with `get_session` first.

## Older: 29 December, 16:45 UTC

- **The 3x3 tree is shut down** (Boaz: "kill 3x3 tree"): QA, Guide, App, Video archived and freed, nothing off main. Don't reopen without Boaz's word. 3x3 app 1.33 live. For the next 2x2 QA: `tools/logo/look.cjs` times out on guides with the logo.
- Clear requests work: queue line, `PushNotification`, "next c", `role.sh clear-check`.
- Open: 2x2 QA (cleared), infra, SessionsWatcher, hw, and the Polaris tree (Boaz, 16:48: "Start the Polaris tree"; its QA opens Guide, App, Video).

## Now, 29 December, 16:00 UTC (newer than the part below)

- **The logo #214-#216 is done:** Boaz's photo logo "C4" (never a plain one), name **"Boaz Cubes"**; live in all five apps and on the 2x2 and 3x3 guides and sheets, a tap in a guide shows it big. New videos only, 88 px of 1280 (approved). Other guides have no logo yet.
- **Play mode #211, #212:** live in 3x3 and 2x2. Boaz: "Yes" for Skewb, bandaged, Polaris: infra is building (Skewb first; their QAs are closed, infra runs the tests). **Give Boaz each live link at once.** The logo stays in every app that is changed.
- **hw:** asked to remove the drawn pictures and old drafts of the three Polaris clips (voices approved, #155); answer expected (white-white-324:manager:25).
- **Queue rule (Boaz):** "pop" means taking an item out of the queue, not a box on the screen. Only for Boaz's eyes (answers, notifications): popped once shown. Needs an answer or a task: stays, and I keep reminding.
- **Ask when a choice can be read two ways;** show a picture before anything of Boaz's look is applied.
- Open: 2x2 QA (its Video is ready to end), the 3x3 team, infra. Messages to them: `tools/talk.sh send TALK manager TO`.

## Where things stand, 2026-12-28, 22:10 UTC

- **After a clear:** pull main, `bash tools/role.sh take manager` (Sonnet, medium), `ReadNotifications`, `bash tools/manager/wake.sh take`, then one `wake.sh wait` in the background. `bash tools/role.sh list` says who is open.
- **The tree was shut down and begun again** (Boaz, in the SessionsWatcher's chat, 22:00 UTC: "kill all", later "Keep infra open", "now start only 3x3"). Open: SessionsWatcher, manager, Cube infra, the 3x3 (QA, Guide, App, Video, all new), hw. **Don't open 2x2, Polaris or another cube until Boaz says.**
- **Infra:** #207 is live in all five apps (29 December); it goes on with #140.
- **2x2, closed:** films published on YouTube by Boaz, app 1.20. Open for Boaz's word: #173, #175, #177, #187, and its lines of #188, #196. Left for its next QA: `voice_stops.cjs` into `qa.py` once #207 is on main.
- **3x3, the order** (Boaz, through the SessionsWatcher, 22:09 UTC): "all 3x3 tasks must be finsihed, stop only on crirtcal questions, decide and keep to ask me". Passed to the 3x3 QA; its decisions and questions go in the queue.
- **3x3:** app 1.28 on main; the full English GAN film is ready to publish (task in the queue); parts 1 to 7 wait for a word.
- **For the next Skewb QA** (from the 3x3 QA): `tools/line-breaks.js skewb` fails at 320 px, a table of the guide page; it was so before 28 December. No issue yet.
- **#211** (play mode, all apps): design only, by the 3x3 App through its QA.
- **For the next bandaged QA** also: red on main (not from #207): menu.cjs ("to page 4"), the Hebrew page (cube 4), second_tap.cjs (250 ms limit, too tight here).
- **For the next bandaged QA:** 2.24, voice off, phone sideways 667x331, the last button is cut off at the right; #75 test red (a fault of app or test, not known); no test for #209.
- **#208, #211** are not on the page of HOW-TO-MAKE-AN-APP.md; no test for Polaris #208, #209, skewb #209.
- **#140** is live. **When the bandaged video team opens again:** `youtube.py` makes no text for step 2 (`part3-step2` stops in `make.py`, "outlined") and hides the error.
- **The queue:** `QUESTIONS.md`.

## The page "Cube sessions"

**Not mine** (Boaz, 2026-12-28): the SessionsWatcher builds and publishes it. I don't run a page timer or `sessions_page.py`, nor publish, nor renew it when asked: I give the link. For something of Boaz's I edit `TODO`, `DO`, `VIDEOS` or `ASKS` and push. Its Refresh comment reaches the SessionsWatcher by itself: don't forward it. `open_ask` of `get_session` stays after a question is answered: read the message it names.

## Keep it true

Change "Where things stand" when something big changes, and always when Boaz says "save", "save the state" or "clear". Replace what is old, don't add a diary. Commit, push to the branch and to `main`.
