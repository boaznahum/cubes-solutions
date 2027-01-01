---
name: cube
description: Create a new cube (sessions, guide, app, videos), start a new app or its QA, or check ("sync") a cube that we have against everything a cube must have. Use it whenever Boaz says "new cube", "activate the skewb", "set up the sessions for this cube", "test cube", "new app", "an app for this cube", "QA for the X app", "sync the 3x3", "sync cube", "check the 2x2", "is something missing in the Polaris", or anything like it. Not for "sync issues" (rules/issues.md).
model: opus
---

# A cube: create or check

**First pull main:** `git fetch origin main && git merge --no-edit origin/main`, then read this again if it changed.

The work is described in `how-to-create-a-cube/`. **Read only the file of your job, and from there what it names.**

| Boaz wants | Read now, whole |
| --- | --- |
| a new cube | `how-to-create-a-cube/NEW-CUBE.md` |
| a new app for a cube that has a guide | `how-to-create-a-cube/NEW-APP.md` |
| a QA for an app | `how-to-create-a-cube/QA-PROMPT.md` |
| to check or sync a cube | `how-to-create-a-cube/CHECK-A-CUBE.md` |

What a cube must have is in `how-to-create-a-cube/CAPABILITIES.md`, the one list.

**A new cube or app starts on Opus or higher** (Boaz, 2027-01-01). The line `model: opus` above works only when Boaz types `/cube` himself. So look first: `get_session` without an id. A smaller model: open no work yourself; tell Boaz in one line which `/model` to type. Every session you open for it gets `model: "opus"`. A check can run on any model.

Boaz didn't name the cube: ask, with buttons.
