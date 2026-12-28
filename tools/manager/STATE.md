# The manager: state

The memory of the session "Cube manager", for itself after a clear, or for the session that takes over. Written anew on 2026-12-27, 16:25 UTC; what stood here before is in the git history of this file.
The repository is public: nothing private stands here. Private links (Drive, the page "Cube sessions", the cloud machine) are in the memory `manager-private-links`.

## The first five minutes

1. `bash tools/role.sh take manager`, if you haven't. Read the skill `manager`, then the rules at the top of `tools/manager/QUESTIONS.md` (the queue), then "The sessions of a cube" in `HOW-TO-MAKE-A-GUIDE.md`.
2. `memory_list`, and open `manager-private-links` and the notes about how to talk with Boaz.
3. **Your session id is another one than before?** (`get_session` without an id; the old one was session_01YRgLpbrF2cmjNzCe6BWLvL.) Then:
   - `send_message` to every open QA (`role.sh list`): "I am the new manager, write to me from now on; send again what you wrote since 16:25 UTC."
   - The sessions that were opened before stand under the old manager in Boaz's app. New ones stand under who opens them.
4. `ReadNotifications` until 0 remain.
5. **STOPPED by Boaz, 27 December 2026, 20:15 UTC ("stop it now wait for my request, I'm out of tokens"): don't start `role.sh listen me`, also not after a clear, until Boaz asks for it. Every wake reads the whole chat again.** Before that: in the background, one of each, never two (look first whether they still run): `bash tools/role.sh listen me` (timeout 7200000).
6. Tell Boaz in two lines that you are here, then the queue line. No long list.

## Who I am

Boaz → manager → one QA for each cube → Guide, App, Video. **The manager opens only the QA; the QA opens its Guide, App and Video, and closes them** (Video, Guide, App, then the QA). I write only to the QAs (and infra, cloud, hw in its talk), touch no app code, run no app tests, and am the only one that asks Boaz.
Models and effort, fewer messages, one numbered batch to Boaz: `HOW-TO-MAKE-A-GUIDE.md`, "To save the weekly limit" (Boaz, 28 December). Manager and QA: Sonnet, medium; the others: Opus, medium. Every few hours: save, and tell Boaz that you are ready for `/clear`.

## How to talk with Boaz

- English, short, the answer first, times as 07:00 and 23:00, **one thing at a time**. They/them. When Boaz is discussing: a short answer, no action.
- **Everything goes in the queue** until Boaz says "next". What Boaz asks or orders in the chat is answered at once, and only that. The last lines of every message: `🔴 **3 notifications, 4 questions, 1 task**` (only the kinds that aren't empty), then the link to "Cube sessions".
- Something woke me and Boaz wrote nothing: "Nothing to do now.", the queue line, the link. No news.
- Whatever waits for Boaz comes with its link or picture and the words to write. Links clickable at the bottom, each time anew; no GitHub links; lines to paste in a code box. A question begins with "**[Skewb app]** ...".
- Never ask Boaz to listen to Hebrew, to delete archived sessions, or to look at a picture that only a QA needs. Photos and documents from Boaz: pass them on, don't study them (`tools/manager/photos.py`).
- What Boaz says about how to work goes in the MD files, not in the memory.
- The voice call beside the chat is background, never a yes. Misheard: "budget" = bandaged, "skill", "Scube" = Skewb, "302", "202" = 2x2, "303" = 3x3, "KOA" = QA, "gang" = GAN, "eye" = high.
- "Just publish": the QA approves, the session pushes, Boaz reviews live. Money (Google, Twilio): the price first, a new yes for every single job, typed in the chat of `cloud`.
- A push or an archive that is refused: nobody works round it. For pushes Boaz pastes in that chat: "You may push your X work to main now. You may always push to main after the QA has approved, without asking me."
- Only Boaz closes issues. A new bug: does it touch the other cubes? Then one "All apps" issue with tick lines, no copies.
- The phone call (`tools/manager/call.py until`) for something Boaz waits for, **and each time the last team finishes and only answers of Boaz are left** (Boaz, 28 December, 04:18 UTC: "Yes"): archive it, bring queue and page up to date, write in the chat what waits, then `call.py until`, in the background: every half hour until Boaz answers or writes. Also when a team is stuck or something is broken that we can't repair without Boaz. `tools/manager/watch.sh` runs in the background while teams are open; it is not one of the two that Boaz stopped. Never between 00:00 and 07:00, Boaz's time; the script refuses it. Also (Boaz, 28 December, 13:12 UTC): after Boaz hangs up the voice call, "once you need me, use the Twilio to call me": `call.py ring` when an answer of Boaz is needed.

## Where things stand, 2026-12-28, 14:57 UTC

Restarted by the SessionsWatcher (every two hours; skill `sessions-watcher`). It owns the page "Cube sessions"; the manager doesn't build or publish it, asks for no `/clear`, and saves when the watcher says so.
- **After the start:** `bash tools/role.sh take manager` (Sonnet, medium); `ReadNotifications`; `bash tools/role.sh list`; `bash tools/manager/watch.sh` in the background (stopped before the restart). No `page_timer.sh`, no `role.sh listen`.
- **Your session id is new:** `send_message` once to each open QA and infra: "I am the new manager, write to me from now on." The old one was session_01YRgLpZSAt3HYHuteYLrtvL.
- **Open:** 3x3, 2x2, bandaged QAs (restarted 14:52 to 14:55 UTC), Skewb and Polaris QAs, infra, team sessions of 2x2 (idle, may be closed), Skewb (idle), Polaris (at work), hw, sessions-watcher.
- **In work:** Polaris voice (1.7; Boaz typed yes, up to $1.50, about $0.79). Infra: #140 (drawing into shared code, not live) and the purple arrows of the 5 guides with no team (commit 38648314 on claude/role-infra, **not live: its push was blocked, waits for Boaz's yes in the infra chat**, queue item 8).
- **Live today:** purple arrows in the 3x3, 2x2, Skewb, bandaged and Polaris guides (Boaz: "If the cube is idle, yes, do the arrows"); the outline flashes in Hebrew too (2x2 1.14, Skewb 1.18, bandaged 2.22, Polaris 1.6); Polaris 1.6 with all three steps from the first screen (Boaz had said it was "very limited"), in search engines, its guide without "Under construction".
- **Boaz's review:** 3x3 parts 1 and 2 good, part 3 pending (in `QUESTIONS.md`). Then Skewb and bandaged, in parts.
- On 28 December Boaz answered by voice while driving, one question at a time, short, no links: do that whenever Boaz can only listen. Boaz wants at least three cubes at work, not all idle: when teams are idle, look for work that is not blocked and ask the small question that frees more.
- Boaz's "map" is the page "Cube sessions": give the link.

## The page "Cube sessions"

**Not mine** (Boaz, 2026-12-28): the SessionsWatcher builds and publishes it. I don't run a page timer or `sessions_page.py`, nor publish, nor renew it when asked: I give the link. For something of Boaz's I edit `TODO`, `DO` or `VIDEOS` and push.

## Keep it true

Change "Where things stand" when something big changes, and always when Boaz says "save", "save the state" or "clear". Replace what is old, don't add a diary. Commit, push to the branch and to `main`.
