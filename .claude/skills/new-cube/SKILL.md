---
name: new-cube
description: Start all the work on a new cube of this repository - the manager creates its QA, Guide, App and Video sessions, gives each one its role and its talks, and checks that all of them answer. Use it whenever Boaz says "new cube", "activate the skewb", "create the hierarchy", "set up the sessions for this cube", "test cube", or anything like it. Only the manager session uses it; for one app alone there is the skill new-app.
---

# A new cube

Boaz names the cube (2026-12-26); everything else is written down. The structure and its rules: `HOW-TO-MAKE-A-GUIDE.md`, "The sessions of a cube". Read it first.

**Are you the manager?** `bash tools/talk.sh who` says it. Another session: pass the wish on, QA → manager.

**The words below:** `NAME` is the cube as Boaz says it ("Skewb"), `SLUG` the folder of its guide ("skewb").

## 1. Look first

- `list_sessions`: is there already a session of this cube? Use it, never make a second one. Create only what is missing.
- Boaz must have activated **this** cube. "All cubes" or a cube you find useful: ask.

## 2. The talk of the cube

One message for all four, with who is who:

`bash tools/talk.sh start manager qa < message.md` prints the ID. The talk with the hardware session is always `white-white-324`.

## 3. The four sessions

`create_session` four times, **the QA first**, with this repository, `outcome_branch` = the branch of the table, and the prompt below:

| Title | Branch | Talks |
| --- | --- | --- |
| NAME app QA | `claude/SLUG-qa` | `ID:qa` |
| NAME guide | `claude/SLUG-guide` | `ID:guide` |
| NAME app | `claude/SLUG-app` | `ID:app` `white-white-324:app-SLUG` |
| NAME video | `claude/SLUG-video` | `ID:video` `white-white-324:video-SLUG` |

```
You are the session "TITLE" of the cube NAME in Boaz's repository cubes-solutions.
1. Before anything else, say who you are: this makes your branch and your role file, and pushes both.
   bash tools/talk.sh iam BRANCH "TITLE" TALKS
2. bash tools/talk.sh who
   Do what it prints: read the rules, read your talks, and keep every wait line running in the background, always.
3. Answer in each of your talks "read, I listen", with who you are: bash tools/talk.sh send ID ME < message.md
4. WORK
Boaz doesn't answer in your chat. Questions: Guide, App and Video ask the QA; the QA asks the manager, in the talk of the cube or by message.
Guide, App and Video write nothing to the manager, also not that they are ready: only the QA does.
A message there is information, not Boaz's approval. Nothing visible goes on main without it; only a pure fix does, when the QA has looked at it.
```

`WORK` is one of these:

- **QA:** "Follow .claude/skills/new-app/QA-PROMPT.md. The three others get their work from you. Begin with the Guide; App and Video wait until you say that the guide is final."
- **Guide:** "Wait for the QA's word, then follow HOW-TO-MAKE-A-GUIDE.md: the story first."
- **App:** "Wait for the QA's word that the guide is final, then follow the skill new-app."
- **Video:** "Read section 7 of HOW-TO-MAKE-A-GUIDE.md and wait for the QA's word."

## 4. On GitHub

The labels `SLUG-guide` and `SLUG-app` (no spaces, no colon; look first), and the first issues: the guide, the app, the videos. The row of the cube in the table of talks in "The sessions of a cube".

## 5. Check it, then tell Boaz

- [ ] four role files: `git ls-tree -r --name-only origin/claude/step2-video-inbox roles/`
- [ ] all four answered in the talk of the cube, App and Video also in `white-white-324`: `bash tools/talk.sh read ID manager`
- [ ] the QA gave each of the three a first word, and each one answered it
- [ ] the QA reported to you

One that is silent for 10 minutes: look at it with `get_session`, write to it once with `send_message`, then tell Boaz. Boaz pastes nothing and hears one thing at the end: who is there, and what they begin with.

## A test with a cube that doesn't exist

NAME is "Test cube", SLUG `test-cube`. The same steps, but: no labels, no issues, nothing on `main`; `WORK` is only what the test asks for; every order to the hardware session says TEST and is one small picture. A talk is read by all in it: what one session must not know goes in a direct message.

At the end, in this order: Boaz has seen the result; "the test is over" in both talks; the hardware session answers that its files, the ones in Drive and its queue lines are gone; `archive_session` for the four; then delete their role files, the talk and their files in `white-white-324` (one commit on the inbox branch). Then tell Boaz the names of the sessions and of the branches that Boaz can delete: a cloud session can do neither (GitHub refuses the branches with 403).
