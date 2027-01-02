# A short start for every role: how to build it

The design: [`DESIGN.md`](DESIGN.md). The Designer writes the texts, infra the scripts.

## The texts (Designer)

1. **Done:** `rules/start/`: `all.md`, `app.md`, `guide.md`, `video.md`, `qa.md`, `manager.md`, `infra.md`, `designer.md`, `auditor.md`, `planner.md`, `watcher.md`. Each QA, infra and the manager read the page of their role once and say what is missing.
2. **Done:** the skills `manager`, `sessions-watcher`, `video-server`, `usage`, `cube` (`tools/designer/split_skills.py` moved the text; no line got lost).
3. **`HOW-TO-MAKE-AN-APP.md`:** section 10, the story of the issues (17,500 characters), is a file of its own, `how-to-create-a-cube/ISSUES.md`; the checks read it too. **Done** (1 January). **Done:** the old text about `talk.sh wait` is out, here and in `rules/sessions.md`.
4. **Done** (2 January, `tools/cube-infra/split_manager_notes.py`). **`tools/manager/STATE.md`:** one part "Now", written over. The notes of 28 to 31 December go out; git keeps them. **`QUESTIONS.md`:** only what is open; the rest in `tools/manager/ANSWERED.md`.

## The scripts (infra)

1. `tools/role.sh take` and `who` print `rules/start/all.md`, the page of the role and its memory, in place of the list `read=` and of the lines that say the same. The jobs: `creator` and `planner` read `planner.md`, the SessionsWatcher `watcher.md`; `cloud`, `hw` stay as they are. Printed once, so nothing is read twice.
2. `tools/role.sh save`, `clear-ready`, `down`: a memory over 4,000 characters is not saved; the message says how long it is, so that the session shortens it and saves again. **Exception:** `down` saves it anyway and says so, because nothing may be lost at a shut-down.
3. **Done:** `tools/role.sh news`, the first time in a container: each talk, the newest first, at most 2,000 characters, then how many older ones there are and where. Before it was the whole history of a talk (170,000 characters were seen), cut off, so that new messages were overlooked. Not "since the last step" (`runs/ID.md`): the hook writes that step before the session can look. After that whole and never cut.
4. `tools/start-size-check.py`: `all.md` with each page in `rules/start/` at most 6,000 characters, every `.claude/skills/*/SKILL.md` at most 2,000, `STATE.md` at most 4,000, every file named in them is there. It runs with the checks before a push.
5. **Long output:** look whether a hook can cut the output of a command that is too long: its beginning, its end, and the name of the file with the rest. The tests of the QAs print only what failed; the whole text goes to a file.
6. **The Polaris team first** (Boaz). Then all.

## How it is tested

- `role.sh take` for each role prints at most 12,000 characters in all.
- A page with 6,001 characters is refused; a memory too.
- **The Polaris team starts new** (QA, App, Guide, Video). Each one, right after taking its role: `python3 tools/designer/context_look.py`; the tokens at its first step and then. The old numbers, the first ones in `runs/` after a `/clear` on 30 December (up to 10 minutes of work may be in them): QA 90,000, App 97,000, Video 101,000, Guide 150,000. The first step of a session was 91,000 on 1 January. Both go to Boaz.
- The team then works as always, and breaks no rule: labels, version, notes, the approval before the push, no listener.
- Every sentence that left a file stands in another one, or was replaced by a newer rule: a list of these goes to Boaz.

## Measured (1 January 2027)

Two sessions, Sonnet, medium, did the same start of the Polaris app and no work: one on the old files (branch `claude/test-one-old`), one on the new (`claude/test-two-new`, with 27 unused tools off by `permissions.deny` in `.claude/settings.json`). Each has its steps in `TEST.md`. These branches never go to `main`.

| Tokens | Old | New |
| --- | --- | --- |
| Before the first file | 91,197 | 65,117 |
| The role's files | 42,236 | 4,767 |
| Ready to work | 133,433 | 69,884 |

**With a switch for the extras** (Boaz: off at the start, listed in the start page, a role asks him before it switches one on, never a way round): branch `claude/test-five`, files `tools/extras.py`, `.claude/settings.json`, `rules/start/all.md`. The same start of the Polaris app, Sonnet, medium:

- Ready to work at **57,308** tokens. Switching `pages` on in the middle adds about 7,500; `off` refuses the tool again.
- A job that needs a page: the session asked "May I switch on PAGES for this job?" and built nothing another way.
- The list must stand in `.claude/settings.json` in git: written by a hook at the start it comes too late for the tools (`claude/test-three`: 98,077).
- "on" changes only the session's own copy, which git is told not to see, so the copy isn't committed and `main` is still pulled.
- Tried by Boaz himself: 54,570 at the start, 85,074 after one page, **42,428 right after his `/clear`**. Switching off blocks a tool, but its text stays in the running session until the `/clear`. Nobody needs to end a session for it.
- Not tried: a `/clear` while an extra is still on, and a pull that changes `.claude/settings.json` while one is on.

### It goes live for all sessions (Boaz, 2027-01-01): for infra

1. From `origin/claude/test-five` to `main`: `tools/extras.py`, the list "Off at the start, but they exist" in `rules/start/all.md`, and from `.claude/settings.json` only `permissions.deny` and `skillOverrides`. Not `tools/pull-main.sh`, not `TEST.md`, not its SessionStart hook, which replaced ours.
2. **Before every clear and every shutdown all extras go off** (Boaz: "every time I telling a session to clear or prepare to shout down, he need to turn all off"): `role.sh clear-ready`, `role.sh down` and `role.sh clear-ask` at the session that gets ready run `python3 tools/extras.py off` themselves and print "All extra tools are off: tell Boaz so in your chat."
   **The session tells Boaz** (Boaz: "When they ask to prepare to shut down, to kill or clear, they need to tell me that they are shouting all tools off"): one line in its own chat, before "ready": "All extra tools are off." It is true only when `extras.py` shows all of them off; one is still on: it says which.
   In `rules/start/all.md`, under the list, with point 1: "**Boaz or the manager says clear, prepare to shut down, or kill:** all extras go off first, and you tell Boaz in your chat: \"All extra tools are off.\"" The same line goes in the message of `.claude/skills/manager/references/end-sessions.md`, step 2.
3. The same command in our SessionStart hook, before `pull-main.sh`: for a `/clear` that came without a preparation.
4. Test: switch `pages` on, `role.sh clear-ready`: `extras.py` says all off. A new session: about 57,000 tokens when its role is taken. Opening a session and writing to it still works for the manager and a QA.
5. Open sessions get it with their next `/clear`. Tell all roles in one message.

**The Polaris team, started new on the same day** (Sonnet and Opus, medium, the unused tools still on):

| Tokens | QA | App | Guide | Video |
| --- | --- | --- | --- | --- |
| Before the first file | 90,895 | 90,578 | 90,577 | 90,576 |
| The role is taken | 96,255 | 99,266 | 96,334 | 101,679 |
| News and issues read, the numbers sent | 107,812 | 132,342 | 109,724 | 115,575 |

What they read and need not (`tools/designer/start_look.py` shows it):

- App: the record of the QA's session, 28,000. Now a line in `rules/start/all.md`.
- App and Video: the rules of the weekly limit, because the skill `manager` named them. The line is gone.
- Guide and Video: old messages of the talks, 5,000 to 12,000, also through `talk.sh read`. For infra: `news` is enough at the start; `role.sh take` should not name `talk.sh read` any more.
- Guide, App, Video: `role.sh take` left them on the old branch of the role, without the newest `main` ("unrelated histories", because the clone has little history): files were missing. For infra: `take` ends with the newest `main` in the branch.

## During the work (1 January 2027, the session "Token saver")

What costs most is not the start but a full context: in one piece of the manager's record 30 steps read 9.0 million tokens again and added 73,000 new ones. 292 notes in `runs/` since midnight: 242,000 tokens on average.

| Changed | Before (since midnight) | Tested |
| --- | --- | --- |
| A clear request at 350,000 tokens, once (Boaz typed "350" to Q-046a), in place of 240,000 and 300,000. Sessions get fuller than before, so this one costs more tokens, not fewer | 56% of the notes over 240,000 | `talk_test.sh` |
| The manager's hook says when its queue is empty: no `wake.sh take` then. Every ring stays as it was | 36 of 107 looks were empty, some of them because Boaz wrote | `wake_test.sh`. It also says when something waits: silence was read as "empty" (found by the comparison, repaired the same hour) |
| The list of clear requests makes itself (`role.sh clears`); one message for each request, none for "cleared" | 103 requests for 10 clears | `talk_test.sh`; the real list has 8, the one written by hand had 9: the 3x3 guide was in it, and it has ended |
| A restart (`resume`) prints one line; a new start, a `/clear` and a compaction print all | about 2,000 tokens each time (an estimate from the length of the texts) | `talk_test.sh`, not with a real role |
| A rule changed: the hook shows the changed lines, or the command for them; designs are not named | 38 commits that changed rules or designs | by hand, in a small repository of its own |

**The same small job, old files (`b16957fc`) and new (`3527baea`)** (`tools/cube-infra/compare_tokens.sh`): three managers each, Sonnet, medium, nine messages, a restart before each one, in a closed copy. The mean of three, and the lowest and highest:

| | Old | New | |
| --- | --- | --- | --- |
| Tokens read again | 1,206,000 (960,000 to 1,624,000) | 656,000 (561,000 to 761,000) | -46% |
| New tokens in the chat | 24,100 | 17,200 | -28% |
| Written by the session | 8,200 | 3,900 | -53% |
| Steps | 40 (35 to 50) | 26 (25 to 27) | -34% |
| Cost at list prices | $0.30 (0.23 to 0.37) | $0.17 (0.14 to 0.23) | -42% |

All six answered the three questions with a known answer rightly. The job is made of what was changed (clear requests, a ring for nothing, a changed rule, restarts), so a whole working day saves less. Three of each are few: the dearest new one cost as much as the cheapest old one.

Not tested: a day of real work with these changes; the limit of 350,000. Compaction comes at about 367,000, soon after a request at 350,000: look whether memories are saved in time.

**The manager's notes** (2 January, Boaz's yes). Every line still stands in one of the files; the script checked it. Not measured in a real session yet.

| In characters | Before | After | Where the rest is |
| --- | --- | --- | --- |
| `STATE.md` | 16,900 | 1,800 | `HOW-TO-TALK.md` (read after a clear), `STATE-2026-12.md` (search it) |
| `QUESTIONS.md` | 35,100 | 12,900, and read by `q.py`, one line for each item | `QUEUE-RULES.md` (read after a clear), `ANSWERED.md` (search it) |

`tools/manager/q.py` lists, shows, adds and takes out; nobody edits the queue by hand. `start-size-check.py` now refuses a `STATE.md` over 4,000 characters and an answered item in the queue. Out of the talk rules, to the old notes: "`wake.sh wait` runs in the background" (no timers since 31 December).

**The long rule files** (2 January; `tools/cube-infra/rule_reads.py` on ten saved pages of seven sessions, 1 and 2 January): of 189 calls none read a rule file whole. All calls that touched one gave about 5,000 of 60,000 tokens, other output of the same calls included. So `HOW-TO-MAKE-AN-APP.md` and `HOW-TO-MAKE-A-GUIDE.md` are not split. Not in these pages: a new cube, and the first minutes after a `/clear`.

`tools/capabilities.py` in place of `CAPABILITIES.md` (28,800 characters): `open` shows what is missing in all apps in about 1,600 characters; `show`, `set` and `add` change a cell without reading the file. Test: `tools/capabilities_test.py`.

**The issues at the start** (2 January, Boaz: "Why it reads its issues at all?"). Guide, App and Video read none at the start: their QA gives the number, and that one is read whole. The QA gets `role.sh issues` (`tools/issues.py`): one line each, `*` changed since its last look.

| Open issues of | How many | All their texts, without comments | The list |
| --- | --- | --- | --- |
| 3x3 | 72 | 29,000 tokens | 320 |
| Polaris | 74 | 32,000 | 660 |
| Bandaged 3x3 | 73 | 28,000 | 300 |

With the marked ones of a day about 1,100. Tests: `tools/issues_test.py`, `talk_test.sh`. Seen in the real starts of 2 January: the next part.

**Three real teams started on 2 January** (3x3, 2x2x3, Skewb): each QA used `role.sh issues` within about 3 minutes, no App or Video did. Their chats soon after: 70,000, 62,000 and 71,000 tokens; the Polaris QA on 1 January: 108,000, before all the changes of that day.

**When is a `/clear` worth it?** An estimate, not measured: a chat that begins at 60,000 tokens and grows by 1,000 at each step (the manager's did), a token read again at 0.1 of the input price, a new one at 2, and nothing for what must be looked up again after the clear. The cost of one step on average, in tokens at the input price:

| A clear at | 150,000 | 200,000 | 240,000 | 300,000 | 350,000 |
| --- | --- | --- | --- | --- | --- |
| One step | 13,800 | 15,900 | 17,700 | 20,500 | 22,900 |

Boaz chose 350,000: fewer clears to type, a dearer step.

**Open:** the manager runs on Opus (seen on 1 and 2 January), its rule says Sonnet; Boaz was told on 1 January. Why the SessionsWatcher's effort fell to low after a restart: not looked into.

Replaced, for Boaz to see: the two limits 240,000 and 300,000; "the manager puts the line under Clear requests in `QUESTIONS.md`" and "CLEARED: take its line out"; "read again those that are yours"; "look at its open issues" at the start, for Guide, App and Video; the App's and Guide's "label `working`", "`live-check` in the issue" (only the manager writes there, 1 January).

## The daily run of 2 January 2027

24 hours: 1,039 M tokens, about $443, 53 sessions (skill `usage`). The shares below are of the steps in the saved records (3,615 steps, 712 M), counted by `tools/cube-infra/day_cost.py`, with one price for all models.

- **The shutdown of the morning, 09:52 to 09:56 UTC:** 22 chats had slept for 2 to 19 hours, and each was written anew (120,000 to 370,000 tokens), mostly only to close: about 13%. For 10 of them a memory save is seen within 3 calls of their last step; for the others the records don't say.
- **Written anew after a pause, all day:** 39 times over 100,000 tokens, 16% (the morning is most of it).
- **Steps that only look for news:** 148, 3.4%; ring and news together 205, 4.5%.
- After the new start the chats were smaller: the 2x2x3 App 131,000 on average, before 212,000; the 5x5 App 133,000, before 221,000.

**Built on Boaz's word, 2 January:** the goodbye when the work ends. `role.sh done` (refuses: an unread message, an uncommitted file, work not on `main`), `role.sh closable CUBE` (who is closed without waking; in doubt: wake). The hook before each message takes the goodbye back by itself. Not built: a hook that looks for news at the end of a turn.

**How it is tested, until 4 January:** the sessions log nothing extra. The commits of the inbox branch hold the times: `done/ID.md` (goodbye, with the context), "is awake again", `got/ID.md`, `roles/ID.md` (freed). The records of the sessions hold the tokens of each step, also after the archive. Compare: "written anew after a pause" in `day_cost.py` (2 January: 39 times, 8.6 M, 15.7%; the shut-down about 13%), and how many of the closed ones were never woken. Worse work, looked for too: a new session that asks for what its memory lacks; a `WAKE` that wasn't needed; who ended its work and said no goodbye.

## Still open

- Points 2 to 5 of the scripts may come after the test; point 1 must be there before it.
