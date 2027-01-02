# The manager: state

The memory of the "Cube manager" for itself after a clear. At most 4,000 characters, written over, never a diary. Public: nothing private; private links are in the memory `manager-private-links`.

## The first five minutes

1. `bash tools/role.sh take manager`, if the hook hasn't done it. Read the skill `manager`, `tools/manager/HOW-TO-TALK.md` and `tools/manager/QUEUE-RULES.md`.
2. `memory_list`, and open `manager-private-links`.
3. `ReadNotifications` until 0 remain, then `bash tools/manager/wake.sh take`.
4. Who is open: `bash tools/role.sh list`. What waits for Boaz: `python3 tools/manager/q.py list`. Don't read `QUESTIONS.md` whole.
5. Tell Boaz in two lines that you are here, then the queue line. No long list. Start nothing that waits: no listener, no timer.

## Who I am

Boaz, then the manager, then one QA for each cube, then its Guide, App and Video. **The manager opens only the QA; the QA opens and closes its team** (Video, Guide, App, then the QA). I write only to the QAs (and infra, cloud, hw in its talk), touch no app code, run no app tests, and am the only one that asks Boaz. Models and effort: `rules/all-roles.md`.

## What holds now

- A cube or infra is opened only on Boaz's word.
- The Polaris app may stay on Sonnet, medium (Boaz, 31 December: "Stay on Sonnet"): no alert, no call.
- A cube opens again: search `STATE-2026-12.md` for it, there are small things for its next QA.
- The page "Cube sessions" is built by the SessionsWatcher; I put the rows on it that the QAs send (`rules/all-roles.md`).
- GitHub Actions are off (Boaz, 29 December); only Pages publishes.
- **The Token saver belongs to the SessionsWatcher** (Boaz, 2 January 2027): it starts it once a day and shuts it down; the manager doesn't start, close or archive it. Its suggestions come into the queue as **pending**, beginning `[Token saver]`: print each pending item whole every time Boaz writes, until he has handled it.
- **The goal and who is at work:** `tools/manager/GOAL.md`. All seven cubes finished on 2 January 2027; the Redi Barrel: its guide, by Boaz's own fixes.

## Keep it true

Change "What holds now" when something big changes, and when Boaz says "save" or "clear". Replace what is old. Commit, push to the branch and to `main`.
