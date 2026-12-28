# How to make a cube guide

Everything needed for one puzzle, from the first look to the videos: the story, the page, the pictures, the cheat sheets, the videos, the two languages, the files. It holds for every puzzle. What is true for one puzzle only is in that puzzle's `README.md`.

- **The rules are here, and only here.** [`CLAUDE.md`](CLAUDE.md), which every session loads by itself, holds only what must never be missed and points here. A new rule from Boaz goes in this file, with its date. If the two ever disagree, tell Boaz; don't pick one.
- What each guide still lacks: its GitHub issue, "NAME guide: what is still missing"; [`TODO.md`](TODO.md) links them all. Folders and the site: [`README.md`](README.md).
- Good examples: step pages, Five Axis 5x5 and bandaged 5x5; realistic pictures, bandaged 5x5 and beginner 3x3; videos, beginner 3x3.

## 1. How we work

1. **Ask where the method comes from.** Every source is credited by name with a link.
2. **Story first** (section 2). Boaz agrees to it before any step is written.
3. **One step at a time:** model, text, pictures, checks, then show it.
4. **Push, don't ask.** Check it, push to `main`, look at the live page, tell Boaz. So since 2026-12-25 for fixes, 2026-12-26 for documents ("Push we don't need to ask"), and since 2026-12-27 for everything new:
   **"All sessions can push after qa approval"** (Boaz, 2026-12-27, in the manager's chat). So an App, Guide or Video session pushes to `main` when its QA has approved exactly that commit, and doesn't wait for a word of Boaz in its own chat. `.claude/settings.json` allows it in this form: `git push origin HEAD:main` (or a commit in place of `HEAD`), as a command of its own; never forced.
   **New things are not shown first any more: publish, and Boaz reviews on the site** (Boaz, 2026-12-27: "in case of doubt just push , you know what just publish make sure all issues finished then lets me review app and dic"). So: the QA approves, the session pushes, the issue gets `live-check`, and the manager tells Boaz what is new and where to look. When all issues of an app or a guide are done, Boaz reviews it as a whole. Not covered: what costs money, what deletes something, closing an issue, a video for YouTube, `need-confirmation`.
5. **A question is not an order.** When Boaz asks or discusses, answer in short; change things when he says so.
6. **Order:** guide, cheat sheets, realistic pictures, videos. The cheat sheet waits until the guide is finished; the videos wait until the guide is final and on `main`.
7. **No session leaves a script behind** (Boaz, 2026-12-21). Every script written for the work (searches, tests, figure or screenshot helpers) goes in `tools/<guide>/`, shared ones in `tools/`, from the start. It imports the guide's `model.py`, never a copy, opens with a docstring (what it is for, how to run it), and is committed with the work that used it. The scratch folder is only for output. A Stop hook runs `tools/scratch-scripts-check.py` and stops the session until this is right. Videos never go in git.
8. Keep it simple: the fewest buttons, options and patterns to remember.
9. **An app that reads photos keeps its sets of photos** (Boaz, 2026-12-25): the made-up ones and those of each of his own cubes. After every change of the reader, all of them must still be read. The 3x3 app: `apps/beginner-3x3/README.md`, "The sets of photos". Its first real sets stay in his private Drive.
   - **Every set that he loads and that is read wrong goes into the repository** (Boaz, 2026-12-26: "every time I load a set that fails, add it to the test set"), in `apps/<app>/test/sets/NAME/`: six photos, about 1200 px wide, without EXIF (it holds the place), and a `truth.json`. The repository is public: nothing but the cube and the table may be in the photo; a person or a private paper: ask him first.
   - **In this order:** agree with him on the right cube; add the set, and see that the test fails; an issue; the app session makes the fix; **before it is published** the new set and all other sets must be read right; tell him if the fix helped and if the others are still recognized.

### Boaz's comments are GitHub issues (Boaz, 2026-12-25)

[The issues](https://github.com/boaznahum/cubes-solutions/issues), for every cube, guide, app and video. No list anywhere else.

- **Topic:** the title starts with it, "3x3 app: ...", "3x3 guide: ...", and the issue has a label with the same name, with a hyphen: `3x3-app`. **Labels have no spaces and no colon** (Boaz, 2026-12-26: the GitHub app can't search for a name in quotes). If Boaz leaves one out, add it. A new topic gets a new label.
- **Status:** every open issue has exactly one of the status labels of this table, always, only an "All apps" issue may have more (Boaz, 2026-12-25: "#21 has no status"). A GitHub Action (`.github/workflows/issue-status.yml`) gives a new one `todo` and takes that off when it gets another status. Whoever makes an issue looks that it is there.

| On GitHub | Means |
|---|---|
| Open, `todo` | Nobody works on it yet, not live |
| Open, `working` | A session works on it, not live |
| Open, `blocked` | Ready or begun, but hidden from readers or waiting for an answer of Boaz; not live. The last comment says what it waits for |
| Open, `live-check` | On the site, and **everyone sees it**; Boaz looks at it |
| Closed as duplicate, "Goes on in #38" | An old copy of an issue for all apps (until 2026-12-27); the work goes on there |
| Closed | Boaz checked it. **Only he closes,** or a session when he tells it to |

- **Everything that is done gets `live-check`** (Boaz, 2026-12-26: "always put a label"). Boaz goes over that list, tests, and then says which to close. Only a part of an issue is live? That part gets an issue of its own with `live-check`, and what to look at.
- **Hidden is not live** (Boaz, 2026-12-25: "You hide feature you cannot label it is live, label it as blocked or something"). What only shows at a special address, on one phone or after a secret step is `blocked`, and Boaz gets a question with buttons at once, not a line in a comment. Before `live-check`: look at the live page as a new reader, on a phone that has never opened it, at the normal address, and without scrolling to find a button.
- **`feature`** (Boaz, 2026-12-25): this label too, for something new that the reader gets, or a new way it works. Not for a fault, better words, or a tool of ours. Whoever makes an issue decides it.
- **`need-confirmation`** (Boaz, 2026-12-26): a session opens an issue without asking him. Is it the session's own suggestion, and not his words or a plain bug? Then it gets this label and the status `blocked`, and its first line says so. Nobody starts before he says yes there; then both labels go away and `todo` comes. Does it fit all apps? Then as "All apps", below.
- **Every new bug and every new feature: does it touch the other cubes too?** (Boaz, 2026-12-27: the manager makes sure "all new bug is it relevant or not".) The QA that opens it writes the answer in the issue, "Other cubes: ...", and tells the manager. The manager asks the other QAs; each one tries it on its own app and answers "yes" or "no", with the reason. One "yes" or more: it is an "All apps" issue, with a line for each app. The table "The features" in `apps/HOW-TO-MAKE-AN-APP.md` has no empty place: yes, an issue number, or "no" with the reason.
- **"cube infra: ..."** (Boaz, 2026-12-26): a bug or a wish in code that all apps share gets one issue, label `cube-infra`, : `apps/HOW-TO-MAKE-AN-APP.md`, "Shared code". What isn't shared goes on as below.
- **"All apps: ..."** (Boaz, 2026-12-27: "Yes merge"; before, each app had a copy): **one issue for each wish, no copies.** A new wish of Boaz for an app starts as one; the session that hears it opens it and tells the manager.
  1. At the top, under "Where it stands", one line for each app in the table "The apps" of [`apps/HOW-TO-MAKE-AN-APP.md`](apps/HOW-TO-MAKE-AN-APP.md) (a guide too, if it is touched), in this form, because `tools/app-page-check.py` reads it: `- [ ] 3x3 app: todo`, `- [ ] 3x3 app: working`, `- [ ] 3x3 app: live, Boaz looks. To check: ...`, `- [ ] 3x3 app: no: the reason`. Below it Boaz's words. Example: #188.
  2. Labels: `all-apps`; the label of every app whose line isn't ticked (so a search for `3x3-app` finds it); `feature` and the priority; and the status. Here, and only here, more than one status may stand: `todo` and `live-check` when it is live in one app and not begun in another.
  3. An app that has it live: change its line and the status labels, no comment needed. Comments begin with the app: "3x3 app: ...". Edit only your own line, and read the issue again just before.
  4. **Only Boaz's word ticks a line.** "Good in the 3x3": tick it, take `3x3-app` off. All lines ticked, or "no": close it.
  5. **A new app:** each open wish gets a line and its label. A closed one stays closed: the new app has it from its first version, and its QA tests it. Something is missing there: an issue of its own, for that app.
  6. **Found again later in one app:** open the same issue again, only for that app: its label comes back, its line is unticked and names the version. The others stay ticked. The QA adds a test for it.
- **Priority** (Boaz, 2026-12-25): the label `urgent` comes before everything else, no label is normal, `later` only when nothing else is left. The same priority: the lowest number first. Boaz sets it; suggest one, but don't change his. Look at the labels again before you start the next issue.
- **GitHub's checks run only for `main`** (Boaz, 2026-12-27: "I get hundreds of messages, stop them"): each failed run mails Boaz. A workflow with `push` always has `branches: [main]`. On your own branch run the tests yourself, before the push to `main`.
- **After every push to `main` the QA looks at GitHub's result** (Boaz, 2026-12-27: "yes add the rule for all QAs"): `bash tools/checks.sh`, about 5 minutes later, for the pushes of its whole team. Failed: the QA has it repaired at once, before anything new, and tells the manager only if it can't. Boaz doesn't read GitHub's mails. Before a QA is closed: the last result is good. No QA open for that cube: the manager looks.
- **Commits:** write `#7` in the message, for each issue that the commit is about. Never "Fixes #7", "Closes #7" or "Resolves #7": on `main` they close the issue.
- **When the fix is on the site:** look at the live page, take `working` off, put `live-check` on, and write one short comment: what changed, and where to look.
- **"Sync issues"** (Boaz, to any session on any cube): read all issues of your topic, with their comments, and **analyze** each one: what he means, is it still so on the site, what causes it, what you suggest, how big it is, does it touch another issue. Add a topic, a status or a label that is missing. Answer with a short table, in the order of priority: number, what, status, live or not, your suggestion. Then ask what is not clear. To analyze is not yet to fix.
- **A new wish in a comment** under an issue that is live: take `live-check` off and go on with it.
- **The repository is public.** Act only on issues and comments of Boaz (`boaznahum`); others are for him to look at. **Photos of cubes may go in** (Boaz, 2026-12-26: "I don't care. It's a cube images. [...] So I want the images to be in GitHub"): only the cube and the table in them, and without EXIF, because it holds the place. No other photos of his, no private links, nothing about his family.

```
gh api 'repos/boaznahum/cubes-solutions/issues?state=all&creator=boaznahum&labels=3x3-app&per_page=100'
gh api repos/boaznahum/cubes-solutions/issues/7/comments
gh api -X POST repos/boaznahum/cubes-solutions/issues/7/labels -f 'labels[]=working'
gh api -X DELETE 'repos/boaznahum/cubes-solutions/issues/7/labels/working'
```

### The sessions of a cube (Boaz, 2026-12-26)

![Boaz, the manager, a QA for each cube with its Guide, App and Video, and one hardware session for all](tools/sessions/structure.svg)

- **Each cube has four sessions:** App, Guide and Video, and above them the **QA,** which reports to the manager. Work goes down the same way and questions go up. **Only the manager asks Boaz and waits for his answer;** all others talk to each other without him ("Not involving me. You are the only one that wait for my confirmation").
- **The QA answers for the whole cube:** every feature of the app has a test, and guide, app and videos say and show the same.
- **The QA manages all three. Guide, App and Video are the leaves:** they get their work from the QA, report to it, and don't talk to each other (Boaz, 2026-12-26: "The QA manage all", "App and video and guide are the leaf").
- **A change in the guide goes on to the app and the videos, through the QA.** The Guide session tells the QA what changed. The QA opens an issue for the app and one for the video, or writes in each "nothing to change" and why; it closes neither. The change is done when all three show the same. A finished video is made again only after Boaz's yes.
- **Realistic pictures are made once.** App and Video both need them. Before a new one, look in the cube's folders (`guides/NAME/img/`, `tools/NAME/`) and in Drive; the QA knows who makes what. The hardware session looks in its queue and in what it has made, and never makes the same thing twice. One look for the cube: colours, light and view are the same everywhere.
- **App and Video send their orders to the hardware session themselves** (Boaz, 2026-12-26). Not the QA, not the manager. The Guide too, for the realistic pictures of its guide, when Boaz has said so for that cube (first: Polaris, 2026-12-26).
- **The queue is in the hardware session, on its computer, not in the inbox:** no message waits. It takes each order at once, puts it in its queue (a file, so that a restart loses nothing) and answers at once: the place in the queue, or "already made" and where. It draws one thing at a time, in the background, so that it can go on reading.
- **Conflict: more than one task in the queue, of different cubes.** The hardware session asks the manager who goes first, and the manager asks Boaz. **No answer in 10 minutes: the first one in the queue goes first.** The hardware session keeps the time itself. The manager asks Boaz in the text of its chat, **never with buttons: an open question with buttons holds the whole session**, and until somebody answers it reads no talk and writes nothing (seen 2026-12-26: two hours). Only for this does the hardware session write to the manager.
- **Every question of the hardware session for Boaz goes to the manager** (Boaz, 2026-12-27: "Why it cannot ask you? You need to ask me"), in its talk, `white-white-324`: also "may I install this?". The manager asks Boaz and writes the answer there, in Boaz's own words. No question and no window with buttons on the computer at home, where Boaz often isn't. An installation still needs Boaz's yes.
- **A reserve in Google Cloud** (Boaz, 2026-12-26: "in case my hardware fail", #143): the session "Cloud hardware (reserve)", `cloud` in the same talk. It takes orders only when the manager says that the computer at home is out.
- **How they talk:** `send_message`; where it is blocked, the git inbox below. The hardware session is always reached through the inbox. Boaz passes the first prompt once; after that nobody needs him. Each session keeps `bash tools/role.sh listen` running in the background: it hears all talks of its row:
- **Never use `FETCH_HEAD` in the repository folder:** the listener fetches the inbox branch at any moment, so it can be the inbox and not what you fetched (2026-12-27, the hardware session). Use the name of the branch: `git fetch origin main && git rebase origin/main`.
- **A direct message is refused: the inbox, at once** (Boaz, 2026-12-27: "memorize, I don't want to repeat it"). Write it in the talk of that session. Don't ask Boaz, and don't give Boaz a box to paste.

| Session | Talk of its cube | Talk with the hardware session, `white-white-324` |
| --- | --- | --- |
| 3x3: QA, App, Guide, Video | `blue-yellow-188` as `qa`, `app`, `guide`, `video` | App `app-3x3`, Video `video-3x3` |
| Bandaged 5x5: QA, App, Guide, Video | `orange-orange-704` as `bandaged-qa`, `bandaged-app`, `guide`, `video` | App `app-bandaged`, Video `video-bandaged` |
| Skewb: QA, App, Guide, Video | `orange-green-798` as `qa`, `app`, `guide`, `video` | App `app-skewb`, Video `video-skewb` |
| Polaris: QA, App, Guide ("Polaris Cube handoff guide"), Video | `orange-green-242` as `qa`, `app`, `guide`, `video` | App `app-polaris`, Video `video-polaris`, Guide `guide-polaris` |
| 2x2 (the ordinary one): QA, App, Guide, Video | `blue-blue-773` as `qa`, `app`, `guide`, `video` | App `app-2x2`, Video `video-2x2` |
| Five Axis 5x5: QA, Guide (no App, no Video) | `red-blue-297` as `qa`, `guide` | Guide `guide-five-axis-5x5` |
| Hardware | | `hw` |
| Cloud hardware (reserve) | | `cloud` |
| Manager | | `manager`, only for "who goes first?" |

- **A session is known by its role id, not by its branch** (Boaz, 2026-12-27): CUBE-JOB, `3x3-qa`, `bandaged-app`, `skewb-guide`, `polaris-video`; and `manager`, `infra`, `cloud`, `hw`. `roles/ID.md` on the inbox branch says which session has it now, whether it works or is ready to end, and its talks. Its work goes to the branch `claude/role-ID`, whatever branch it is on; its memory is `memory/ID.md`. At every start, also after a clear, `bash tools/role.sh who` runs by itself and tells the session its role, its memory and its talks.
- **To start a role again, in a new session or after a clear: the skill `manager`** (Boaz, 2026-12-27: "I don't need to remember all the ids, the skill will ask"). The manager opens the QA of a cube, **the QA opens its Guide, App and Video** (Boaz, 2026-12-27: "the manager asks the QA to create its sessions, not you"), so that the list of the Claude app shows who leads whom; the manager gives Boaz the links ("it is part of the skill"). For one session alone: `/manager`, and it asks with buttons which cube and which job; or Boaz says only "You are the 3x3 QA". `tools/role.sh take ID` does the rest: branch, memory, talks, whom it reports to. With that sentence Boaz allows the session to work and push on the branch of the role. It refuses when another session still has the role and isn't ready to end: never two with one role.
![What a role is; ending the sessions of a cube; starting them again](tools/sessions/roles.svg)

- **Before sessions end: "prepare to shut down"** (Boaz, 2026-12-27), the same skill in the manager's session. Each session of the cube stops, commits everything and runs `tools/role.sh down < memory.md`, which pushes its work to the branch of the role whatever branch it is on, keeps its memory, and says that it is ready. In the memory: what is in work and how far, what waits for whom, how to test, what was tried and didn't work, what Boaz said that stands nowhere else. Nothing private: the branch is public. When all are ready and Boaz has said "go", they are closed in this order: Video, Guide, App, and the QA last (Boaz, 2026-12-27); the QA ends its team, the manager ends the QA. `tools/role.sh save < memory.md` keeps work and memory in between, without an end.
- **An idle session is closed** (Boaz, 2026-12-27: "shutdown any idle"): only about 20 sessions run at once. The manager closes who has nothing in work, after it has saved its memory, and the role starts again when there is work: the QA by the manager, one of its team by the QA.
- **The manager after a clear** (Boaz, 2026-12-26: "I need a way to continue this session after clear"): its memory is `tools/manager/STATE.md`; `role.sh who` names it at every start. The manager brings it up to date before a clear and after something big, and pushes it to `main`.
- **A new cube** (the skill `new-cube`) that Boaz activates: the manager makes the four roles, their talk, the labels and the first issues, and the session "NAME QA"; the QA opens "NAME guide", "NAME app" and "NAME video" and gives each its text; the manager sees that each one answers. The Guide begins; App and Video read the rules and wait until the QA says that the guide is final.
- **No answer in a talk for 15 minutes, and you wait for it:** send that session a direct message, or tell the manager (2026-12-26: two hours were lost, because nobody did). To the hardware session a direct message is blocked: tell the manager.
- **A question about something to look at comes with the picture itself, in the chat, right above the question** (Boaz, 2026-12-26: "you don't send me the picture. It's very difficult"). Each time it is asked, also the second time: not "the picture above", and not only a link. Nothing is drawn yet? Then make a picture of how it would look, and ask after that.
- **Never a GitHub link for something that Boaz has to look at** (Boaz, 2026-12-26: "My company phone prevent me to look on GitHub"). **A picture: in the chat; many of them: a Claude artifact. A guide to read: a Google Doc.** The manager makes them, so the QA sends it the branch and what is new. **A guide that isn't finished goes on the site as `preview/NAME/`,** which no page links to ("don't add it to the main page, so only us can read it", Boaz, 2026-12-26): `tools/guide-preview.py`, always the same address, no question before each push. The live guide changes only after his yes; then `preview/NAME/` goes.
- **Everything for Boaz waits in one queue, until Boaz says "next q", no matter what** (Boaz, 2026-12-27: "everything goes to queue from now, till i ask next q, no matter what"): questions and news, also what is live, ready to look at, broken or stopped. The list and its rules: `tools/manager/QUESTIONS.md`. The manager's message ends with a short line, "5 questions, 2 tasks", in bold on its own line, without the kinds that are empty; the order is pending, answers, notifications, questions, tasks; long-term tasks have their own list, outside the queue; one item comes for each "next q". It replaces the rule of the same day that a notification is told at once.
- **The manager passes photos on and doesn't look at them** (Boaz, 2026-12-27: "I don't [want] you to spend time and token to look on photos, move them to session"). `python3 tools/manager/photos.py GUIDE PHOTO ...` takes the place data out and saves them in `tools/<guide>/photos/`; commit, one line to the QA, done. The Guide or App session looks at them, first of all whether anything but the puzzle and the table can be seen (then it cuts that off), and writes names and the README. The same for documents and videos from Boaz.
- **Every question to Boaz starts with where it comes from** (Boaz, 2026-12-26: "Because there are a lot of sessions"): **[3x3 app]**, **[3x3 guide]**, **[Bandaged QA]**, **[Manager]**. In the text of a question with buttons too. Buttons only when Boaz is in the chat at that moment and no session waits for the manager; else as text. A QA writes it already in its message to the manager.
- **The manager looks after them:** it knows which session of each cube is there, silent or missing, and tells Boaz.

### To save the weekly limit (Boaz, 2026-12-28: "yes, save the rules")

**The page "Cube sessions": each QA writes its team's rows itself** (Boaz, 2026-12-28: "let the QA sessions update the page")

- When a session of your cube starts, finishes something or is blocked by another session, you (the QA) run `python3 tools/manager/row.py STATE "TEXT" --session ID` (your own row: without `--session`) and pass what it prints as `ops` to one `db_write` on the artifact "Cube sessions" (its slug: `list_artifacts`, query "Cube sessions"). Don't publish the page.
- **No message to the manager for the page.** Message the manager only when Boaz must answer or look, when a session is stuck, or when another cube is concerned.
- "Blocked by you", "archived", "closed", a new session and the queue stay with the manager.

**The SessionsWatcher restarts the manager and the QAs every two hours** (Boaz, 2026-12-28; it takes the place of asking for `/clear`)

- A session of its own, "SessionsWatcher" (role `sessions-watcher`, Sonnet, medium; skill `sessions-watcher`). A script looks every half hour; the session wakes only when somebody is due.
- Its message "you are restarted now" is top priority: keep everything, `role.sh down`, stop. It archives you and starts a new session in your role.
- It never ends a session that isn't ready, waits for a permission, or where Boaz typed in the last 15 minutes.
- **The page "Cube sessions" is made by the SessionsWatcher,** not by the manager. The manager may edit `TODO`, `DO` and `VIDEOS` in `sessions_page.py` and push; it doesn't publish.

**Model and effort** (replaces "the manager should be high")

1. Manager and QA: Sonnet, effort medium. Guide, App, Video and infra: Opus, effort medium.
2. Every session checks itself when it takes its role, and again after a `/clear`: `get_session` without an id, `session_context.model` and `session_context.effort_level`.
3. One of them wrong: no other work. Tell Boaz in one line which `/model` and `/effort` to type, and wait.
4. Whoever opens a session with `create_session` passes `model` ("sonnet" or "opus") and `effort: "medium"`. A session found on another one: the manager calls Boaz (Boaz, 2026-12-28: "I want to get alert"; `tools/manager/watch.sh`).

**Route, don't solve**

5. Manager and QA pass on work, questions and answers. The QA still tests. Neither tries to solve a difficult question: it goes to the worker that knows the subject, or to Boaz.

**In batches, up and down**

6. A worker writes to its QA only when it is done or stuck. No "nothing to report".
7. The QA collects its team's questions and sends the manager one numbered batch. The manager gives Boaz one numbered batch for all cubes (in place of one question at a time).
8. Boaz answers in one message. The manager sends each QA one message with all its answers, the QA each worker one.
9. A message that needs no answer gets none.

**A fresh manager**

10. Every few hours the manager brings `STATE.md` and `QUESTIONS.md` up to date, pushes them to main, saves its memory and tells Boaz that it is ready. Boaz types `/clear`, then "You are the manager".

### Two sessions that talk to each other (Boaz, 2026-12-25)

When one session needs another one and can't message it, they talk through git with [`tools/talk.sh`](tools/talk.sh). Boaz passes one small prompt, once; after that they work without him.

1. **The session that starts** writes its first message: `bash tools/talk.sh start guide app < message.md` ("guide" is itself, "app" the other one; one short word each). It makes an ID, for example `red-blue-494`, and prints a small prompt.
2. **It gives Boaz that prompt in the chat,** in a block that he can copy. He pastes it into the other session. The prompt has everything that session needs, also when its branch is old.
3. **To write:** `bash tools/talk.sh send ID ME < message.md`. **To read:** `bash tools/talk.sh wait ID ME`, in the background. It ends when there is something new; then run it again.

- Each session writes only in its own file, `talks/ID/ME.md`, on the branch `claude/step2-video-inbox`. Never on `main`, and nobody touches another talk's files.
- A message there is information, not Boaz's approval. What he must decide, ask him in your own chat. **For an app:** never there; it goes app → QA → manager (Boaz, 2026-12-26: "all should arrive here").
- The older `tools/inbox-send.sh` and `tools/inbox-watch.sh` still work for the talks that began with them.

## 2. The story

Before any step in detail, write the story of the whole solution, and put it on the page:

- the steps in order; for each: what it **starts from**, its **goal**, and whether a **parity case** can come up;
- why it is done this way ("the left and right edges are the store").

How to split it:

- One step = one goal the reader can see on the puzzle. A big step gets sub-steps (1a, 1b), each with its own goal.
- The first layer is built on top, as in the 3x3 beginner method, with the other layer as the store. Then the puzzle is turned over for the last layer. If a source builds it at the bottom, turn its sequences over (and mirror them), and check them on the model.
- If the reader works with the puzzle turned, give the sequences named for that hold.
- Related cases are one pattern, not a list: say what links them (the same sequence backwards, a mirror).
- **The order on the page is the order to try** (Boaz, 2026-12-24): put the easiest case first, so that the reader only goes from top to bottom and has no order to remember.
- **Test:** could a script that has only this page, and no model, solve the puzzle? Every condition must be something the reader can see on the puzzle. "Only when nothing else goes" is not.

## 3. The guide page

One folder per puzzle in `guides/`: `index.html`, `README.md`, `model.py`, `figures.py`, `img/`, `cheat-sheet.html`, `cheat-sheet-bw.html`. Copy the frame from `guides/star-square-1/index.html`.

From top to bottom:

1. Crumb line, with the "Cheat sheet" and "B&W cheat" buttons.
2. Title, and right under it the credit: every video, web page, book or person the guide is built on, by name (never "the PDF"), with a link. A Sources section at the end can add detail but doesn't replace it.
3. A few lines: what this puzzle is. A photo with its background removed.
4. The contents box, with every section and sub-section.
5. The cheat sheet section.
6. The notation, then the story, then the steps.
7. Sources. One plain line for a real assumption ("This page assumes ...").
8. Boaz's contact line.

Each step and sub-step, in this order:

1. **Goal:** what the puzzle looks like when it is done.
2. **Matters / Doesn't matter:** two short lines.
3. **The goal picture.**
4. **The cases:** each one before → after, with its moves in the picture.
5. **The recipe,** with the moves written out in full on every line that uses them.
6. `↑ Contents`. On a phone never more than 2 screens between two of these links.

The words:

- **The name of a layer: its role first, then its colour** (Boaz, 2026-12-25 for the 3x3 app, 2026-12-26 for the bandaged guide: "Second layer and the color of the layer. That's the rule I said"): "the first layer, the white one", "the second layer", "the last layer, the yellow one". Not "top", "bottom" or "middle layer": they change when the cube is turned over. The full name in a heading, a goal and at the first mention in a step; then a short one is fine. `M`, `E` and `S` turn "the middle layer". On a big cube, the thin layer that a small letter turns (`u`, `r`) is "the layer next to the outer one, alone", never "the second layer".
- Short sentences, plain words, the answer first.
- Introduce a sequence where it is used. No "tools" section, no "do Algorithm 1".
- Wherever `y` is used, say there what it does: turn the whole cube like `U`, so the right face comes to the front.
- No text about the computer model, how something was checked, or Boaz. Status such as "not tried on the real puzzle" goes in the folder's `README.md`, and so does every assumption (piece shapes, turn angles). The credit links and the contact line stay. Only "About" in the menu of the apps names the makers: Boaz and Claude (Boaz, 2026-12-26, #161).
- No over-claiming. Use the notation the page defines.

**Nothing goes on a page before the model has checked it:** every sequence is in the `CHECKS` table of `model.py`, and `python3 model.py` passes.

**The frame, exactly:**

- Contents: `<nav class="toc-box" id="contents">` with `<h2 id="contents-title">Contents</h2>` and `<ol class="toc">`; sub-sections in a nested `<ol>`. Every `<h2>` and `<h3>` has an `id`. Update it with every section added, renamed or removed.
- Back link: `<p class="back"><a href="#contents">↑ Contents</a></p>` at the end of every section and sub-section, and more inside long ones. `tools/contents-links.js` measures the 2 screens. Put an extra one at a natural break: before a heading, before "How:" or a sequence, or between rows of a picture grid (close the `<div class="grid2">`, open a new one, two pictures per row). Never between a picture and its player, nor within a third of a screen of another link. Only one item that is itself taller than 2 screens may leave a bigger gap.
- Contact line, last in `<main>`, on the menu too: `<footer class="contact">Questions or corrections: <a href="mailto:boaznahum2@gmail.com">boaznahum2@gmail.com</a></footer>`
- Plain HTML with `guides/assets/style.css`: no build step, no scripts from other sites. Our own are fine (`assets/player.js`, `assets/zoom.js`, and `anim.js`, which `figures.py` writes; never edit it by hand). The page must make sense without them: every animation has a still picture beside it, and players don't print. Print styles and "Page N of M" come from `style.css`.
- In `<head>`: `<meta name="description">` and an absolute `<link rel="canonical">`. Every page, sub-pages and sheets too, is in `sitemap.xml`; change it when a page is renamed or removed. Never delete `googlec6abcc18119706a3.html` (Google's ownership check).

## 4. The pictures

**Drawn from the model** by `figures.py`, never by hand. When a picture changes, raise the `?v=` on its links.

- **View:** always from the front and right, a little above. "front" is written under the front face. Never a mirrored view.
- **Grey = the piece doesn't matter. Colour = it matters:** it is already solved, or it is being worked on now. Example: for the cross on top, the corners are grey. Only the last goal looks solved.
- **Show it, don't describe it:** a picture of what a sequence does, never a table or arrows in words.
- **Every step and sub-step with a goal has its own goal picture,** and it shows what matters and what doesn't.
- **Before → after:** starts from the problem, ends in order, the moves in the picture next to the arrow. The text may repeat them, but never only the text.
- **Make it stand out:** a thick outline on the pieces that moved (not on those that only rode along with a layer), orange for the one piece or pair to follow.
- **Arrows are a must where the movement is hard to see** (a piece crossing the puzzle, a cycle of look-alike pieces): from each piece to where it goes, on the before picture. Draw a cycle where it shows best, e.g. the top from above with its side rows folded out.
- **Arrows and a highlight on the same cube have different colours** (Boaz, 2026-12-28), in every guide.
- **Bring the moving piece to the front** first (`Dw`, `D2`), and use moves on faces the reader sees.
- **Draw the puzzle as the reader holds it.** To look at the bottom, the reader tips the top away: left stays left, and on a prism the bottom's front corner points up. Say how to turn it. A hidden face drawn beside the puzzle has its front edge marked "front edge".
- **Hidden faces: always draw shadow faces** (the hidden face floats beside the puzzle, seen through it, as in the bandaged 5x5) **where they matter for the move or sequence of the picture** (Boaz, 2026-12-26: "Don't ask. Always show the shadow faces if they are relevant to the current movement"). No second version, no question. Where nothing that matters is hidden, leave them out.
- The text and its picture show the same hold and the same pieces.
- **Drawn from the model everywhere, not photos** (Boaz, 2026-12-27: if the model can draw the pictures, "let's use it everywhere"), in the real look when there are photos of the puzzle to take it from. The one photo of a page is the real puzzle at the top.
- **Sharp on a phone** (27 December 2026: Boaz found Figure 6 of the Polaris guide blurred; the drawing was good, its file only 389 points wide): a pixel file (webp, png) has 3 points for each one of its width on a phone, 2 on a computer. Photos that are soft themselves are drawn from the model instead. And not taller than the screen of a computer.
- **A number under each picture,** "Figure 12", at the start of its caption, made by the page itself (a CSS counter), so that Boaz can name a picture (Boaz, 2026-12-27). Now only in the Polaris guide (#194); the other guides later, when Boaz says so (#195). A new guide has it from the start.
- Light and dark mode, and phone width. Dark colours go in `@media screen and (prefers-color-scheme: dark)` in `figures.py`, never without `screen`, so that printed pictures stay dark on white.
- **`?v=`:** e.g. `img/goal4.svg?v=1218c`. Phones keep the old picture for 10 minutes otherwise.

**Photos** have their background removed: `rembg` (`pip install rembg onnxruntime`, model `isnet-general-use`), PNG in `img/`, at most 800 px on the long side, "background removed" in the caption. Look at the result. If a box stays or a part of the puzzle is gone, don't patch it by hand: ask Boaz for a photo on a plain background with nothing else in the frame.

**Realistic pictures: every guide gets them,** after its drawn pictures are final. **The guide session makes them** (App and Video take its drawing of the cube). `real3d_guide.py` uses the same `figures.py`, but Blender draws the cube; arrows, outlines and moves stay where they were.

- **No photos of Boaz's own puzzle, no realistic pictures** (Boaz, 2026-12-27, about the 2x2: "I didn't upload my images so how one create realistic"). First ask Boaz for photos of that puzzle, solved and scrambled, on a plain table. Never take the look of another cube. The manager checks that the photos are there before the word "start"; then one sample beside the photo, for Boaz.
- Copy `tools/beginner-3x3/real3d_guide.py` (or the 5x5's) to `tools/<guide>/`, and fit the look to photos of Boaz's own puzzle. Another shape needs its own Blender drawing.
- Start with one step as a sample.
- From then on run `real3d_guide.py` **instead of** `figures.py`: `figures.py` alone would put the flat pictures back.

## 5. The cheat sheets

For someone who only wants to remember the sequences: pictures in a grid, the moves, one short line per step.

- **Two for every guide:** colour (`cheat-sheet.html`) and black-and-white (`cheat-sheet-bw.html`), linked to each other. Boaz prints in black and white.
- **One page,** on A4 and Letter with 15 mm margins (`tools/cheat-sheet-fit.js` measures it), and from an iPhone, which prints everything 1.2 times bigger (Boaz printed the bandaged 5x5 sheet from his, 2026-12-25). Too long only there: `<body class="cheat phone-fit">` prints it from a phone at the computer's size. No `break-before: page`: an iPhone can lose the page after it. Black areas are borders or pictures, never a CSS background: phones don't print those. Doesn't fit: cut the sources, then text, and only then make pictures smaller. A sheet that fits may keep its sources.
- **More pages only where Boaz said so,** with `<meta name="print-pages" content="2">`: both sheets of the Five Axis 5x5 and of the Five Axis 3x3 (2), the bandaged 5x5 (4, first version; its black-and-white sheet 2, for the mirror pictures, 2026-12-25).
- **`M`, `E`, `S`:** say what the letter is at every picture whose moves use it: "`E` = middle row, like `D`" (Boaz, 2026-12-26).
- One picture with arrows and the moves may replace before → after to save space. The guide keeps before → after.
- `body class="cheat"`, `../assets/zoom.js` (a tap shows a picture full screen), and the Print button in its crumb line: `<button type="button" class="print-btn" onclick="window.print()">Print</button>`. The guide itself has no Print button.
- **The guide links it in three places:** the crumb line (`<a class="print-btn" href="cheat-sheet.html">Cheat sheet</a>`, with "B&W cheat" before it in the HTML, so it shows to its right), `<h2 id="cheat-sheet">` right after the contents box, and the first line of the contents.
- **Black-and-white:** no colours at all. A piece that matters has its colour's letter; one that doesn't is light grey with no letter. One big "before" picture for each sequence, with arrows on it and the moves above. Swaps go round the outside; the arrows of a 3-cycle all bow outward.
- It is made from the colour sheet: `bw_sheet.py`, as in `guides/shengshou-five-axis-5x5/`.

## 6. The videos

Tools, scripts and texts: `tools/<guide>/video/`, on `main`. All the principles: [`PRINCIPLES.md`](tools/bandaged-5x5/video/PRINCIPLES.md). The commands: the READMEs of the [3x3](tools/beginner-3x3/video/README.md) and the [5x5](tools/bandaged-5x5/video/README.md). For a new cube, copy the 3x3 folder.

**The split:** part 1 is the story: every step's goal, then a quick solve. Then one slow video per step. Then all parts joined into one full video. Same steps, names and sequences as the guide, and one real solve through all of it.

**In the picture:**

- Grey and colour as in the guide, in the story and in the step videos.
- **Pink outline** = the pieces to look at now. (Finished videos change only when they are made again.)
- For each case: first the guide's picture and how to recognise it, then the turns.
- The cube never jumps. Whole-cube turns are slow, and said in words.

**The order of work:**

1. The script: a small text file Boaz can edit himself.
2. `make.py SCRIPT --check` checks every move; `stills.py` shows every scene in seconds.
3. The drawn video. Boaz approves the story here.
4. The realistic video: same script, voice and timing. Drawn here or on Boaz's Windows computer (`make_real_pc.py`; the session there starts with the skill `video-server`), never on GitHub Actions. A short sample first.
5. The Hebrew voice, one sound file per video (section 7). A video isn't finished without it (Boaz, 2026-12-24).
6. The files of section 8.

## 7. English and Hebrew

| | English | Hebrew |
|---|---|---|
| Title, description, tags | yes | yes |
| Thumbnail | `thumb.py` | `tools/thumb_he.py`, from the English one: Hebrew words, the cube before the step on the right, the arrow to the left |
| Subtitles | `.srt` | `.ytt`, because YouTube puts a Hebrew `.srt` on the left |
| Voice, new videos (Boaz, 2026-12-24) | Umbriel, a man (Google): `voice Umbriel` in the script | Umbriel too: a sound file of its own, `.m4a`, for YouTube's Hebrew audio track |
| Voice, videos finished before that; they stay as they are for now | `af_heart`, a woman | Kore, a woman |

- One text for voice and subtitles: the voice reads the subtitles.
- **Every video needs both voices** (Boaz, 2026-12-24). **All voices can be made in the cloud session** (Boaz, 2026-12-26), for videos and apps: the environment "cubes-solutions" has the Google key as a network secret. Don't wait for Boaz's computer; it can make them too:
  - English: `voice.py`, through `make.py`. Works on his computer too; how: `tools/local-machine-remote-control/STATE.md`.
  - Hebrew: `tools/bandaged-5x5/video/voice_he.py VIDEO.mp4 HEBREW.srt OUT.m4a --voice Umbriel`, for every cube. The Google key it needs is on Boaz's computer since 2026-12-24 (how to run it there: `tools/local-machine-remote-control/STATE.md`), and in the cloud. The key is never in git, in Drive or in a chat.
- New words or new timing in a video: make its Hebrew voice again too, also the full video's.
- The Hebrew description is the whole one: links, chapters, moves.
- The Hebrew thumbnail goes in YouTube Studio, on the video's Languages page, beside the Hebrew audio: add the audio first. (From guides on the web, not tried yet; not every channel has it.)
- **Vowel points (ניקוד) for the Hebrew voice: only a few** (Boaz, 2026-12-25, after a sample of three: all points "sound awful", a few "is the best"). Only on a word that can be read in two ways: פונֶה, עולָה, שלָהּ, אותָהּ, עֲשו. The list of the 3x3 app: `ONLY` in `apps/beginner-3x3/src/he.js`.
- Hebrew words: slot = משבצת, case = מקרה, source = מקור, recipe = מתכון.
- `tools/srt_to_ytt.py` makes the `.ytt`; `tools/youtube_description_he.py` makes the Hebrew description. Check the subtitles on the normal YouTube page, not in the Studio preview.

## 8. The files that come with each video

**Whatever must not be lost is in git or in Google Drive, never only on a computer** (Boaz, 2026-12-24). Text, scripts and tools: git. Videos and other big files: Drive.

On Boaz's computer everything for the cubes is in one folder, `D:\dev\code\python\cube-solutions` (Boaz, 2026-12-24): the repository, its worktrees, and `not-worktrees/` for all that isn't git, sorted by cube too (`video-output/<guide>/`). Nothing is put elsewhere on the disk. What takes long to make again also gets a backup in Drive, in `Needed by the tools, keep`; many small files as one zip.

Drive is sorted by cube, and Boaz must see at once what to upload (Boaz, 2026-12-24). The main folder is `Puzzles/Cubic-Solvig/My-Videos-ai`:

```
<cube>/For YouTube/<video>/          one folder per video, e.g. "1 The story": only the final files of the table below
<cube>/Temp, not for YouTube/        everything else: old versions, photos, trials
    Needed by the tools, keep/       what a new video is made from (the 5x5's drawn videos with the voice); don't delete
```

- A file's name starts with its video's: `1 The story.mp4`, `1 The story, English title, description, tags.txt`, `..., English subtitles.srt`, `..., Hebrew title, description, tags.txt`, `..., Hebrew subtitles.ytt`, `..., Hebrew voice.m4a`, `..., thumbnail.png`, `..., Hebrew thumbnail.png`.
- One version of each file. A new one replaces the old one; no "(new)" or "(1)" in a name. Not final yet: it goes in Temp.
- `python tools/drive_videos.py` (on Boaz's computer) says what is missing; with `restore` it brings the videos back to a new folder. Run it after every change in Drive. A new cube is added to its list.

| File | How many |
|---|---|
| The video, `.mp4` | one |
| `..., English title, description, tags.txt`: title, description with links and chapters, tags. The name says what is in it, so that Boaz finds it (Boaz, 2026-12-24) | one per video |
| `..., Hebrew title, description, tags.txt`: the same in Hebrew | one per video |
| English subtitles, `.srt` | one per video |
| Hebrew subtitles, `.ytt` | one per video |
| Thumbnail, English | one per video |
| Thumbnail, Hebrew (Boaz, 2026-12-24) | one per video |
| Hebrew voice, `.m4a` | one per video |

- Five parts = five text files. When they are joined into one video, their texts are joined into one file too.
- Tags: commas between them, no `#`, at most 500 characters for both languages together.
- The Drive connection takes files up to about 7 MB, so the videos are copied there on Boaz's Windows computer (by Boaz, or by the session that works there: `tools/local-machine-remote-control/STATE.md`).
- When a step changes, the full video changes too: join it again, and make its subtitles and chapter times again, in both languages.
- Nothing is uploaded, and no video goes on the website, before Boaz says so.

## 9. Checklist for a new cube

Its sessions: [The sessions of a cube](#the-sessions-of-a-cube-boaz-2026-12-26).

- [ ] Photos and the source of the method, from Boaz
- [ ] The story, agreed
- [ ] `model.py`, with every sequence in `CHECKS`
- [ ] Every step: goal, matters / doesn't matter, goal picture, cases, recipe
- [ ] Menu line and `img/icon.svg`, row in `README.md`, `sitemap.xml`, description and canonical link
- [ ] Shadow faces wherever a hidden face matters for the move or sequence
- [ ] Colour and black-and-white cheat sheets
- [ ] Photos of Boaz's own puzzle are there (before any realistic picture)
- [ ] Realistic pictures
- [ ] Videos: story, steps, full, each with the files of section 8, the Hebrew voice too

Checks before every push:

```
cd guides/<puzzle> && python3 model.py
python3 tools/guide-check.py
python3 tools/guide-rules-check.py <puzzle>
export NODE_PATH=$(npm root -g)
node tools/contents-links.js
node tools/cheat-sheet-fit.js
node apps/bandaged-5x5-step2/test/page.mjs      # after a change of the bandaged 5x5's or the beginner 3x3's page: its app reads both
python3 tools/app-version-check.py              # an app that changed has a higher version number (git fetch origin main first)
```

Then ask: preview or push? (Not for a fix: push it.) For an app say its version in the question, "Push 3x3 app 1.4?", and give each push a new one (Boaz, 2026-12-26; `apps/HOW-TO-MAKE-AN-APP.md`, section 8). After a push, look at the live page.
