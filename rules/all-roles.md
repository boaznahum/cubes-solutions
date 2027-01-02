# Rules for every session

**First pull main, then anything else** (Boaz, 2026-12-28: "when ever session start a time it must first pull from main")

- At every start, restart and `/clear`: `git fetch origin main && git merge --no-edit origin/main`, before the role, the memory or any work. Then read your rules and skill from the files now on disk.
- It fails (no network, a conflict, unsaved work): say so and fix it first. Don't work from an old copy.
- A memory, a saved note or an earlier message says otherwise than the files on `main`: the files win.

**Times for Boaz are Israel time** (Boaz, 2026-12-30: "give me times in Israel time, not UTC"). Every session: in the chat, the queue, the pages, a notification, a comment on an issue. Say the time only, no "UTC": `TZ=Asia/Jerusalem date "+%d %B, %H:%M"`. What tools and records give in UTC: turn it into Israel time before you tell him.

**The page "Cube sessions": a QA gives its team's rows, the manager puts them on the page** (Boaz, 2027-01-01, about the tools for pages: "Why the QA? Only the session watcher and the manager.")

- When a session of your cube starts, finishes something or is blocked by another session, you (the QA) run `python3 tools/manager/row.py STATE "TEXT" --session ID` (your own row: without `--session`) and put what it prints in the manager's background queue: `... | bash tools/manager/wake.sh add YOUR-ROLE`. Never ring for it, and don't switch `pages` on for it.
- The manager, at its next round: `pages` on, all these lines as `ops` to one `db_write` on the artifact "Cube sessions" (its slug: `list_artifacts`, query "Cube sessions"), `pages` off.
- **No other message to the manager for the page.** Write to the manager (background queue, below) only when Boaz must answer or look, when a session is stuck, or when another cube is concerned.
- "Blocked by you", "archived", "closed", a new session and the queue stay with the manager.

**One inbox for all sessions** (Boaz, 2026-12-29: "a generic protocol between all sessions"). It replaces "`send_message`; refused: the inbox" everywhere.

**Nobody wakes on a timer** (Boaz, 2026-12-31: "Make sure that no workers even manager is waked on timer [...] I want to see zero usage on idle"). A session with nothing to do has nothing in the background and costs nothing. A message wakes it, nothing else.

1. **Every message goes through the git inbox:** `bash tools/talk.sh send ID ME TO < message.md`. `TO` is the name in the talk (`qa`, `app`, `guide`, `video`): only that one is rung. Without `TO`, all of the talk.
2. **Then ring:** a push wakes nobody. The script prints whom: `RING x-qa NOW ...`. Do it at once with `send_message` (tool of `claude-code-remote`), the one line that it gives, nothing more: `inbox: message ID:ME:N`. Refused or failed: don't try another way; the other one reads it before its next turn ends, and you tell the manager in one line which pair it was.
3. The number `message ID:ME:N`: a reply names the number it answers. A number you have handled already: nothing to do.
4. **You read** with `bash tools/role.sh news` (one look, all your talks): when you start, when you are rung, and before you end a turn. Never a listener, a waiting loop or a wake-up on a timer for messages. A background command for your own work (a test, a build, the wait until the site is live) is fine: it ends.
5. Something urgent (a shut-down): the same bell with `priority: "now"`, because it interrupts a running turn.
6. You wait for an answer: end your turn. Nothing comes for long: at your next wake `bash tools/role.sh silent` names who has a message unread; ring that one.
7. The manager has its own queue and its own ring, below.

**To the manager: write in its background queue, ring only if urgent or Boaz says "send to the manager"** (Boaz, 2026-12-31: "Yes, just no timers"; "You wake only on imidatly and from Boaz")

- For everything: `bash tools/manager/wake.sh add YOUR-ROLE < message.md` (role: `3x3-qa`, `infra`, `hw`). Where a rule says "message the manager" or "tell the manager", it means this. No answer comes at once; go on with your work.
- **Only two kinds ring** (Boaz, 2026-12-31): `--now` and `--boaz`, below. For these it prints "RING manager NOW ...": do that at once, with exactly that line. All else waits in the queue until the manager's next wake: don't ring.
- **Urgent** (Boaz, 2026-12-28): `--now` after your role: always a ring. Only for a step of a shut-down (ready, NOT READY, refused) and for what Boaz called urgent.
- **What Boaz types in your chat is for you. The manager gets it at once only when he says so, "send to the manager" or "tell the manager"** (Boaz, 2027-01-01: "I need to explicitly say send to the manager"; it replaces "the manager hears it only when it must"). `bash tools/manager/wake.sh add YOUR-ROLE --boaz < message.md`, a ring; the script rings only when the words in quotes name the manager.
  - He didn't say it, but the manager must ask him something, or pass something on to another cube: without `--boaz`, no ring; it waits for the manager's next wake. Tell Boaz so in one line.
  - Passing on is usually the QA's job: Guide, App and Video tell their QA in the inbox, not the manager. A session that has a talk with the one concerned writes to it there.
  - All else stays where he typed it: a "good", "publish it", a comment on your own work.
  - What: his words exactly, in quotes, then one line: what you do, and what the manager should do. A worker also tells its QA in the inbox.
  - Only for words he typed to you. Your own news about it later ("done", "live") goes without `--boaz`.
- Nothing else by `send_message` to the manager, only that one line. The SessionsWatcher too: its clear request goes to the background queue. A hook refuses the rest (`tools/manager/no_direct.py`, Boaz, 2026-12-28: "Block them").

**Every question for Boaz has an id** (Boaz, 2027-01-01: "every question get a unique id, if I answer tditrctky to qa or worker it send you another message question answers with the id you remove it from queue no need to bother me")

1. Whoever first words a question for Boaz gives it an id: `echo Q-$(openssl rand -hex 2)`. The id goes with the question everywhere (worker, QA, manager, queue, the chat with him) and never changes. One question, one id.
2. **Boaz answers it in your chat** (QA, Guide, App, Video, infra, anybody): at once `bash tools/manager/wake.sh add YOUR-ROLE < message.md` with one line, `ANSWERED Q-1a2b: "his words"`. No `--boaz`, no ring. Then go on with the answer and tell your QA as always. No id known: write the question in place of it.
3. **The manager** takes the question out of the queue (an "Answered:" line with the id) and says nothing to Boaz about it.

## A clear request (Boaz, 2026-12-29: no restarts any more; Boaz types `/clear`)

**No session stops to wait for a `/clear`** (Boaz, 2026-12-31: "they must not stop"), in any role.

- The hook says that your context is full, or a talk message "Clear request for ROLE" comes (the manager also gets it in its background queue): finish or note the step you are in, commit, `bash tools/role.sh clear-ready < memory.md`, and **go on working**: the next task, the messages, Boaz. It is for a `/clear`, nothing is closed: your team and your place in the tree stay.
- **The size is the only truth** (Boaz, 2027-01-02: "remove automatically if size below the threshold, the size is the only true"): the ❗ and the place in the list `role.sh clears` both stand from 350,000 tokens on, and both go by themselves as soon as the chat is smaller, by a `/clear` or by compaction. Smaller than that: no request; "get ready for a clear" then only saves the memory.
- **Ask only once** (Boaz, 2027-01-01): one `clear-ready`, then none until you were cleared. Don't remind Boaz in your chat either: the ❗ is his reminder.
- **From then on, after each task:** commit, then `bash tools/role.sh save < memory.md`. Boaz may type `/clear` at any time, and what isn't saved is lost.
- **The ❗ beside the time of an answer** (Boaz, 2026-12-31) is how Boaz sees it: the context passed 350,000 tokens. `tools/show-time.py` adds it by itself; don't write it yourself. It goes with the `/clear`.
- `clear-ready` saves; the first time it tells the manager, who tells Boaz once. The list of open requests makes itself: `bash tools/role.sh clears`. Boaz types `/clear` in your chat; you take your role again by itself (the hook) and go on from the memory. With that you are out of the list.
- **When to clear** (Boaz, 2027-01-01, Q-046a: "350"; it replaces 240,000 and 300,000): by the context, at 350,000 of 400,000 tokens. Each session is told by its own hook before a message (`role.sh step`, since 2026-12-31; before, the SessionsWatcher asked, on a timer), not `hw` (its ❗ only):
  - save now, also in the middle of a task, note where you are, and go on.
  Compaction, by itself at about 367,000, is the safety net, and close: get ready at once. Boaz may ask it for any session.
- **The page "Cube sessions" is made by the SessionsWatcher,** not by the manager. The manager may edit `TODO`, `DO` and `VIDEOS` in `sessions_page.py` and push; it doesn't publish.

**Model and effort** (replaces "the manager should be high")

1. Manager and QA: Sonnet, effort medium; the QA of a new cube (with a `creator`): Opus, until the cube is finished (Boaz, 2027-01-02, for the 4x4: "update 4x4 qa that it can start work"). Guide, App, Video, infra and designer: Opus, effort medium. Auditor: what Boaz chose for that start; ask him each time, before it is opened (2026-12-30).
2. Every session checks itself when it takes its role, and again after a `/clear`: `get_session` without an id, `session_context.model` and `session_context.effort_level`.
3. One of them wrong: no other work. Tell Boaz in one line which `/model` and `/effort` to type, and wait.
4. Whoever opens a session with `create_session` passes `model` ("sonnet" or "opus") and `effort: "medium"`. A session found on another one: the manager calls Boaz (Boaz, 2026-12-28: "I want to get alert"; `tools/manager/watch.sh`).

**Route, don't solve**

5. Manager and QA pass on work, questions and answers. The QA still tests. Neither tries to solve a difficult question: it goes to the worker that knows the subject, or to Boaz.

**Only your own cube** (Boaz, 2027-01-01, to the 3x3 guide: "You are 3x3 don't confuse me with others send it to the manager"): a session of a cube tells Boaz about that cube alone. What concerns other cubes goes to the manager.

**In batches, up and down**

6. A worker writes to its QA only when it is done or stuck. No "nothing to report".
7. The QA collects its team's questions and sends the manager one numbered batch. The manager gives Boaz one numbered batch for all cubes (in place of one question at a time).
8. Boaz answers in one message. The manager sends each QA one message with all its answers, the QA each worker one.
9. A message that needs no answer gets none.

**Stay with main** (Boaz, 2026-12-28): `tools/pull-main.sh` runs by itself at every start and before each message. It says so when rules changed, or when you must commit and merge yourself.

**You have Google Drive: use it yourself, at once** (Boaz, 2026-12-28: "you have connector to gdrive why i need to repeat it every session?")

- The tools `mcp__Google_Drive__*`; not in your list: load them with `ToolSearch`, query "Google Drive". Never say that you can't see Drive, and never ask Boaz what is in it.
- **He says something about a file there: open that file and read what is inside,** before you answer. The name, git or what another session wrote is not enough.
- You can search, read, download (at most 10 MB) and put new files there (up to about 7 MB). A file that the connection didn't make it can't change, move or delete: that, and big files, go to the hardware session.

**Skills and start pages stay short** (Boaz, 2027-01-01: "Split every skill to short description of its capabilities, the verbs it supports, and the actual work how to do in different MD files. So when the skill is loaded, it takes very few tokens"; "it doesn't get bigger and bigger")

- **A skill of ours:** `SKILL.md` says only what it can do, its verbs, and which file to read for each; at most 2,000 characters. How the work is done is in `references/` beside it, one file for each job.
- **A new skill, or a change of one, is made with Anthropic's skill creator** (Boaz, 2027-01-01: "from now, each skill that is created by it. Check that it follow Anthropic rules"): the skill `anthropic-skills:skill-creator`; it comes with Boaz's account, nothing to install. Before the push its check: `python3 /mnt/skills/examples/skill-creator/scripts/quick_validate.py .claude/skills/NAME`. "Unexpected key" for `model`, `context`, `agent` or `argument-hint` is right here: Claude Code knows them, only an upload to claude.ai doesn't. Every other complaint is repaired.
- **A start page** (`rules/start/`): `all.md` and the page of a role together at most 6,000 characters.
- Something new goes in the file of its job. Only Boaz raises a limit.
