# Start the sessions of a cube

## C. Start the sessions of a cube

After part B, or when Boaz says "start the 3x3". **First `tools/sessions-watcher/tree.py up CUBE`** and show its tree (skill `sessions-watcher`, `tree.md`). Boaz opens no session (2026-12-27: "it is part of the skill"). **The manager opens only the QA; the QA opens its Guide, App and Video** (Boaz, 2026-12-27: "the manager asks the QA to create its sessions, not you"). So each session stands under the one that leads it, also in the list of the Claude app: a session belongs for good to the one that made it.

**One session named, only the minimal tree that contains it** (Boaz, 2026-12-31: "if I say start the app then only the minimal that contains it"). "Start the 3x3 app": the manager opens the QA, the QA opens the App, and no Guide or Video. The same for the guide or the video. The tree: `tree.py up 3x3 app`.

**"Start all tree"** (Boaz, 2026-12-28: "I want to see cube manage runder you, QA under it and workers under QA"; "you" is the SessionsWatcher): the SessionsWatcher opens the manager, the manager every QA, infra and the designer, each QA its Guide, App and Video, **all of them, also with no work yet** (this stands above point 1).

1. `bash tools/role.sh list CUBE`. A role that has no session gets one **when its work begins**: the QA always, Guide, App and Video only if there is work for them now. A session that only waits takes one of about 20 places, and Boaz then gets the warning "too many tasks" (2026-12-27). Never a second session for a role that is "working".
2. **The manager:** `create_session` for the QA, **always with `model: "sonnet"` and `effort: "medium"`** (Boaz, 2026-12-28; the rules "To save the weekly limit" in `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`, "The sessions of a cube"): this repository, the title of the role ("3x3 QA"), and as prompt only the sentence "You are the 3x3 QA". Is the QA there already: nothing to open. Then write to it which of its team have work now, and that it opens them itself.
3. **The QA:** when it has its role, `create_session` for each of its team that has work, also with `model: "opus"` and `effort: "medium"`: this repository, the title of the role ("3x3 app"), as prompt only "You are the 3x3 app" (guide, video). Then it sends the manager the links in one message. A start is refused: it tells the manager, who makes a place (part F). The manager doesn't open them in its stead.
   Then the manager gives Boaz the links to all of them, tappable, each on its own line.
4. Look at `role.sh list CUBE` until every role is "working" with its new session, and until each has reported: the QA to you, the others to the QA in the talk. Then the proof, part D.

**The designer and infra** (Boaz, 2027-01-01: "Whenever manager start a role [...] the session should start with the right role. This works perfect for the QA, the app, the video, and the guide"): the manager opens them, the same way as all others, with **exactly this and not a word more** in the prompt. What they shall do goes in their talk afterwards. They belong to no cube: no drawn tree (`tree.py`) for them.

| Role | Title | Prompt | Model, effort |
| --- | --- | --- | --- |
| `designer` | Cube designer | `You are the designer` | `opus`, `medium` |
| `infra` | Cube infra | `You are infra` | `opus`, `medium` |

**Before any role is opened: is its session really open?** `role.sh list` says "working" also when Boaz has archived the chat. `get_session` with its id: archived: `bash tools/role.sh free ID`, then open a new one. Open: no second one, give Boaz its link. **"Start it again", "restart the designer":** it saves first (`end-sessions.md`, step 2, for that one role), then `archive_session`, `role.sh free ID`, and a new one.

**After it:** `role.sh list ID` shows the new session as "working" within a minute. Only then tell Boaz: "The designer is open and has its role", with the link. Not there: say so.

**The Auditor** (Boaz, 2026-12-30): not part of a tree start, unless Boaz asks for it with the start (`tree.py up CUBE auditor`). Boaz says "audit the 3x3": the manager tells that cube's QA (opens the QA first, if closed). **Before anything is opened, the manager asks Boaz which model and which effort** (Boaz, 2026-12-30), also when the auditor comes with a tree start, and tells the QA his answer; a QA that hears the ask first sends it to the manager for that question. The QA does `create_session` with exactly that `model` and `effort`, title "3x3 auditor", prompt "You are the 3x3 auditor". Model refused: without it, and Boaz types `/model` there. When the list has arrived, **the auditor is not archived: it stays open and asleep** (Boaz, 2026-12-30). Nobody sends it anything, not the QA, not the SessionsWatcher: each wake costs much. It is archived and freed when Boaz says so, or before a new auditor is opened for that cube.
