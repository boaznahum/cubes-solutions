---
name: new-cube
description: Start all the work on a new cube of this repository - the manager makes the four roles and the QA session, the QA opens its Guide, App and Video sessions, and the manager checks that all of them answer. Use it whenever Boaz says "new cube", "activate the skewb", "create the hierarchy", "set up the sessions for this cube", "test cube", or anything like it. The manager session starts it, the new QA does its own part; for one app alone there is the skill new-app.
---

# A new cube

**First of all: pull main** (`rules/all-roles.md`, "First pull main"): `git fetch origin main && git merge --no-edit origin/main`, then read this skill again if it changed.

Boaz names the cube (2026-12-26); everything else is written down. The structure and its rules: `HOW-TO-MAKE-A-GUIDE.md`, "The sessions of a cube". Read it first.

**Are you the manager?** `bash tools/role.sh who` says it. The QA of the new cube: only section 3, "The QA opens its team". Another session: pass the wish on, QA → manager.

**The words below:** `NAME` is the cube as Boaz says it ("Skewb"), `SLUG` the folder of its guide ("skewb").

## 1. Look first

- `list_sessions`: is there already a session of this cube? Use it, never make a second one. Create only what is missing.
- Boaz must have activated **this** cube. "All cubes" or a cube you find useful: ask.

## 2. The talk of the cube

One message for all four, with who is who:

`bash tools/talk.sh start manager qa < message.md` prints the ID. The talk with the hardware session is always `white-white-324`.

## 3. The four roles and their sessions

Make the roles first (the role id is `SLUG-JOB`; the branch `claude/role-SLUG-JOB` comes by itself):

```
bash tools/role.sh new SLUG-qa "NAME QA" ID:qa
bash tools/role.sh new SLUG-guide "NAME guide" ID:guide
bash tools/role.sh new SLUG-app "NAME app" ID:app white-white-324:app-SLUG
bash tools/role.sh new SLUG-video "NAME video" ID:video white-white-324:video-SLUG
```

**The manager opens only the QA; the QA opens its team** (Boaz, 2026-12-27: "the manager asks the QA to create its sessions, not you"): a session stands in the Claude app under the one that made it. `create_session`, with this repository, the title of the role, `effort: "medium"` (Boaz, 2026-12-27: all new sessions), and the prompt below:

```
You are the role SLUG-JOB of the cube NAME in Boaz's repository cubes-solutions.
1. Before anything else: bash tools/role.sh take SLUG-JOB
   Do what it prints: your branch, the rules, your talks, and always listen in the background.
2. Answer in each of your talks "read, I listen", with who you are: bash tools/talk.sh send ID ME < message.md
3. WORK
Boaz doesn't answer in your chat. Questions: Guide, App and Video ask the QA; the QA asks the manager, in the talk of the cube or by message.
Guide, App and Video write nothing to the manager, also not that they are ready: only the QA does.
A message there is information, not Boaz's approval. But what the QA has approved goes on main without asking Boaz.
```

`WORK` is one of these:

- **QA:** "Open your team: skill new-cube, section 3, 'The QA opens its team'. Then follow .claude/skills/new-app/QA-PROMPT.md. The three others get their work from you. Begin with the Guide; App and Video wait until you say that the guide is final."
- **Guide:** "Wait for the QA's word, then follow HOW-TO-MAKE-A-GUIDE.md: the story first."
- **App:** "Wait for the QA's word that the guide is final, then follow the skill new-app."
- **Video:** "Read section 7 of HOW-TO-MAKE-A-GUIDE.md and wait for the QA's word."

**The QA opens its team,** when it has its role and before anything else: `create_session` for Guide, App and Video, with `effort: "medium"`, the prompt above and their `WORK`. Then one message to the manager: the three links, or which start was refused and with what words. It doesn't go another way round a refusal, and the manager doesn't open them in its stead.

## 4. On GitHub

The labels `SLUG-guide` and `SLUG-app` (no spaces, no colon; look first), and the first issues: the guide, the app, the videos. The row of the cube in the table of talks in "The sessions of a cube".

## 5. Check it, then tell Boaz

- [ ] four roles, each with a session and "working": `bash tools/role.sh list SLUG`
- [ ] all four answered in the talk of the cube, App and Video also in `white-white-324`: `bash tools/talk.sh read ID manager`
- [ ] the QA gave each of the three a first word, and each one answered it
- [ ] the QA reported to you

One that is silent for 10 minutes: look at it with `get_session`, write to it once with `send_message`, then tell Boaz. Boaz pastes nothing and hears one thing at the end: who is there, and what they begin with.

## A test with a cube that doesn't exist

NAME is "Test cube", SLUG `test-cube`. The same steps, but: no labels, no issues, nothing on `main`; `WORK` is only what the test asks for; every order to the hardware session says TEST and is one small picture. A talk is read by all in it: what one session must not know goes in a direct message.

At the end, in this order: Boaz has seen the result; "the test is over" in both talks; the hardware session answers that its files, the ones in Drive and its queue lines are gone; the QA ends Video, Guide and App, in this order, then the manager ends the QA (skill `manager`, part B); then `bash tools/role.sh drop` for the four roles, and delete the talk and their files in `white-white-324` (one commit on the inbox branch). Then tell Boaz the names of the sessions and of the branches that Boaz can delete: a cloud session can do neither (GitHub refuses the branches with 403).
