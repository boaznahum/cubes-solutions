# Places

## F. Places: only so many sessions run at once

Seen on 2026-12-27: with about 20 cloud sessions open, a new one is made but not started ("its start was refused for a limit").

1. **An idle session is closed, without asking Boaz** (Boaz, 2026-12-27: "shutdown any idle"). Idle: nothing in work, nothing running, it only listens or waits for an answer. Look for them before you start a team, and when a start was refused. Its memory brings it back in a minute.
2. The message of part B, step 2, with this in front: "If something is in work or running at this moment, don't shut down: answer me in one line what it is." Only a session that is itself "ready to end" is closed; no "go" from Boaz is needed for these. Look first: the memory is there, nothing of the branch is missing on `main`, and the last message in its chat is the status of part B. Then `archive_session`, `role.sh free ID`.
3. Stay open: you, `hw`, and the QA of each cube that is in work.
4. **When work comes for a closed role, start it again** (part C, for that role alone) before anybody writes to it: a QA you, one of its team its QA. Tell the QA which of its team are closed.
5. A session that was made but not started: don't make a second one. When there is a place, send it one message; it starts, with its first prompt.
6. **The last team is closed, no cube is in work, and there are still things that wait for Boaz: ring Boaz's phone at your wakes, until Boaz answers or writes** (Boaz, 2026-12-28: "it also check if a call is needed no need special wake up"). At the end of a round, after `wake.sh done`, check whether a call is needed. Yes: `python3 tools/manager/call.py ring`, one call, in the foreground; **never `call.py until`.** Not answered ("completed" is answered), or night: `echo "a call is still needed" | bash tools/manager/wake.sh add call`, so that the next wake tries again. First the queue, the page and a message in the chat that says what waits. **Ring also when a team is stuck or something is broken, and we can't repair it without Boaz** (Boaz, 2026-12-28: "if something is broke again, or all application are idle, make sure the manager call me"). Not between 00:00 and 07:00, Boaz's time.
7. Not enough places after that: ask Boaz which cubes to work on now (Boaz, 2026-12-27: "let's choose only two cubes to work on"), and close the teams of the others with part B.
