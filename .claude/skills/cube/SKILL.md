---
name: cube
description: Discuss a cube with Boaz in a new "Cube creator X" chat, create a new cube (opens the session "Cube creator X" on the model Boaz names; guide, app, videos), start a new app or its QA, check a cube that we have against everything a cube must have, or sync: bring the list CAPABILITIES.md up to date with the newest commits. Use it whenever Boaz says "discuss the Skewb", "new cube", "activate the skewb", "set up the sessions for this cube", "test cube", "new app", "an app for this cube", "QA for the X app", "sync" (always the capabilities list, never a cube, in any chat), "sync the capabilities", "update the capabilities", "check the 2x2", "is something missing in the Polaris", or anything like it. Not for "sync issues" (rules/issues.md).
model: opus
---

# A cube: discuss, create, check, sync

**First pull main:** `git fetch origin main && git merge --no-edit origin/main`, then read this again if it changed.

The work is described in `how-to-create-a-cube/`. **Read only the file of your job, and from there what it names.**

| Boaz wants | Read now, whole |
| --- | --- |
| to discuss a cube, old or new | `how-to-create-a-cube/DISCUSS-A-CUBE.md`: in a new session "Cube creator X"; nothing changes until he says "go" |
| a new cube | `how-to-create-a-cube/GENERAL.md`, then `NEW-CUBE.md` there |
| a new app for a cube that has a guide | `how-to-create-a-cube/GENERAL.md`, then `NEW-APP.md` there |
| a QA for an app | `how-to-create-a-cube/QA-PROMPT.md` |
| to check a cube: "check the 3x3" | `how-to-create-a-cube/GENERAL.md`, then `CHECK-A-CUBE.md` there: also a session "Cube creator X" |
| the manager got a plan from a creator | `how-to-create-a-cube/WORKING-PLAN.md`, "From the plan to the work" |
| **to sync: "sync", "you sync"**, "sync the capabilities" | `how-to-create-a-cube/SYNC-CAPABILITIES.md`: it runs in a new session, one at a time |
| to add a general instruction | `how-to-create-a-cube/GENERAL.md`: his words, with the date, in "Boaz's own instructions"; push |

**"Sync" and "check" are two things** (Boaz, 2027-01-01: "you are confusing with check. Sync is that you check from the last commit in file what was changed and sync the capabilities list"):

- **Sync:** the commits since "Last commit scanned" in `CAPABILITIES.md` are read, and the **list** is brought up to date. No cube is checked, no plan, no team.
- **Check:** one **cube** is compared with the list. Its plan goes to the QA.
- **A cube is never synced, only checked** (Boaz, 2027-01-01: "no sync cube only check"). "Sync" is always the list, also in the chat of a "Cube creator X". He says "sync" with the name of a cube: ask in one line whether he means the check.
- He asks what a sync is, or you aren't sure: read `SYNC-CAPABILITIES.md` before you answer, not your memory.

What a cube must have is in `how-to-create-a-cube/CAPABILITIES.md`, the one list. A feature there that links to `how-to-create-a-cube/designs/NAME/` has its design and its building instructions in that folder: for a new cube, a new app or a check, open them and pass the link on to the team that builds it (Boaz, 2027-01-01).

**A new cube or app starts on Opus or higher** (Boaz, 2027-01-01). So the work isn't done in this chat: you open a new session, "Cube creator X", on the model that Boaz names. He named none: ask him, with buttons (`NEW-CUBE.md`, section 0). For a new app look at your own model first (`get_session` without an id); a smaller one: tell Boaz in one line which `/model` to type. A check is done in such a session too. A discussion too. For a new cube and a check the creator plans, the manager makes the team or starts the tree, and the QA works until all is done.

Boaz didn't name the cube: ask, with buttons.
