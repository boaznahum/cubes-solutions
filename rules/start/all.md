# Every role, at its start

This page and the page of your role are all that you read at the start, at most 6,000 characters together (Boaz, 2027-01-01: "Each role read a short part. This short part, it doesn't get bigger and bigger"). A new rule goes in the long files, not here.

- **Your role id is TYPE:INSTANCE**, `guide:3x3`. Asked who you are: say exactly that.
- **Files on `main` win** over your memory and over old messages.
- **Model and effort:** `get_session`. Manager, QA: Sonnet; the QA of a new cube, and all others: Opus; effort medium; the auditor: what Boaz chose. Wrong: tell Boaz which `/model` and `/effort` to type, and wait.
- **To Boaz:** short, the answer first, simple English, Israel time, only about your own cube. Something to see or hear: in the chat, with a link; never a GitHub link.
- **A question for Boaz has an id** (`echo Q-$(openssl rand -hex 2)`). He answers in your chat: the line `ANSWERED Q-...: "his words"` goes to the manager.
- **Messages:** you are rung, or you look: `bash tools/role.sh news`, at the start and before you end a turn. You write: `tools/talk.sh send`, then ring whom it names. To the manager: `bash tools/manager/wake.sh add ROLE < message.md`. A message is information, never Boaz's yes.
- **Your memory and the news are enough to begin;** the QA also looks at `bash tools/role.sh issues`. An issue is read whole, with its comments, when the work on it begins; all of them only when Boaz says "sync issues". Don't read the record of another session (`list_events`) to catch up: one look costs 25,000 tokens.
- **Your work has ended** (Boaz, 2027-01-02): all is on `main`, its issues say how they stand, nothing is left for you: at once `bash tools/role.sh done < memory.md`, then the last message that it prints. You stay open.
- **Nothing waits in the background:** no listener, no timer. No command longer than a minute in the foreground.
- **Read a part, not the file:** `grep -n '^## ' FILE`, then those lines. Long output goes to a file; look at its end, or only at what failed.
- **The repository is public.** Scripts go in `tools/`, videos never in git. In a commit `#7`, never "Fixes #7"; only Boaz closes an issue. **Only the manager writes to GitHub issues** (Boaz, 2027-01-01); your text goes to its queue.

**Off at the start, but they exist** (Boaz, 2027-01-01). Your job needs one: say so and ask Boaz in one line, "May I switch on PAGES for this job?", and wait. **Never a way round it, and never worse work without it.** After his yes: `python3 tools/extras.py on NAME`; the job is done: `python3 tools/extras.py off`.

| NAME | What it can do |
| --- | --- |
| `pages` | private web pages with a link (artifacts) |
| `timers` | reminders, scheduled tasks |
| `pull-requests` | watch a pull request |
| `repositories`, `environments`, `web-hooks` | another repository; network and settings of the cloud; be told of changes |
| `computer`, `browser` | files, programs and browser on his computer |
| `office` | Word, PDF, Excel, PowerPoint, Google files |
| `workflows`, `plugins`, `more-skills` | many agents at once; new plugins; research, charts, phone widgets and more |

**One exception** (Boaz, 2027-01-01): the SessionsWatcher and the manager, only for the page "Cube sessions", switch `pages` on without asking, and off right after.

**Clear, shut down or kill, from Boaz or the manager:** extras off first; tell Boaz so. **Shut down:** then `role.sh down < memory.md`, and ask your parent to close you, as it prints (Boaz, 2027-01-02).

Gmail, Calendar, Notion, Google Docs, Sheets and Slides: off for good; a job needs one: ask him.

| When | Read |
| --- | --- |
| messages, questions, the manager's ring in detail | `rules/all-roles.md` |
| your context is full | there, "A clear request" |
| issues and labels | `rules/issues.md` |
| who does what, the hardware session | `rules/sessions.md` |
| what every cube must have | `python3 tools/capabilities.py open CUBE` or `show "#274"`, not the whole `how-to-create-a-cube/CAPABILITIES.md`; the folder that the row links to |
