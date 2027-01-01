# A short start for every role: the design

**Chosen** (Boaz, 2027-01-01: "This is rule. I want to implement it on the skill, and then after you do all the fixes, all the suggestion, I want to test it on a new session"; "use the Polaris team for a test"). How it is built: [`IMPLEMENTATION.md`](IMPLEMENTATION.md).

## What and why

Boaz, 2027-01-01: "Please check why the sessions context is full so fast." "I think too many files are loaded on a startup." And his choice: "Each role read read a short part of it. This short part, it doesn't get bigger and bigger."

Measured that day, in characters, what a role is told to read at each start and after each `/clear`:

| Role | Now | Limit |
| --- | --- | --- |
| App (3x3) | 128,000 | 12,000 |
| Manager | 102,000 | 12,000 |
| QA (3x3) | 88,000 | 12,000 |
| Guide (3x3) | 84,000 | 12,000 |
| Designer | 35,000 | 12,000 |

12,000 characters are about 3,000 to 4,000 tokens. What a task needs is still read, when the task comes; so the real saving is smaller than this table and different each time. The descriptions of the tools (about 91,000 tokens with the system) are another matter: Q-84d5.

## The design

1. **One start page for each role,** `rules/start/ROLE.md`, with `rules/start/all.md` for what holds for every role: together at most **6,000 characters**. It holds what the role needs every time: who it is, what it must never do, one round of its work, and a table "When ... read ...". They are written: [`rules/start/`](../../../rules/start/all.md).
   **The skills** the same way: `SKILL.md` has what it can do and its verbs, at most 2,000 characters; the work is in `references/` beside it, as Anthropic recommends; its check passes (`rules/all-roles.md`, "Skills and start pages stay short").
2. **The memory of a role:** at most **4,000 characters**. It is written new each time, not added to: what is in work, what waits for whom, what didn't work.
3. **The first messages of a talk:** at most **2,000 characters**, the newest first, and how many more there are.
4. **Everything else stays where it is** and is read by part, when its moment comes. No rule is deleted.

## Why it doesn't grow again

- **A script says no.** A start page or a memory over its limit is refused, at the save and at the push. Not a wish in a text: a wish didn't help until now.
- **One in, one out.** A new rule goes in the long file where it belongs. On a start page it comes only if the role needs it at every start, and then something else moves to a long file.
- **Only Boaz raises a limit.**
- **One place for each rule.** The start page points, it doesn't copy. What must stand on it in words is marked in the long file, so that both change together.
- **The manager's notes are written over, not added to.** Answered questions leave the queue for a file that nobody reads at a start.

## The extras: off at the start, on for one job (Boaz, 2027-01-01)

- Tools and skills that few jobs need are off at every start: their descriptions fill the context. The start page lists them in a few lines, so that no role does worse work, or goes a way round, because it doesn't know that they exist.
- A role that needs one asks Boaz in one line, switches it on for that job, and off after it.
- Before every clear and every shutdown all are switched off, by the command itself. The session tells Boaz in its own chat: "All extra tools are off."
