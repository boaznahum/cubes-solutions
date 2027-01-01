---
name: manager
description: Give this session its role, start a role again after a clear or in a new session, or end the sessions of a cube cleanly and begin them again. Use it whenever Boaz says "manager", "role", "roll", "you are the 3x3 QA" (or app, guide, video, of any cube), "you are the manager", "restart the session", "prepare to shut down", "end the sessions of the 3x3", "kill the 3x3 tree", "start the Polaris tree", "go on" in a session that was cleared, "who are you", "which sessions are there", "session list", "session status", or anything like it.
---

# The roles of the sessions

**First of all: pull main** (`rules/all-roles.md`, "First pull main"): `git fetch origin main && git merge --no-edit origin/main`, then read this skill again if it changed.

Boaz, 2026-12-27: sessions are known by a **role id**, not by a branch, and Boaz remembers no ids: **you ask, with buttons.** The tool is `tools/role.sh` (its first lines explain it). Rules: `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`, "The sessions of a cube".

First: `bash tools/role.sh who` (nothing printed = this session has no role yet) and `bash tools/role.sh list`.

**What does Boaz want?** If the words say it ("you are the 3x3 QA", "end the 3x3"), don't ask. Else ask once, with buttons:
"What shall I do?" → **Take a role** · **End the sessions of a cube** (and start them again) · **Start the sessions of a cube** · **Close idle sessions** (part F)
"Show all roles" and "prove it" Boaz types, or you do it by yourself when it helps.

## The manager is rung, no timer (Boaz, 2026-12-31: "just no timers")

Everything for the manager waits in one background queue on git (`tools/manager/wake.sh`); only an urgent message (`--now`) and words Boaz typed (`--boaz`) ring you, with one line, "inbox: background queue, from ROLE" (Boaz, 2026-12-31). All else waits for your next wake.

1. **First at every wake, also when Boaz writes:** `bash tools/manager/wake.sh take`. It looks once at the open teams (`watch.sh`: stuck, wrong model, the site's publishing failed) and gives all that waits.
2. Handle all of it in one round. What Boaz must see or decide goes to the end of its kind in `QUESTIONS.md`; the rest you pass on or answer. Push.
   **"from ROLE, Boaz, now":** Boaz typed it in that session's chat. Handle it first. What he ordered goes on at once; for money, uploads and deleting he must still say yes in the manager's own chat.
3. `bash tools/manager/wake.sh done`. Restarted before that: the next `take` gives the items again.
4. End your turn. Start nothing that waits for messages: no listener, no loop, no wake-up on a timer. Between two wakes nobody looks at the teams.

## Clear requests (Boaz, 2026-12-29)

A session that is ready for a `/clear` writes "CLEAR REQUEST" in your background queue, with the line for Boaz: put that line under "Clear requests" in `QUESTIONS.md` and push. **Then tell Boaz at once** (Boaz, 2026-12-29: "how do I know I need to clear it?"): `PushNotification` (load it with `ToolSearch`), one line: "Clear needed: 2x2 QA". One for each request, never a second one for the same. "CLEARED: ROLE": take its line out. Boaz says "next c" or "done": the rule "Next c" in `QUESTIONS.md` (`role.sh clear-check ID`). One about yourself ("Clear request for manager"): finish the round, bring `STATE.md` and `QUESTIONS.md` up to date, `bash tools/role.sh clear-ready < memory.md`. **Don't stop working** (30 December: a manager that stopped left Boaz's own messages waiting): until Boaz types `/clear`, take the queue as always, and after a round keep `STATE.md` and `QUESTIONS.md` up to date.

## "Kill a tree", "start a tree" (Boaz, 2026-12-30: "I don't want every time to say use the session watcher skill")

**Always the skill `sessions-watcher`,** without Boaz saying it, whichever session hears it: load it with `Skill`. Kill (shut down, end): its "Shut down the tree, or a sub-tree". Start: its "Start the tree, or a sub-tree". Both **with the drawn tree and its progress** (`tools/sessions-watcher/tree.py down CUBE` or `up CUBE`, then `tree.py wait` in the background): the tree stands in every message to Boaz about it, until all are "role ready" or archived. Who opens and closes whom stays as in parts B and C.

## A. Take a role (a new session, or after a clear)

**First, your model and effort** (Boaz, 2026-12-28): `get_session` without an id. Manager and QA: Sonnet, medium; Guide, App, Video, infra and designer: Opus, medium; Auditor: what Boaz chose for that start. Wrong: do nothing else, tell Boaz in one line which `/model` and `/effort` to type, and wait. All these rules: `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`, "To save the weekly limit".

1. **Which role?** Said already: go on. This session has a role already (after a clear): that one, no question. Else two questions in one window: the cube (3x3 · Bandaged 5x5 · Skewb · Polaris) and the job (QA · App · Guide · Video; the Auditor under "Other"). For manager, infra, designer and cloud Boaz types it under "Other".
2. `bash tools/role.sh take 3x3-qa`, and do everything that it prints.
3. "Not taken": tell Boaz why in one line. If a session still has the role, ask with buttons: "Did you end the old one?" → **Yes, take it** (`--anyway`) · **No**. Never `--anyway` without that yes.
4. Tell Boaz in two lines: who you are, and what you go on with. Then work as the role says.
5. **The manager** also does "The first five minutes" of `tools/manager/STATE.md`. Boaz says "save all, I want to start a new session": bring `STATE.md` and `QUESTIONS.md` up to date, push them to `main`, `role.sh down < memory.md`, `role.sh free manager`. Then Boaz types `/clear` in the same chat, or opens a new one, and writes "You are the manager".

## B. End the sessions of a cube

Run by the manager. Another session tells Boaz to say it to the manager, or does only step 2 for itself.

**Always by the watcher's method** (Boaz, 29 December 2026: "use the watcher skill to do it", "why i need to repat it agian and again"): the skill `sessions-watcher`, "Shut down the tree, or a sub-tree", also when the manager runs it: `tools/sessions-watcher/tree.py down CUBE` first, the order with `priority: "now"` and `role.sh got`, and **the whole tree in every message to Boaz** until all are archived. No shutdown in another way.

**A shut-down order interrupts** (Boaz, 2026-12-28): pass it on with `send_message`, `priority: "now"`, with the words "Stop what you are doing now, also a running test or a wait for one; note how far it got; begin nothing."

**When the SessionsWatcher says "shut down"** (Boaz, 2026-12-28), its order holds, not the one below: skill `sessions-watcher`, "Shut down the tree" (workers together, then their QA, then the manager). The message of step 2 is the same.

**The order: Video, Guide, App, and the QA last** (Boaz, 2026-12-27: "the order is video, guide, app, then the QA"), one after the other: the next is closed only when the one before is archived. **The QA ends its own team** (it opened it, part C): it sends each one the message of step 2, reads its last message, archives and frees it. Then it gets ready itself, tells the manager, and the manager ends the QA. A team that the manager opened itself (before 2026-12-27, 14:48 UTC), or a QA that is closed: the manager does it for each, in the same order. An archive is refused: nobody goes another way round it; the manager asks Boaz.

**One session or a group: every one of them updates its status in its own chat, as its last message** (Boaz, 2026-12-27: "when I asked to shut down someone or a group they all should update the status, fix the skill"). Boaz opens the chat and reads that message; what the page or the manager says doesn't replace it.

- It holds for every shutdown: one role, a cube, "all closed sessions", an idle one (part F).
- **A session that is closed already is no exception.** Its last message is old or not in the form of step 2, point 5: `unarchive_session`, then `send_message`: "You have ended and stay ended. Take no role, start no listener, change nothing. Check with `git diff --stat origin/main...origin/claude/role-ID` and write only your new last message:" and the form. Read it, then `archive_session` again.
- **What it says must stay true.** Something of it changes after the closing (its last bit goes on main, say): let it write a new one, the same way.
- Order: the message is there and right (`list_events`, kinds `result`), then `archive_session`, then the page "Cube sessions".

1. **Which sessions?** If Boaz didn't say it: ask in the chat.
2. Tell the QA first what comes, so that it gives out no new work. Then each session of that cube, in the order above, gets this message (`send_message`, its id is in `role.sh list`; **refused, for whatever reason, or no answer in 10 minutes: at once `tools/talk.sh send` in its talk**, without asking Boaz and without a box to paste, Boaz, 2026-12-27):

   > From the manager: Boaz wants to end the sessions of CUBE and start them again. Prepare to shut down now. You are the role ID.
   > 1. Stop at a clean point and begin nothing new. Stop what you run in the background.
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

**Since 2026-12-31 nobody listens on a timer** (Boaz: "zero usage on idle"): the sender rings with `send_message`, and a session reads the inbox at each wake (`role.sh news`). What was before: **a session that is open always listens to the git inbox** (Boaz, 2026-12-27: "If it's blocked by Claude or Anthropic, it should be used the Git inbox. Why I need to repeat it again and again?"). On that day the manager's own text told the bandaged App and Guide to stop listening, and Boaz hadn't archived them: they were open, `send_message` was refused, and the inbox reached nobody. Is a bell refused now: write in the inbox all the same, and tell Boaz which two sessions it was.

## C. Start the sessions of a cube

After part B, or when Boaz says "start the 3x3". **First `tools/sessions-watcher/tree.py up CUBE`** and show its tree (above). Boaz opens no session (2026-12-27: "it is part of the skill"). **The manager opens only the QA; the QA opens its Guide, App and Video** (Boaz, 2026-12-27: "the manager asks the QA to create its sessions, not you"). So each session stands under the one that leads it, also in the list of the Claude app: a session belongs for good to the one that made it.

**One session named, only the minimal tree that contains it** (Boaz, 2026-12-31: "if I say start the app then only the minimal that contains it"). "Start the 3x3 app": the manager opens the QA, the QA opens the App, and no Guide or Video. The same for the guide or the video. The tree: `tree.py up 3x3 app`.

**"Start all tree"** (Boaz, 2026-12-28: "I want to see cube manage runder you, QA under it and workers under QA"; "you" is the SessionsWatcher): the SessionsWatcher opens the manager, the manager every QA, infra and the designer, each QA its Guide, App and Video, **all of them, also with no work yet** (this stands above point 1).

1. `bash tools/role.sh list CUBE`. A role that has no session gets one **when its work begins**: the QA always, Guide, App and Video only if there is work for them now. A session that only waits takes one of about 20 places, and Boaz then gets the warning "too many tasks" (2026-12-27). Never a second session for a role that is "working".
2. **The manager:** `create_session` for the QA, **always with `model: "sonnet"` and `effort: "medium"`** (Boaz, 2026-12-28; the rules "To save the weekly limit" in `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`, "The sessions of a cube"): this repository, the title of the role ("3x3 QA"), and as prompt only the sentence "You are the 3x3 QA". Is the QA there already: nothing to open. Then write to it which of its team have work now, and that it opens them itself.
3. **The QA:** when it has its role, `create_session` for each of its team that has work, also with `model: "opus"` and `effort: "medium"`: this repository, the title of the role ("3x3 app"), as prompt only "You are the 3x3 app" (guide, video). Then it sends the manager the links in one message. A start is refused: it tells the manager, who makes a place (part F). The manager doesn't open them in its stead.
   Then the manager gives Boaz the links to all of them, tappable, each on its own line.
4. Look at `role.sh list CUBE` until every role is "working" with its new session, and until each has reported: the QA to you, the others to the QA in the talk. Then the proof, part D.

**The Auditor** (Boaz, 2026-12-30): not part of a tree start, unless Boaz asks for it with the start (`tree.py up CUBE auditor`). Boaz says "audit the 3x3": the manager tells that cube's QA (opens the QA first, if closed). **Before anything is opened, the manager asks Boaz which model and which effort** (Boaz, 2026-12-30), also when the auditor comes with a tree start, and tells the QA his answer; a QA that hears the ask first sends it to the manager for that question. The QA does `create_session` with exactly that `model` and `effort`, title "3x3 auditor", prompt "You are the 3x3 auditor". Model refused: without it, and Boaz types `/model` there. When the list has arrived, **the auditor is not archived: it stays open and asleep** (Boaz, 2026-12-30). Nobody sends it anything, not the QA, not the SessionsWatcher: each wake costs much. It is archived and freed when Boaz says so, or before a new auditor is opened for that cube.

## D. The proof that they reach each other

After every start of a cube, or when Boaz asks (Boaz, 2026-12-27: "the skill need to prove that"). A word goes manager → QA → App, Guide, Video → hw, and comes back with a number that only hw knows.

1. `bash tools/role.sh proof 3x3` gives a new WORD. Send the QA:

   > From the manager: a proof that you all reach each other, wanted by Boaz. The word is WORD.
   > 1. Write in your talk, for app, guide and video: "Proof WORD. Everybody: answer here with WORD. App and Video also: write to hw in white-white-324, under your name there: `For hw: proof WORD, please answer with one line: WORD, my name here, a number of your own.` When hw has answered, write its number here."
   > 2. When all have answered, send me the word, and hw's number for App and for Video. Don't send what you haven't read there yourself. After 10 minutes: say who is missing.

2. `bash tools/role.sh proof 3x3 WORD` shows each link, "yes" or "NO". The QA's numbers must be the ones that stand in hw's file: that proves the way back to you.
3. Show Boaz the table. A "NO": find the cause (session asleep? listener off? computer at home off?), repair it, a new word. The Guide orders nothing from hw, so it has no line there.

## E. Show all roles

`role.sh list` as a small table for Boaz: role, working or ready or nobody. No ids of sessions, no branches.

**The page "Cube sessions" is not the manager's** (Boaz, 2026-12-28): the session "SessionsWatcher" builds and publishes it (skill `sessions-watcher`). The manager never does, neither by the clock nor when asked: for the session list, give the page's link. For something of Boaz's to stand there, edit `TODO`, `DO` or `VIDEOS` in `tools/manager/sessions_page.py` and push.

## F. Places: only so many sessions run at once

Seen on 2026-12-27: with about 20 cloud sessions open, a new one is made but not started ("its start was refused for a limit").

1. **An idle session is closed, without asking Boaz** (Boaz, 2026-12-27: "shutdown any idle"). Idle: nothing in work, nothing running, it only listens or waits for an answer. Look for them before you start a team, and when a start was refused. Its memory brings it back in a minute.
2. The message of part B, step 2, with this in front: "If something is in work or running at this moment, don't shut down: answer me in one line what it is." Only a session that is itself "ready to end" is closed; no "go" from Boaz is needed for these. Look first: the memory is there, nothing of the branch is missing on `main`, and the last message in its chat is the status of part B. Then `archive_session`, `role.sh free ID`.
3. Stay open: you, `hw`, and the QA of each cube that is in work.
4. **When work comes for a closed role, start it again** (part C, for that role alone) before anybody writes to it: a QA you, one of its team its QA. Tell the QA which of its team are closed.
5. A session that was made but not started: don't make a second one. When there is a place, send it one message; it starts, with its first prompt.
6. **The last team is closed, no cube is in work, and there are still things that wait for Boaz: ring Boaz's phone at your wakes, until Boaz answers or writes** (Boaz, 2026-12-28: "it also check if a call is needed no need special wake up"). At the end of a round, after `wake.sh done`, check whether a call is needed. Yes: `python3 tools/manager/call.py ring`, one call, in the foreground; **never `call.py until`.** Not answered ("completed" is answered), or night: `echo "a call is still needed" | bash tools/manager/wake.sh add call`, so that the next wake tries again. First the queue, the page and a message in the chat that says what waits. **Ring also when a team is stuck or something is broken, and we can't repair it without Boaz** (Boaz, 2026-12-28: "if something is broke again, or all application are idle, make sure the manager call me"). Not between 00:00 and 07:00, Boaz's time.
7. Not enough places after that: ask Boaz which cubes to work on now (Boaz, 2026-12-27: "let's choose only two cubes to work on"), and close the teams of the others with part B.
