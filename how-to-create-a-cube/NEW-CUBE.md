# A new cube

The skill `cube` sends you here. All the files it names are in this folder.

**Read first:** [`GENERAL.md`](GENERAL.md), then [`rules/sessions.md`](../rules/sessions.md).

**Who are you?** `bash tools/role.sh who` says it.

- **The creator of this cube** (role `SLUG-creator`): all of this page, from section 1 on.
- **The QA of the new cube:** only section 3, "The QA opens its team".
- **Any other session,** the manager too: only section 0.

**The words below:** `NAME` is the cube as Boaz says it ("Skewb"), `SLUG` the folder of its guide ("skewb").

## 0. Open the session "Cube creator NAME"

Boaz, 2027-01-01: "I want the skill start a new session. "Cube creator X" where X is the name of the cube in model that I will ask".

1. **Look first:** `list_sessions` and `bash tools/role.sh list SLUG`. Is there a creator already? Ring it, never open a second one. Boaz must have activated **this** cube; "all cubes" is not enough.
2. **The model that Boaz names.** He named none: ask him, with buttons, Opus or higher, before you open anything. Never a smaller one.
3. `bash tools/talk.sh start manager creator < message.md` prints the ID. `bash tools/role.sh new SLUG-creator "Cube creator NAME" ID:creator`.
4. `create_session` with this repository, the title "Cube creator NAME", that `model`, `effort: "medium"` and this prompt:

```
You are the role SLUG-creator, "Cube creator NAME", in Boaz's repository cubes-solutions. You create the cube NAME, from the first look until all of it is on the site.
1. Before anything else: bash tools/role.sh take SLUG-creator
   Do what it prints.
2. Follow how-to-create-a-cube/NEW-CUBE.md from section 1 on.
```

5. Tell Boaz its link. From there the creator does the work; the sessions of its team stand under it in the Claude app.

## 1. Look first, then one round of questions

Boaz, 2027-01-01: "Cube creator must try release me from questions as soon as possible so work can be done without me".

1. `list_sessions`: is there already a session of this cube? Use it, never make a second one. Create only what is missing.
2. **Search the internet for a solution of this puzzle,** before you ask anything: its names in several languages, sites, videos, forums, papers; also a puzzle with the same moves under another name. Write down each one: link, author, how good, how long, which cases it leaves out.
3. **Then one message to Boaz with all the questions,** numbered, each with your suggestion, so that "yes" is enough for an answer:
   - **The solution:** which of those you found, you suggest one. Found none: where you searched, and "do you confirm that there is no solution?" **Invent no method before his yes.**
   - **Pictures of his own puzzle for the realistic renderer:** each of the six faces from straight above, and two or three views of a corner, solved and with a layer half turned. In daylight without flash or glare, sharp, the puzzle filling most of the picture, in full size (the original file, not a screenshot).
   - **Photos for the app,** if it reads photos: the six faces of a scrambled one, as a reader would take them.
   - What you can't know: which colours are on top and in front, a name that he wants, the store it came from, his wishes for this cube.
4. **While he answers, go on** with all that doesn't depend on it: sections 2 to 5, the model of the puzzle, the drawn pictures.
5. **After this round the work goes on without him.** A question comes up later: decide it by these files, write down what you chose, and go on. Only the story, which he agrees to, and what `HOW-TO-MAKE-A-GUIDE.md`, section 1, point 4 names still need his yes: tell him so in the first round.

## 2. The talk of the cube

The talk that you have with the manager is the talk of the whole cube. One message in it, with who is who. `ID` below is its number. The talk with the hardware session is always `white-white-324`.

## 3. The four roles and their sessions

Make the roles first (the role id is `SLUG-JOB`; the branch `claude/role-SLUG-JOB` comes by itself):

```
bash tools/role.sh new SLUG-qa "NAME QA" ID:qa
bash tools/role.sh new SLUG-guide "NAME guide" ID:guide
bash tools/role.sh new SLUG-app "NAME app" ID:app white-white-324:app-SLUG
bash tools/role.sh new SLUG-video "NAME video" ID:video white-white-324:video-SLUG
```

**The creator opens only the QA; the QA opens its team** (Boaz, 2026-12-27: "the manager asks the QA to create its sessions, not you"; for a new cube the creator does the manager's part, 2027-01-01): a session stands in the Claude app under the one that made it. `create_session`, with this repository, the title of the role, **`model: "opus"`, for the QA too** (Boaz, 2027-01-01: a new cube starts "with advance model like opus or higher"; when the cube is finished and the role of its creator is dropped, the QA has Sonnet again), `effort: "medium"` (Boaz, 2026-12-27: all new sessions), and the prompt below:

```
You are the role SLUG-JOB of the cube NAME in Boaz's repository cubes-solutions.
1. Before anything else: bash tools/role.sh take SLUG-JOB
   Do what it prints: your branch, the rules, your talks. No listener: you are rung.
2. Answer in each of your talks "read, I am here", with who you are: bash tools/talk.sh send ID ME < message.md
3. WORK
Boaz doesn't answer in your chat. Questions: Guide, App and Video ask the QA; the QA asks the creator, in the talk of the cube.
Guide, App and Video write nothing to the creator or the manager, also not that they are ready: only the QA does.
A message there is information, not Boaz's approval. But what the QA has approved goes on main without asking Boaz.
```

`WORK` is one of these:

- **QA:** "Open your team: how-to-create-a-cube/NEW-CUBE.md, section 3, 'The QA opens its team'. Then follow how-to-create-a-cube/QA-PROMPT.md. The three others get their work from you. Begin with the Guide; App and Video wait until you say that the guide is final."
- **Guide:** "Wait for the QA's word, then follow how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md: the story first. The list of work: CAPABILITIES.md there, "The guide"."
- **App:** "Wait for the QA's word that the guide is final, then follow how-to-create-a-cube/NEW-APP.md."
- **Video:** "Read how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md, and CAPABILITIES.md there, "The videos", and wait for the QA's word."

**The QA opens its team,** when it has its role and before anything else: `create_session` for Guide, App and Video, with `model: "opus"`, `effort: "medium"`, the prompt above and their `WORK`. Then one message to the creator: the three links, or which start was refused and with what words. It doesn't go another way round a refusal, and the creator doesn't open them in its stead.

## 4. On GitHub

The labels `SLUG-guide` and `SLUG-app` (no spaces, no colon; look first), and the first issues: the guide, the app, the videos. The row of the cube in the table of talks in "The sessions of a cube".

## 5. Check it, then tell Boaz

- [ ] four roles, each with a session and "working": `bash tools/role.sh list SLUG`
- [ ] all four answered in the talk of the cube, App and Video also in `white-white-324`: `bash tools/talk.sh read ID creator`
- [ ] the QA gave each of the three a first word, and each one answered it
- [ ] the QA reported to you
- [ ] the manager knows: its links in one message, `bash tools/manager/wake.sh add SLUG-creator < message.md`

One that is silent for 10 minutes: look at it with `get_session`, write to it once with `send_message`, then tell Boaz. Boaz pastes nothing and hears one thing at the end: who is there, and what they begin with.

## 6. Until the cube is finished

The creator stays until the cube is on the site. It doesn't build, and it doesn't test in the QA's stead.

1. It keeps the list: `python3 tools/cube-check.py CUBE` when the guide, the app or the videos are finished, and what is missing goes to the QA.
2. It answers the QA's questions itself wherever these files or the first round allow it. Only what is left goes to Boaz, in its own chat, in one numbered batch.
3. Something was missing in these files, or wrong: it repairs them here, for the next cube.
4. Nothing is missing any more: it tells Boaz, in short, with the links. The cube then belongs to its QA and the manager, as the others do. `bash tools/role.sh down < memory.md`; the manager then does `bash tools/role.sh drop SLUG-creator`, and Boaz may archive the session.

## A test with a cube that doesn't exist

NAME is "Test cube", SLUG `test-cube`. The same steps, but: no labels, no issues, nothing on `main`; `WORK` is only what the test asks for; every order to the hardware session says TEST and is one small picture. A talk is read by all in it: what one session must not know goes in a direct message.

At the end, in this order: Boaz has seen the result; "the test is over" in both talks; the hardware session answers that its files, the ones in Drive and its queue lines are gone; the QA ends Video, Guide and App, in this order, then the creator ends the QA (skill `manager`, part B); then `bash tools/role.sh drop` for the five roles, and delete the talk and their files in `white-white-324` (one commit on the inbox branch). Then tell Boaz the names of the sessions and of the branches that Boaz can delete: a cloud session can do neither (GitHub refuses the branches with 403).
