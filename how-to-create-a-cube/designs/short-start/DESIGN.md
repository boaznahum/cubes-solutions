# A short start for every role: the design

**Chosen: the idea** (Boaz, 2027-01-01). **Waits for Boaz:** his yes to this plan. How it is built: [`IMPLEMENTATION.md`](IMPLEMENTATION.md).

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

1. **One start page for each role,** `rules/start/ROLE.md`, at most **6,000 characters**. It holds what the role needs every time: who it is, what it must never do, one round of its work, and a table "When ... read ...". An example, ready: [`example-app.md`](example-app.md).
2. **The memory of a role:** at most **4,000 characters**. It is written new each time, not added to: what is in work, what waits for whom, what didn't work.
3. **The first messages of a talk:** at most **2,000 characters**, the newest first, and how many more there are.
4. **Everything else stays where it is** and is read by part, when its moment comes. No rule is deleted.

## Why it doesn't grow again

- **A script says no.** A start page or a memory over its limit is refused, at the save and at the push. Not a wish in a text: a wish didn't help until now.
- **One in, one out.** A new rule goes in the long file where it belongs. On a start page it comes only if the role needs it at every start, and then something else moves to a long file.
- **Only Boaz raises a limit.**
- **One place for each rule.** The start page points, it doesn't copy. What must stand on it in words is marked in the long file, so that both change together.
- **The manager's notes are written over, not added to.** Answered questions leave the queue for a file that nobody reads at a start.
