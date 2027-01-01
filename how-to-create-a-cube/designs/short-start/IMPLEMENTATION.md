# A short start for every role: how to build it

The design: [`DESIGN.md`](DESIGN.md). The Designer writes the texts, infra the scripts.

## The texts (Designer)

1. **Done:** `rules/start/`: `all.md`, `app.md`, `guide.md`, `video.md`, `qa.md`, `manager.md`, `infra.md`, `designer.md`, `auditor.md`, `planner.md`, `watcher.md`. Each QA, infra and the manager read the page of their role once and say what is missing.
2. **Done:** the skills `manager`, `sessions-watcher`, `video-server`, `usage`, `cube` (`tools/designer/split_skills.py` moved the text; no line got lost).
3. **`HOW-TO-MAKE-AN-APP.md`:** section 10, the story of the issues (17,500 characters), becomes a file of its own. Old text goes out where a newer rule replaces it: "When messages are blocked" still says to keep `talk.sh wait` running in the background, which Boaz ended on 2026-12-31; `rules/sessions.md`, too.
4. **`tools/manager/STATE.md`:** one part "Now", written over. The notes of 28 to 31 December go out; git keeps them. **`QUESTIONS.md`:** only what is open; the rest in `tools/manager/ANSWERED.md`.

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

## Still open

- The texts of points 3 and 4 (the Designer).
- Points 2 to 5 of the scripts may come after the test; point 1 must be there before it.
