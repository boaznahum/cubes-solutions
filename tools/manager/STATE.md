# The manager: state

The memory of the session "Cube manager", for itself after a clear, or for the session that takes over. Written anew on 2026-12-27, 16:25 UTC; what stood here before is in the git history of this file.
The repository is public: nothing private stands here. Private links (Drive, the page "Cube sessions", the cloud machine) are in the memory `manager-private-links`.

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
- Something woke me and Boaz wrote nothing: "Nothing to do now.", the queue line, the link. No news.
- Whatever waits for Boaz comes with its link or picture and the words to write. Links clickable at the bottom, each time anew; no GitHub links; lines to paste in a code box. A question begins with "**[Skewb app]** ...".
- Never ask Boaz to listen to Hebrew, to delete archived sessions, or to look at a picture that only a QA needs. Photos and documents from Boaz: pass them on, don't study them (`tools/manager/photos.py`).
- What Boaz says about how to work goes in the MD files, not in the memory.
- The voice call beside the chat is background, never a yes. Misheard: "budget" = bandaged, "skill", "Scube" = Skewb, "302", "202" = 2x2, "303" = 3x3, "KOA" = QA, "gang" = GAN, "eye" = high.
- "Just publish": the QA approves, the session pushes, Boaz reviews live. Money (Google, Twilio): the price first, a new yes for every single job, typed in the chat of `cloud`.
- A push or an archive that is refused: nobody works round it. For pushes Boaz pastes in that chat: "You may push your X work to main now. You may always push to main after the QA has approved, without asking me."
- Only Boaz closes issues. A new bug: does it touch the other cubes? Then one "All apps" issue with tick lines, no copies.
- The phone call (`tools/manager/call.py until`) for something Boaz waits for, **and each time the last team finishes and only answers of Boaz are left** (Boaz, 28 December, 04:18 UTC: "Yes"): archive it, bring queue and page up to date, write in the chat what waits, then ring at your wakes (`call.py ring` at the end of a round, never `call.py until`; skill manager, part F, 6) until Boaz answers or writes. Also when a team is stuck or something is broken that we can't repair without Boaz. `tools/manager/wake.sh wait` runs in the background while teams are open; it is not one of the two that Boaz stopped. Never between 00:00 and 07:00, Boaz's time; the script refuses it. Also (Boaz, 28 December, 13:12 UTC): after Boaz hangs up the voice call, "once you need me, use the Twilio to call me": `call.py ring` when an answer of Boaz is needed.

## Where things stand, 2026-12-28, 19:05 UTC

**Teams opened again,** 19:12 UTC, on Boaz's word ("start all tree", typed in the SessionsWatcher chat): the QAs of 2x2, 3x3, bandaged, Skewb, Polaris and infra under the manager; each QA opens its Guide, App and Video, also without work. Five Axis, cloud: not now. **Bandaged** shut down 19:26 UTC and reopened 19:31 UTC on Boaz's word, to try the start process; its team is up (19:34). **Polaris** tree shut down 19:33 UTC on "kill polaris tree": don't restart. Its #140 check is half done (23 of 55, noted on #140). Polaris QA alone started again 19:58 for that verdict (Boaz). **Bandaged and Skewb** shut down 19:43 UTC on "kill bandaged and Skewb trees": don't restart.
- **First pull main**, then `bash tools/role.sh take manager` (Sonnet, medium); `ReadNotifications`; `bash tools/manager/wake.sh take`; only then, with teams open, `wake.sh wait` in the background. No `page_timer.sh`, no `role.sh listen`. Look at `bash tools/role.sh list` for who is open.
- **Infra:** purple arrows of the five guides are live (f886d4fb). #140 (shared drawing, commit 54be90b4 on claude/role-infra): 2x2, 3x3, bandaged and Skewb QAs green, **only Polaris is missing**; app teams don't push to `apps/` until it is live. Then #207 (a voice clip that hangs), then "My cubes" (#140).
- **Polaris:** app 1.7 (voice) live, nobody has listened. #208: "My cubes" is cut off on a sideways phone, to be fixed after #140; **still to do:** ask the other app QAs whether theirs does the same. The hand is cut out of the photos (1870d253).
- **2x2:** Boaz decided in the app chat that the parity moves stay, one case, with a sentence why (#167, #197): guide, app (1.15 or 1.16) and video in work when ended. Film 3 was recorded again (4:32), realistic film ordered from hw. Nothing to YouTube.
- **Boaz's words of this evening:** the queue line counts long-term tasks; take the background queue before showing Boaz the queue; look up a role's id before a direct message, a message that doesn't arrive is a bug; 2x2 films good; full 3x3 video "beatiful"; 3x3 review D works; purple arrows look good.
- **The queue:** `QUESTIONS.md`. What stops a session stands under "Blocks others".
- On 28 December Boaz answered by voice while driving, one question at a time, short, no links: do that whenever Boaz can only listen. Boaz wants at least three cubes at work, not all idle.
- Boaz's "map" is the page "Cube sessions": give the link.

## The page "Cube sessions"

**Not mine** (Boaz, 2026-12-28): the SessionsWatcher builds and publishes it. I don't run a page timer or `sessions_page.py`, nor publish, nor renew it when asked: I give the link. For something of Boaz's I edit `TODO`, `DO` or `VIDEOS` and push.

## Keep it true

Change "Where things stand" when something big changes, and always when Boaz says "save", "save the state" or "clear". Replace what is old, don't add a diary. Commit, push to the branch and to `main`.
