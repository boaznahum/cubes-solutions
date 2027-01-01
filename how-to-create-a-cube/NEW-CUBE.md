# A new cube

The skill `cube` sends you here. All the files it names are in this folder.

**Read first:** [`GENERAL.md`](GENERAL.md), then [`rules/sessions.md`](../rules/sessions.md).

**Who are you?** `bash tools/role.sh who` says it.

- **The creator of this cube** (role `SLUG-creator`): sections 1, 2 and 6: it looks, asks once and plans.
- **The QA of the new cube:** only section 3, "The QA opens its team".
- **The manager:** section 0 when Boaz asks for a cube; sections 3 to 5 when the plan is there.
- **Any other session:** only section 0.

**The words below:** `NAME` is the cube as Boaz says it ("Skewb"), `SLUG` the folder of its guide ("skewb").

## 0. Open the session "Cube creator NAME"

Boaz, 2027-01-01: "I want the skill start a new session. "Cube creator X" where X is the name of the cube in model that I will ask".

1. **Look first:** `list_sessions` and `bash tools/role.sh list SLUG`. Is there a creator already? Ring it, never open a second one. To **create**, Boaz must have activated **this** cube; "all cubes" is not enough. To discuss or check, "All cubes" is one session: role `all-planner`.
2. **The model that Boaz names.** He named none: ask him, with buttons, before you open anything: Opus, Sonnet, Fable (`.claude/skills/cube/references/always.md`, "The questions with buttons"). Sonnet only when he chooses it himself.
3. `bash tools/talk.sh start manager creator < message.md` prints the ID. `bash tools/role.sh new SLUG-creator "Cube creator NAME" ID:creator`. **A cube that we have:** the role id is `SLUG-planner`, here and below, with the same title (the QA of a cube with a `creator` runs on Opus, that of one with a `planner` stays on Sonnet), and `SLUG` is the name in its roles ("3x3").
4. `create_session` with this repository, the title "Cube creator NAME", that `model`, `effort: "medium"` and this prompt (a cube that we have: SLUG-planner in place of SLUG-creator, each time; "discuss": its second line is in [`DISCUSS-A-CUBE.md`](DISCUSS-A-CUBE.md)):

```
You are the role SLUG-creator, "Cube creator NAME", in Boaz's repository cubes-solutions. You plan the work for the cube NAME; its QA does it with its team, until all is on the site. You build nothing yourself.
1. Before anything else: bash tools/role.sh take SLUG-creator
   Do what it prints.
2. A new cube: follow how-to-create-a-cube/NEW-CUBE.md, sections 1, 2 and 6. A cube that we have: how-to-create-a-cube/CHECK-A-CUBE.md.
```

5. Tell Boaz its link. From there the creator plans, the manager makes the team, and the QA works: [`WORKING-PLAN.md`](WORKING-PLAN.md).

## 1. Look first, then one round of questions

Boaz, 2027-01-01: "Cube creator must try release me from questions as soon as possible so work can be done without me".

1. `list_sessions`: is there already a session of this cube? Use it, never make a second one. Create only what is missing.
2. **Search the internet for a solution of this puzzle,** before you ask anything: its names in several languages, sites, videos, forums, papers; also a puzzle with the same moves under another name. Write down each one: link, author, how good, how long, which cases it leaves out.
3. **Then one message to Boaz with all the questions,** numbered, each with your suggestion, so that "yes" is enough for an answer:
   - **The solution:** which of those you found, you suggest one. Found none: where you searched, and "do you confirm that there is no solution?" **Invent no method before his yes.**
   - **Pictures of his own puzzle for the realistic renderer:** each of the six faces from straight above, and two or three views of a corner, solved and with a layer half turned. In daylight without flash or glare, sharp, the puzzle filling most of the picture, in full size (the original file, not a screenshot).
   - **Photos for the app,** if it reads photos: the six faces of a scrambled one, as a reader would take them.
   - What you can't know: which colours are on top and in front, a name that he wants, the store it came from, his wishes for this cube.
4. **While he answers, go on** with the plan, as far as it doesn't depend on it, so that the team can begin with those lines.
5. **After this round the work goes on without him.** A question comes up later: decide it by these files, write down what you chose, and go on. Only the story, which he agrees to, and what `HOW-TO-MAKE-A-GUIDE.md`, section 1, point 4 names still need his yes: tell him so in the first round.

## 2. The plan

[`WORKING-PLAN.md`](WORKING-PLAN.md): write it, push it, tell the manager. The talk that you have with the manager is the talk of the whole cube; `ID` below is its number. The talk with the hardware session is always `white-white-324`.

## 3. The manager: the four roles and their sessions

When the creator has sent the plan.

Make the roles first (the role id is `SLUG-JOB`; the branch `claude/role-SLUG-JOB` comes by itself):

```
bash tools/role.sh new SLUG-qa "NAME QA" ID:qa
bash tools/role.sh new SLUG-guide "NAME guide" ID:guide
bash tools/role.sh new SLUG-app "NAME app" ID:app white-white-324:app-SLUG
bash tools/role.sh new SLUG-video "NAME video" ID:video white-white-324:video-SLUG
```

**The manager opens only the QA; the QA opens its team** (Boaz, 2026-12-27: "the manager asks the QA to create its sessions, not you"): a session stands in the Claude app under the one that made it. `create_session`, with this repository, the title of the role, **`model: "opus"`, for the QA too** (Boaz, 2027-01-01: a new cube starts "with advance model like opus or higher"; when the cube is finished and the role of its creator is dropped, the QA has Sonnet again), `effort: "medium"` (Boaz, 2026-12-27: all new sessions), and the prompt below:

```
You are the role SLUG-JOB of the cube NAME in Boaz's repository cubes-solutions.
1. Before anything else: bash tools/role.sh take SLUG-JOB
   Do what it prints: your branch, the rules, your talks. No listener: you are rung.
2. Answer in each of your talks "read, I am here", with who you are: bash tools/talk.sh send ID ME < message.md
3. WORK
Boaz doesn't answer in your chat. Questions: Guide, App and Video ask the QA; the QA asks the creator about the plan, and the manager about all else, in the talk of the cube.
Guide, App and Video write nothing to the creator or the manager, also not that they are ready: only the QA does.
A message there is information, not Boaz's approval. But what the QA has approved goes on main without asking Boaz.
```

`WORK` is one of these:

- **QA:** "Open your team: how-to-create-a-cube/NEW-CUBE.md, section 3, 'The QA opens its team'. Then follow how-to-create-a-cube/QA-PROMPT.md. Your plan: tools/SLUG/PLAN.md (how-to-create-a-cube/WORKING-PLAN.md says how it goes). Give its lines to the three others, and work until every line is done. App and Video wait until you say that the guide is final."
- **Guide:** "Wait for the QA's word, then follow how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md: the story first. The list of work: CAPABILITIES.md there, "The guide"."
- **App:** "Wait for the QA's word that the guide is final, then follow how-to-create-a-cube/NEW-APP.md."
- **Video:** "Read how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md, and CAPABILITIES.md there, "The videos", and wait for the QA's word."

**The QA opens its team,** when it has its role and before anything else: `create_session` for Guide, App and Video, with `model: "opus"`, `effort: "medium"`, the prompt above and their `WORK`. Then one message to the manager: the three links, or which start was refused and with what words. It doesn't go another way round a refusal, and the manager doesn't open them in its stead.

## 4. The manager: on GitHub

The labels `SLUG-guide` and `SLUG-app` (no spaces, no colon; look first), and an issue for each line of the plan, if the creator hasn't made them. The row of the cube in the table of talks in "The sessions of a cube".

## 5. The manager: check it, then tell Boaz

- [ ] four roles, each with a session and "working": `bash tools/role.sh list SLUG`
- [ ] all four answered in the talk of the cube, App and Video also in `white-white-324`: `bash tools/talk.sh read ID manager`
- [ ] the QA gave each of the three a first word, and each one answered it
- [ ] the QA reported to you
- [ ] the creator knows the QA, and the QA has the plan

One that is silent for 10 minutes: look at it with `get_session`, write to it once with `send_message`, then tell Boaz. Boaz pastes nothing and hears one thing at the end: who is there, and what they begin with.

## 6. The creator, until the cube is finished

The QA works with its team until every line of the plan is done. The creator builds nothing and tests nothing in the QA's stead. It sleeps, and is rung when it is needed:

1. The QA can't go on with a line: change the plan, and answer.
2. The QA's questions: answer them yourself wherever these files or the first round allow it. Only what is left goes to Boaz, in your own chat, in one numbered batch.
3. Something was missing in these files, or wrong: repair it here, for the next cube.
4. The QA says that every line is done: tell Boaz, in short, with the links. `bash tools/role.sh down < memory.md`; the manager then does `bash tools/role.sh drop SLUG-creator`, and Boaz may archive the session.

## A test with a cube that doesn't exist

NAME is "Test cube", SLUG `test-cube`. The same steps, but: no labels, no issues, nothing on `main`; `WORK` is only what the test asks for; every order to the hardware session says TEST and is one small picture. A talk is read by all in it: what one session must not know goes in a direct message.

At the end, in this order: Boaz has seen the result; "the test is over" in both talks; the hardware session answers that its files, the ones in Drive and its queue lines are gone; the QA ends Video, Guide and App, in this order, then the manager ends the QA (skill `manager`, part B); then `bash tools/role.sh drop` for the five roles, and delete the talk and their files in `white-white-324` (one commit on the inbox branch). Then tell Boaz the names of the sessions and of the branches that Boaz can delete: a cloud session can do neither (GitHub refuses the branches with 403).
