# End the sessions of a cube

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

**Boaz tells a session itself to shut down** (Boaz, 2027-01-02: "when i asked session to shutdown when it ready is asks it parent session to cloase it"): he tells nobody else. The session gets ready (`role.sh down`, points 1 to 5 of step 2), then asks its parent with the message that `role.sh down` prints: a worker its QA (none open: the manager); a QA, creator, planner, infra, designer the manager; the manager and the Token saver the SessionsWatcher. A QA closes its own team first. **The parent closes it at once:** `git diff --stat origin/main...origin/claude/role-ID` is empty, then `archive_session`, `role.sh free ID`, one line to Boaz. No new "go": his word in that chat was it, and an archive can be taken back. Something not on `main`, or a test running: not closed; tell the session what is missing. NOT READY: it asks nobody, and tells Boaz why.

0. **Don't wake those that said goodbye already** (Boaz, 2027-01-02): `bash tools/role.sh closable CUBE` first; the rule is step 0 in the skill `sessions-watcher`, `references/tree.md`. What stands below is for those marked `WAKE`.
1. **Which sessions?** If Boaz didn't say it: ask in the chat.
2. Tell the QA first what comes, so that it gives out no new work. Then each session of that cube, in the order above, gets this message (`send_message`, its id is in `role.sh list`; **refused, for whatever reason, or no answer in 10 minutes: at once `tools/talk.sh send` in its talk**, without asking Boaz and without a box to paste, Boaz, 2026-12-27):

   > From the manager: Boaz wants to end the sessions of CUBE and start them again. Prepare to shut down now. You are the role ID.
   > 1. Stop at a clean point and begin nothing new. Stop what you run in the background.
   > 1b. All extra tools go off first (`python3 tools/extras.py off`; `role.sh down` does it too), and you tell Boaz in your chat: "All extra tools are off."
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

## "Kill a tree", "start a tree" (Boaz, 2026-12-30: "I don't want every time to say use the session watcher skill")

**Always the skill `sessions-watcher`,** without Boaz saying it, whichever session hears it: load it with `Skill`. Kill (shut down, end): its "Shut down the tree, or a sub-tree". Start: its "Start the tree, or a sub-tree". Both **with the drawn tree and its progress** (`tools/sessions-watcher/tree.py down CUBE` or `up CUBE`, then `tree.py wait` in the background): the tree stands in every message to Boaz about it, until all are "role ready" or archived. Who opens and closes whom stays as in parts B and C.
