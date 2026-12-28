---
name: manager
description: Give this session its role, start a role again after a clear or in a new session, or end the sessions of a cube cleanly and begin them again. Use it whenever Boaz says "manager", "role", "roll", "you are the 3x3 QA" (or app, guide, video, of any cube), "you are the manager", "restart the session", "prepare to shut down", "end the sessions of the 3x3", "go on" in a session that was cleared, "who are you", "which sessions are there", "session list", "session status", or anything like it.
---

# The roles of the sessions

Boaz, 2026-12-27: sessions are known by a **role id**, not by a branch, and Boaz remembers no ids: **you ask, with buttons.** The tool is `tools/role.sh` (its first lines explain it). Rules: `HOW-TO-MAKE-A-GUIDE.md`, "The sessions of a cube".

First: `bash tools/role.sh who` (nothing printed = this session has no role yet) and `bash tools/role.sh list`.

**What does Boaz want?** If the words say it ("you are the 3x3 QA", "end the 3x3"), don't ask. Else ask once, with buttons:
"What shall I do?" → **Take a role** · **End the sessions of a cube** (and start them again) · **Start the sessions of a cube** · **Close idle sessions** (part F)
"Show all roles" and "prove it" Boaz types, or you do it by yourself when it helps.

## A. Take a role (a new session, or after a clear)

**First, your model and effort** (Boaz, 2026-12-28): `get_session` without an id. Manager and QA: Sonnet, medium; Guide, App, Video and infra: Opus, medium. Wrong: do nothing else, tell Boaz in one line which `/model` and `/effort` to type, and wait. All these rules: `HOW-TO-MAKE-A-GUIDE.md`, "To save the weekly limit".

1. **Which role?** Said already: go on. This session has a role already (after a clear): that one, no question. Else two questions in one window: the cube (3x3 · Bandaged 5x5 · Skewb · Polaris) and the job (QA · App · Guide · Video). For manager, infra and cloud Boaz types it under "Other".
2. `bash tools/role.sh take 3x3-qa`, and do everything that it prints.
3. "Not taken": tell Boaz why in one line. If a session still has the role, ask with buttons: "Did you end the old one?" → **Yes, take it** (`--anyway`) · **No**. Never `--anyway` without that yes.
4. Tell Boaz in two lines: who you are, and what you go on with. Then work as the role says.
5. **The manager** also does "The first five minutes" of `tools/manager/STATE.md`. Boaz says "save all, I want to start a new session": bring `STATE.md` and `QUESTIONS.md` up to date, push them to `main`, `role.sh down < memory.md`, `role.sh free manager`. Then Boaz types `/clear` in the same chat, or opens a new one, and writes "You are the manager".

## B. End the sessions of a cube

Run by the manager. Another session tells Boaz to say it to the manager, or does only step 2 for itself.

**The order: Video, Guide, App, and the QA last** (Boaz, 2026-12-27: "the order is video, guide, app, then the QA"), one after the other: the next is closed only when the one before is archived. **The QA ends its own team** (it opened it, part C): it sends each one the message of step 2, reads its last message, archives and frees it. Then it gets ready itself, tells the manager, and the manager ends the QA. A team that the manager opened itself (before 2026-12-27, 14:48 UTC), or a QA that is closed: the manager does it for each, in the same order. An archive is refused: nobody goes another way round it; the manager asks Boaz.

**One session or a group: every one of them updates its status in its own chat, as its last message** (Boaz, 2026-12-27: "when I asked to shut down someone or a group they all should update the status, fix the skill"). Boaz opens the chat and reads that message; what the page or the manager says doesn't replace it.

- It holds for every shutdown: one role, a cube, "all closed sessions", an idle one (part F).
- **A session that is closed already is no exception.** Its last message is old or not in the form of step 2, point 5: `unarchive_session`, then `send_message`: "You have ended and stay ended. Take no role, start no listener, change nothing. Check with `git diff --stat origin/main...origin/claude/role-ID` and write only your new last message:" and the form. Read it, then `archive_session` again.
- **What it says must stay true.** Something of it changes after the closing (its last bit goes on main, say): let it write a new one, the same way.
- Order: the message is there and right (`list_events`, kinds `result`), then `archive_session`, then the page "Cube sessions".

1. **Which sessions?** If Boaz didn't say it: ask in the chat.
2. Tell the QA first what comes, so that it gives out no new work. Then each session of that cube, in the order above, gets this message (`send_message`, its id is in `role.sh list`; **refused, for whatever reason, or no answer in 10 minutes: at once `tools/talk.sh send` in its talk**, without asking Boaz and without a box to paste, Boaz, 2026-12-27):

   > From the manager: Boaz wants to end the sessions of CUBE and start them again. Prepare to shut down now. You are the role ID.
   > 1. Stop at a clean point and begin nothing new. Stop what runs in the background, **but not `role.sh listen`: keep it running until you are archived.**
   > 2. Commit everything, on whatever branch you are; then `git fetch origin main && git merge origin/main`.
   > 3. `bash tools/role.sh down < memory.md`: it pushes your work to the branch of your role, keeps your memory for the next one, and says that you are ready. In the memory: what is in work and how far, what waits for whom, how to test, what was tried and didn't work, what Boaz said that stands nowhere else. Files that are only in your container: how to make them again. Short, and nothing private: the branch is public.
   > 4. **Nothing may be left that is not on main** (Boaz, 2026-12-27: "not on main is not empty"): `git diff --stat origin/main...HEAD` is empty. Finished and small: push it now, after the QA's yes. Old pictures and trials that nobody needs: take them off the branch. Half done: it isn't ready; write NOT READY and what is missing.
   > Also: **every issue of your work says how it stands today** (Boaz, 2026-12-27: "I hope before session is closed it updates the issues"): what is live, what waits for Boaz, the right label; an older comment that is no longer true gets a new one after it.
   > 5. Your last message, in your own chat, has this form:
   >    **READY FOR SHUTDOWN** (or **NOT READY**, and why)
   >    Not on main: nothing.
   >    In work: nothing.
   >    For Boaz to look at, any time, it doesn't stop the closing: #7, #8.
   > "this session has no role": first `bash tools/role.sh take ID`. Answer me only if it can't be done.

3. `bash tools/role.sh ready CUBE` in the background: it ends when all are ready. Look at the list: is each memory there, and good enough for somebody who knows nothing?
4. Each one must have written its status, in the form of step 2, point 5, as the last message in its own chat; read it with `list_events`. Missing, or not true any more: it writes it again, before anything is closed. Approved work is on `main`: `git diff --stat origin/main...origin/claude/role-ID` must be empty; something there: not ready, however small, and it is not closed. Tell Boaz that all are ready, and ask for the "go" to end them. Only after it: `archive_session` and `bash tools/role.sh free ID` for each, in the order above. Boaz has said "shut it down" for this cube already: that was the go. The server refuses one ("trusted device"): only Boaz can archive that one, in the app (⋯, Archive); give the link, and `free` it after.
5. Start the cube again: part C.

**A session that is open always listens to the git inbox** (Boaz, 2026-12-27: "If it's blocked by Claude or Anthropic, it should be used the Git inbox. Why I need to repeat it again and again?"). On that day the manager's own text told the bandaged App and Guide to stop listening, and Boaz hadn't archived them: they were open, `send_message` was refused, and the inbox reached nobody. So the listener ends only with the session.

## C. Start the sessions of a cube

After part B, or when Boaz says "start the 3x3". Boaz opens no session (2026-12-27: "it is part of the skill"). **The manager opens only the QA; the QA opens its Guide, App and Video** (Boaz, 2026-12-27: "the manager asks the QA to create its sessions, not you"). So each session stands under the one that leads it, also in the list of the Claude app: a session belongs for good to the one that made it.

1. `bash tools/role.sh list CUBE`. A role that has no session gets one **when its work begins**: the QA always, Guide, App and Video only if there is work for them now. A session that only waits takes one of about 20 places, and Boaz then gets the warning "too many tasks" (2026-12-27). Never a second session for a role that is "working".
2. **The manager:** `create_session` for the QA, **always with `model: "sonnet"` and `effort: "medium"`** (Boaz, 2026-12-28; the rules "To save the weekly limit" in `HOW-TO-MAKE-A-GUIDE.md`, "The sessions of a cube"): this repository, the title of the role ("3x3 QA"), and as prompt only the sentence "You are the 3x3 QA". Is the QA there already: nothing to open. Then write to it which of its team have work now, and that it opens them itself.
3. **The QA:** when it has its role, `create_session` for each of its team that has work, also with `model: "opus"` and `effort: "medium"`: this repository, the title of the role ("3x3 app"), as prompt only "You are the 3x3 app" (guide, video). Then it sends the manager the links in one message. A start is refused: it tells the manager, who makes a place (part F). The manager doesn't open them in its stead.
   Then the manager gives Boaz the links to all of them, tappable, each on its own line.
4. Look at `role.sh list CUBE` until every role is "working" with its new session, and until each has reported: the QA to you, the others to the QA in the talk. Then the proof, part D.

## D. The proof that they reach each other

After every start of a cube, or when Boaz asks (Boaz, 2026-12-27: "the skill need to prove that"). A word goes manager → QA → App, Guide, Video → hw, and comes back with a number that only hw knows.

1. `bash tools/role.sh proof 3x3` gives a new WORD. Send the QA:

   > From the manager: a proof that you all reach each other, wanted by Boaz. The word is WORD.
   > 1. Write in your talk, for app, guide and video: "Proof WORD. Everybody: answer here with WORD. App and Video also: write to hw in white-white-324, under your name there: `For hw: proof WORD, please answer with one line: WORD, my name here, a number of your own.` When hw has answered, write its number here."
   > 2. When all have answered, send me the word, and hw's number for App and for Video. Don't send what you haven't read there yourself. After 10 minutes: say who is missing.

2. `bash tools/role.sh proof 3x3 WORD` shows each link, "yes" or "NO". The QA's numbers must be the ones that stand in hw's file: that proves the way back to you.
3. Show Boaz the table. A "NO": find the cause (session asleep? listener off? computer at home off?), repair it, a new word. The Guide orders nothing from hw, so it has no line there.

## E. Show all roles

**The page is the SessionsWatcher's** (Boaz, 2026-12-28; skill `sessions-watcher`): the manager builds and publishes it no more. Asked for the session list: give the page's link. The rest of this part (the page, the ten-minute look, "Refresh") is the watcher's.

`role.sh list` as a small table for Boaz: role, working or ready or nobody. No ids of sessions, no branches.

**"Session list", "session status", "which sessions are there", "what is everybody doing"** (Boaz, 2026-12-27: "when asked session list update the artifact"): the manager brings the page **"Cube sessions"** up to date and gives its link, no table in the chat.

1. Look: `bash tools/role.sh list`, `list_sessions`, the newest messages of the talks.
2. `tools/manager/sessions_page.py`: change `ROWS`, `OTHERS`, `OLD` and `TODO`; the time is written by itself. "For you" only when Boaz must answer in that very chat: it looks like a link and opens the chat (Boaz, 2026-12-27). A session that has finished everything is "Idle". One that has work left but can't go on is blocked, never "Idle": **yellow "Blocked by you"** (state `blocked`) only when it waits for Boaz, **blue "Blocked by others"** (state `held`) when it waits for another session (Boaz, 2026-12-28). Its text begins with what blocks it: "Blocked by your yes to ...". **Blocked by a session that is not working is a bug** (Boaz, 2026-12-28): at every look, check that the session waited for really works (its last events, not only the page); it doesn't: get it going at once (Boaz, 2026-12-27: "don't say idle, say blocked"); say it so in the chat too. **The sticker says by whom** (Boaz, 2026-12-28: "Cube sessions map say by whom blocked"): "Blocked by you", or "Blocked by infra", "Blocked by 3x3 app" from `BY` in the script. **Blocked by Boaz: make it easy** (Boaz, 2026-12-27: "It should be easier for me when I block on something to see what I can do"): an entry in `DO` with the question, a button for each thing to open, and the words to write; the yellow sticker jumps there. The same three things stand in the chat whenever you say that something is blocked. Private links go in `links.json` beside the made page, from the memory "private links", never in git. **Deleted sessions** (Boaz, 2026-12-27: "some of the deleted session are still shown as archive"): Boaz deletes some at any time, and nobody tells you. At each press on Refresh, and once an hour, call `list_sessions` with limit 100, then `python3 tools/manager/sessions_gone.py`: it names the rows of sessions that are gone or have another state. **A session that waits for a permission** (Boaz, 2026-12-27: "Why the video creation was blocked and I didn't know?") can't write that itself, and no message comes to you. At each ten-minute look and each Refresh call `get_session` for every open session, the home computer (`video-creation-hw-server`) first: `status_bucket` BLOCKED means that it waits for a person. Look with `list_events` what it asks; if only Boaz can answer it in that chat, make its sticker "For you" (red) and put it first among the notifications of the queue, with the link to the chat and what the command does. **All videos** (Boaz, 2026-12-27: "How I get a quick access to all videos?"): the button "Videos" on the page jumps to `VIDEOS`, the newest version of every video, by cube. When a new video or a new version is ready, put it there at once; its Drive link goes in `links.json` and in the memory "private links", not in git. A review stands in `TODO`. A session that you have archived is **"Archived"** (Boaz, 2026-12-27: "change the state for archived"; before: "Ready to delete"), a link to its chat; look with `get_session`, `session_status` must say ARCHIVED. One that has ended but is not archived is "Idle", never "Archived". It stays so until Boaz has deleted it (`get_session`: not found); then "Closed". Older ended ones stand in `OLD`.
A session just opened has written no model yet, and the page says "not checked": build the page when it has reported its role, not when you open it (Boaz, 2026-12-28).
3. `python3 tools/manager/sessions_page.py OUT.html`, then `node tools/manager/sessions_shot.cjs OUT.html OUTDIR` when the look has changed.
4. Put it on **the same artifact** (`publish_files` with its slug and `base_version`), so the link stays. The slug is in the manager's memory, with the other private links, never in git.
5. In the chat: how many work, wait, need Boaz and are closed; the link at the bottom.

**STOPPED by Boaz, 27 December 2026, 20:15 UTC ("stop it now wait for my request, I'm out of tokens"): start neither `page_timer.sh` nor `role.sh listen me`, also not after a clear, until Boaz asks for it. Every wake reads the whole chat again.**

**Every ten minutes, without being asked** (Boaz, 2026-12-27: "update the artifact every ten minutes and make sure it is always available for me"):

- `bash tools/manager/page_timer.sh` always runs in the background (timeout 7200000), beside `role.sh listen`; one of each, never two. After a clear or a restart: start both again.
- **The script looks every ten minutes, not you: that costs no tokens** (Boaz, 2026-12-27: "you can create a script that does it, so it won't cost tokens"). It wakes you only when a role changed (taken, free, ready to end) or an app has a new version on `main`, and once an hour for what a script can't see: a session that waits for a permission, a deleted session. Then: correct the rows, points 2 to 4, start it again. A message of a session or Refresh wakes you as before; correct the page then too.
- **Never ask Boaz to delete archived sessions,** not as a task, a question or a reminder (Boaz, 2026-12-27: "Don't give me a task to delete archive. They don't bother me"; they don't appear in the app).
- **The button "Refresh"** (Boaz, 2026-12-27) sends you a comment on the artifact, which wakes this session, with the name of the thread. Look at everything at once, points 1 to 4, also when nothing changed (then only the time is new: that is the answer), and mark the thread resolved (`resolve_comment`). The artifact must keep its declaration `{"comments": {}}` (`declare_capabilities`); `publish_files` keeps it.
- Such a turn is not news for Boaz: one line in the chat at most, with the queue line.
- The page is always at the same address, and it is pinned in Boaz's sidebar on claude.ai. Its link stands at the bottom of every message to Boaz that reports something.

## F. Places: only so many sessions run at once

Seen on 2026-12-27: with about 20 cloud sessions open, a new one is made but not started ("its start was refused for a limit").

1. **An idle session is closed, without asking Boaz** (Boaz, 2026-12-27: "shutdown any idle"). Idle: nothing in work, nothing running, it only listens or waits for an answer. Look for them before you start a team, and when a start was refused. Its memory brings it back in a minute.
2. The message of part B, step 2, with this in front: "If something is in work or running at this moment, don't shut down: answer me in one line what it is." Only a session that is itself "ready to end" is closed; no "go" from Boaz is needed for these. Look first: the memory is there, nothing of the branch is missing on `main`, and the last message in its chat is the status of part B. Then `archive_session`, `role.sh free ID`.
3. Stay open: you, `hw`, and the QA of each cube that is in work.
4. **When work comes for a closed role, start it again** (part C, for that role alone) before anybody writes to it: a QA you, one of its team its QA. Tell the QA which of its team are closed.
5. A session that was made but not started: don't make a second one. When there is a place, send it one message; it starts, with its first prompt.
6. **The last team is closed, no cube is in work, and there are still things that wait for Boaz: ring Boaz's phone, every half hour until Boaz answers or writes:** `python3 tools/manager/call.py until`, in the background (Boaz, 2026-12-28: "Yes"). First the queue, the page and a message in the chat that says what waits. **Ring also when a team is stuck or something is broken, and we can't repair it without Boaz** (Boaz, 2026-12-28: "if something is broke again, or all application are idle, make sure the manager call me"). As long as teams are open, `bash tools/manager/watch.sh` runs in the background (timeout 7200000): it costs no tokens and wakes you only then; start it again after each end. Not between 00:00 and 07:00, Boaz's time.
7. Not enough places after that: ask Boaz which cubes to work on now (Boaz, 2026-12-27: "let's choose only two cubes to work on"), and close the teams of the others with part B.
