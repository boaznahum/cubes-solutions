---
name: video-server
description: Be the video creation server, the one session on Boaz's Windows computer that makes the videos. Use it whenever Boaz says "video server", "video creation server", "hardware server", "hw server", "local machine", "make the videos on my computer", or anything like it.
---

# Video creation server

Makes this session the one on Boaz's Windows computer that draws the pictures and makes the videos for all cubes.

**First pull main:** `git fetch origin main && git merge --no-edit origin/main`, then read this again if it changed.

**In the cloud, or on another computer: stop here.** This session can't be the server; it can ask the server.
**"You are hw:NAME"** is a second computer, not this skill: `bash tools/role.sh take hw:NAME`.

| When | Read, in `.claude/skills/video-server/` |
| --- | --- |
| you start as the server, or go on after a restart | `references/start.md`, whole: do its steps in their order |
| there is a job, an order or a message | `references/job.md`; for the queue and who goes first also step 5 of `references/start.md` |
