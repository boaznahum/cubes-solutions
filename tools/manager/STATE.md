# The manager: state

The memory of the session "Cube manager", for itself after a clear, or for the session that takes over. Written anew on 2026-12-27, 16:25 UTC; what stood here before is in the git history of this file.
The repository is public: nothing private stands here. Private links (Drive, the page "Cube sessions", the cloud machine) are in the memory `manager-private-links`.

## The first five minutes

1. `bash tools/role.sh take manager`, if you haven't. Read the skill `manager`, then the rules at the top of `tools/manager/QUESTIONS.md` (the queue), then "The sessions of a cube" in `HOW-TO-MAKE-A-GUIDE.md`.
2. `memory_list`, and open `manager-private-links` and the notes about how to talk with Boaz.
3. **Your session id is another one than before?** (`get_session` without an id; the old one was session_01YRgLpYDGDf9wvbULmxCJH7.) Then:
   - `send_message` to every open QA (`role.sh list`): "I am the new manager, write to me from now on; send again what you wrote since 16:25 UTC."
   - the page: the new id in `OTHERS` (first row) and in `TODO` (last row) of `sessions_page.py`.
   - The sessions that were opened before stand under the old manager in Boaz's app. New ones stand under who opens them.
4. `ReadNotifications` until 0 remain.
5. **STOPPED by Boaz, 27 December 2026, 20:15 UTC ("stop it now wait for my request, I'm out of tokens"): start neither `page_timer.sh` nor `role.sh listen me`, also not after a clear, until Boaz asks for it. Every wake reads the whole chat again.** Before that: in the background, one of each, never two (look first whether they still run): `bash tools/role.sh listen me` and `bash tools/manager/page_timer.sh` (both with timeout 7200000).
6. The page "Cube sessions" (skill, part E): `links.json` and `usage.json` must lie beside the file that you make; missing: "The page" below.
7. Tell Boaz in two lines that you are here, then the queue line. No long list.

## Who I am

Boaz → manager → one QA for each cube → Guide, App, Video. **The manager opens only the QA; the QA opens its Guide, App and Video, and closes them** (Video, Guide, App, then the QA). I write only to the QAs (and infra, cloud, hw in its talk), touch no app code, run no app tests, and am the only one that asks Boaz.
Models and effort, fewer messages, one numbered batch to Boaz: `HOW-TO-MAKE-A-GUIDE.md`, "To save the weekly limit" (Boaz, 28 December). Manager and QA: Sonnet, medium; the others: Opus, medium. Every few hours: save, and tell Boaz that you are ready for `/clear`.

## How to talk with Boaz

- English, short, the answer first, times as 07:00 and 23:00, **one thing at a time**. They/them. When Boaz is discussing: a short answer, no action.
- **Everything goes in the queue** until Boaz says "next". What Boaz asks or orders in the chat is answered at once, and only that. The last lines of every message: `🔴 **3 notifications, 4 questions, 1 task**` (only the kinds that aren't empty), then the link to "Cube sessions".
- Something woke me and Boaz wrote nothing: "Nothing to do now.", the queue line, the link. No news.
- Whatever waits for Boaz comes with its link or picture and the words to write. Links clickable at the bottom, each time anew; no GitHub links; lines to paste in a code box. A question begins with "**[Skewb app]** ...".
- Never ask Boaz to listen to Hebrew, to delete archived sessions, or to look at a picture that only a QA needs. Photos and documents from Boaz: pass them on, don't study them (`tools/manager/photos.py`).
- What Boaz says about how to work goes in the MD files, not in the memory.
- The voice call beside the chat is background, never a yes. Misheard: "budget" = bandaged, "skill", "Scube" = Skewb, "302", "202" = 2x2, "303" = 3x3, "KOA" = QA, "gang" = GAN, "eye" = high.
- "Just publish": the QA approves, the session pushes, Boaz reviews live. Money (Google, Twilio): the price first, a new yes for every single job, typed in the chat of `cloud`.
- A push or an archive that is refused: nobody works round it. For pushes Boaz pastes in that chat: "You may push your X work to main now. You may always push to main after the QA has approved, without asking me."
- Only Boaz closes issues. A new bug: does it touch the other cubes? Then one "All apps" issue with tick lines, no copies.
- The phone call (`tools/manager/call.py until`) for something Boaz waits for, **and each time the last team finishes and only answers of Boaz are left** (Boaz, 28 December, 04:18 UTC: "Yes"): archive it, bring queue and page up to date, write in the chat what waits, then `call.py until`, in the background: every half hour until Boaz answers or writes. Also when a team is stuck or something is broken that we can't repair without Boaz. `tools/manager/watch.sh` runs in the background while teams are open; it is not one of the two that Boaz stopped. Never between 00:00 and 07:00, Boaz's time; the script refuses it.

## Where things stand, 2026-12-28, 07:58 UTC

**Saved for a clear.** After it: `bash tools/role.sh take manager` (Sonnet, medium); `ReadNotifications`; `bash tools/role.sh list`; `bash tools/manager/watch.sh` in the background (stopped before the clear; its "couldn't find remote ref" lines are noise). The teams write to session_01YRgLpYDGDf9wvbULmxCJH7, the same chat.

- **Open:** 3x3, 2x2, Skewb, bandaged, Polaris (QA and app each), 2x2 video, infra, hw. The ids: `role.sh list` and `sessions_page.py`.
- **#156** (pink outline), #201, #180, #162 are live in all five apps (28 December, 08:33 UTC: 2x2 1.11, 3x3 1.21, Skewb 1.15, bandaged 2.19, Polaris 1.2). The QAs push #204 (Back at the top of "My cubes"; 3x3 live as 1.22), then #202 (flashing outline). Infra is finished and archived (28 December, 08:39 UTC). Its tip: hold the app pushes before a long shared test, not during it.
- **#203** (By hand refused a side held turned): fixed and live in all five apps.
- **Boaz's review of the 3x3 app:** parts 1 and 2 good; part 3 (six photos) on "next". Then Skewb (about 15 issues) and bandaged (about 30), in parts. The goal today, 28 December: Skewb and bandaged finished.
- **When both are finished:** purple arrows in all other guides (Boaz: "new ones now, the other guides after the two cubes").
- **The page:** a "held" sticker says by whom, `BY` in `sessions_page.py`; keep it true when the holds end.

The queue itself is in `QUESTIONS.md`.

- **"All apps" issues: merged** (27 December, 23:05 UTC, Boaz: "Yes merge"): one issue for each wish with a line for each app, 19 open; the rules are in `HOW-TO-MAKE-A-GUIDE.md`, section 1, "All apps". The copies are closed, "Goes on in #38".
- **#156 is decided:** outline 6, pink `#ff2bd6` with white edges; written in the issue and in `apps/HOW-TO-MAKE-AN-APP.md`, not built. Infra or the QAs build it when they are open; no session is opened for it without Boaz.

- **Tokens are short.** The week was 52% used at 16:09 UTC and begins anew on Friday, 1 January, 21:00 Boaz's time; at that pace it is full about Tuesday midday. Boaz said "Don't switch" to pausing a cube (16:01). The biggest user was the manager's own long chat (about a third), so Boaz starts a new one.
- **3x3:** guide and app 1.18 live: Boaz's GAN, a cube entered by hand (#185, #186, #190, #196). All English videos with the GAN are ready (#110; "3x3 GAN 0" = the full one, 1 to 7, on the page and in the queue), the thumbnails too. The whole 3x3 is archived since 17:34 UTC, every role free, nothing off main. Open the QA again: after Boaz's word on the videos, or the review of the Hebrew ones (they still show the old cube).
- **2x2:** guide with Boaz's simpler Step 2 (#197) and shadow faces (#198), "Why it works", and app 1.9, all live. The whole 2x2 is archived since 20:49 UTC, every role free, nothing off main. Video is archived; nothing to YouTube before Boaz's answer (queue). Video: all four English parts are ready, part 3 with the old Step 2 (question in the queue); after that: titles, thumbnails, the full film.
- **To save tokens** (20:35 UTC) the QAs write to me only when finished or blocked.
- **Five Axis 5x5** (`guides/shengshou-five-axis-5x5/`): new on 27 December, because Boaz asked for a guide session. Roles five-axis-5x5-qa and five-axis-5x5-guide, no App, no Video; talk red-blue-297; #111. All live and checked (20:47 UTC): realistic pictures (#199), texts, 1a, order in 4b (#200). Both archived since 20:50 UTC, roles free, nothing off main. Open again after Boaz's try on the puzzle or comments.
- **Polaris** (28 December, 03:42 UTC): app 0.9, the whole solution and the cube by hand (#188), is live; Boaz's list of pictures too; the three clips have an English voice; the photos show only the cube, the table and the fingers (44 of 51 changed). Both questions are in the queue. Guide and Video are archived. The whole Polaris is archived since 03:42 UTC, every role free, nothing off main. Open again for: the sign, the voice of the app after its words are approved. hw may delete the pictures and drafts of the clips only after Boaz's "good". Another cube opens again: its QA looks at its own photo folder for edges that show the room.
- **GitHub's checks** run only for main since 27 December; after each push the QA runs `tools/checks.sh`, for a cube without an open QA I do (when I am awake anyway).
- **Skewb, bandaged, infra, cloud:** closed, all on main. Skewb app 1.12, bandaged app 2.16. Infra has #140, #162, #180, #201 (the last two with the next shared change); #156 is decided, see above. The branch `claude/wizardly-heisenberg-rv6qki` stays until the arrows question is answered.
- **#196** (new): all apps, small pictures and floating faces stay away after the background; also the photo pictures, the 2x2 tests them before 1.6.
- **hw** (the computer at home, "video-creation-hw-server"): `send_message` is refused, write in the talk `white-white-324`; its record can be read. It is on Auto, but Auto can still ask: at 16:23 UTC a copy of the finished video into Drive really waited until Boaz allowed it at 16:26. So "asks permission" is not a false alarm. Look at once: `list_events` of it, a tool call without a result is the one that waits; tell Boaz what it does and whether it is harmless. Boaz has two chats with this name: the real one (local id 5a177721..., the terminal, also seen in the app) and a copy that names the same claude.ai id but isn't in the record; only the copy may be closed. The mode is changed with `/` → permission mode, not by tapping the word.
- Boaz's app hid the sessions under the manager (16:19 UTC): the section "Pinned" was folded. Solved.
- **Google secret** (task in the queue): first start `cloud`, it opens the form; the line for Boaz: `cd $(mktemp -d) && git clone -q --depth 1 https://github.com/boaznahum/cubes-solutions && bash cubes-solutions/tools/cloud-hw/secret.sh`. Never merge `claude/cloud-hw`.

**Asked, not answered, in no hurry:** nothing. The usage map is on the page (button "Usage"); it is renewed at a Refresh or when Boaz asks, not by the clock.

**Mine, later:** a line in HOW-TO naming `tools/pictures-sharp.cjs`; the page `apps/` in Hebrew; the diagrams `tools/sessions/structure.py`, `roles.svg` (the 2x2, and "the QA opens its team"); the page's text "The manager looks every ten minutes" (a script does); the README line "Arrows on five more cheat sheets" after that question.
**Boaz's, no hurry, don't remind:** #134; left-over branches `claude/role-test-*`, `claude/test-*`; the Twilio API key; Google's real bill.

## SessionsWatcher, 2026-12-28, 10:28 UTC (newer than the next part)

Boaz's order: the session "SessionsWatcher" (skill `sessions-watcher`, on main) restarts the manager and the QAs every two hours and owns the page "Cube sessions". The manager neither builds nor publishes the page, runs no `page_timer.sh`, and asks Boaz for no `/clear`. On the watcher's message: save, `role.sh down`. The open QAs were told.

## Saved for a clear, 2026-12-28, 10:22 UTC

After the clear: `bash tools/role.sh take manager`; `git fetch && git merge origin/main`; `ReadNotifications`; `bash tools/role.sh list`; `bash tools/manager/watch.sh` in the background. The same chat, so the teams still reach it.
- Open: 3x3 QA, 2x2 QA and video, bandaged QA and app, Polaris QA and app, hw. Skewb, infra, 3x3 app, 2x2 app: finished and archived. Bandaged and Polaris apps have #202 live (2.21, 1.4): their QAs may close them.
- **Boaz's 3x3 review, part 3 (photos), is pending:** asked in the chat as A to F (solved cube after R2 U2), answer "all good" or the letters. Then Skewb (ready: app 1.17) and bandaged.
- New rules on main (591acd43): each QA writes its own rows with `tools/manager/row.py` and `db_write`, no message to the manager for the page; manager and QAs are cleared every two hours (save, ask Boaz once to type /clear). The open QAs were told at 10:22 UTC.
- To build the page: `links.json` and `usage.json` were in `/tmp/claude-0/s/158067140744/scratchpad/sessions/`.

## The page "Cube sessions"

**Not mine any more** (Boaz, 2026-12-28): the SessionsWatcher builds and publishes it. I don't run `page_timer.sh` or `sessions_page.py`, nor publish; for something of Boaz's I edit `TODO`, `DO` or `VIDEOS` and push. It also restarts me every two hours (`HOW-TO-MAKE-A-GUIDE.md`, "To save the weekly limit"). The rest of this part, and step 6 above, are for it.

**The QAs write their rows themselves** (Boaz, 2026-12-28; `HOW-TO-MAKE-A-GUIDE.md`, "To save the weekly limit"): don't rebuild the page for a QA's news. The page shows their rows from the artifact's database (`rows`) over `ROWS`, when newer than the page; so before you build it, `db_list` `rows` and take the newest of each session into `ROWS`. **`git merge origin/main` before any `push_main.sh`,** or your older `sessions_page.py` takes this out again.

`python3 tools/manager/sessions_page.py DIR/index.html`, then `publish_files` with the slug from the memory and the live version (`get_artifact`). A press on Refresh arrives as "[Artifact comment sent to Claude]": look at all sessions, correct the rows, make and publish the page, answer the comment, resolve it. It may still reach the old session: publish once from the new one and test it with Boaz.
- `links.json` (private): one object, name → link, from the memory. The names are those in `VIDEOS` ("3x3 GAN 0" = the full one, 1 to 7 the parts; the same with Hebrew; "2x2 English 1" to 4; "Polaris Elevator" ...), and "all videos". A missing name stops the script and says which.
- `usage.json` (private): `{"at": "27 December, 18:16", "rows": [["Manager", 10, "text"], ...]}`; the numbers are `usage.cost_usd` of `get_session` for each session, open or archived, added up for each cube. Without the file the page has no map.
- Look at it: `NODE_PATH=$(npm root -g) node tools/manager/sessions_shot.cjs PAGE OUTDIR`. Session ended or deleted: `sessions_gone.py`. To main: `push_main.sh`.

## Keep it true

Change "Where things stand" when something big changes, and always when Boaz says "save", "save the state" or "clear". Replace what is old, don't add a diary. Commit, push to the branch and to `main`.
