Saved 2026-12-28 14:54 UTC, commit aede80bf

# polaris-qa: memory (2026-12-28, 14:55 UTC, saved for the SessionsWatcher's restart)

**Live:** app 1.6 (main 3662580e, checked: version 1.6, no noindex): all three steps from the first screen, a full three-step cube first, "The puzzle and how it moves", "Solved cube" and "Wrong corner?" in Step 2, Hebrew flash. Guide: 29 numbered pictures, purple arrows, no "Under construction" in the list. My tests of 1.6 all passed.

**In work:** the app session records the voice for 1.7 (265 sentences each language, about $0.79; cap $1.50, Boaz's "yes, record the Polaris voice", 28 December, via the manager). It sends me the commit; test it (one_voice.cjs, listen to some clips, flash), then my yes; live, then one short message to the manager. The app's 1.6 live checks on the site were still running (it writes only if wrong).

**To do**
- `bash tools/checks.sh` for the 1.6 push (a scheduled check at 14:58 UTC can't reach a new session).
- #154 and #202 labels after 1.7 (app-page-check says LOOK for #202 "not live").
- tools/polaris-cube/app_steps_walk.mjs is only on my branch: I asked the app in the talk to take it to main.
- The full `test/qa.py live` was never run whole (stopped at 23 ok on 1.4): run it once on 1.7, in the background, in a worktree.
- Guide session: idle, everything live; close it (skill manager, part B step 2) unless new guide work.
- The app says in the "Solved cube" lesson that some leaves are not home after "put the stars back"; its idea (three runs bring all back) is unchecked, no change wanted.

**Sessions:** app session_01YRgLpcAqDj51DRp6FJGhXn (working), guide session_01YRgLpb5C7bDxXzWtfuzrDX (idle), both opus medium, opened by me; video closed. Manager: role.sh list (since 13:0x session_01YRgLpZSAt3HYHuteYLrtvL). SessionsWatcher session_01YRgLpZzjTiwQ5iiEzJzz8u. Never ask for /clear. Talk orange-green-242 as qa.

**Boaz said, 28 December (through the manager):** app was "very limited" (done in 1.5/1.6); purple arrows: done; #202 flash in Hebrew "Of course": done; #204 Back in "Choose a cube": "No"; noindex off "Of course, yes": done; "Under construction" off the guide's line: done; voice: yes, up to $1.50.

**Waits for Boaz:** review of the app (new parts) and of the guide's pictures (#120, #194); hear the three clips (#120, #155: guide videos blocked until then); photos of one's own cube in the app not decided (#154). Only Boaz ticks and closes.

**Page "Cube sessions":** my rows: tools/manager/row.py wait|work TEXT [--session ID], then db_write on slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf.

**After a restart start again:** `bash tools/role.sh listen` in the background (timeout 7200000; it ends after 110 quiet minutes: again).

**Rules:** rules/*.md (all-roles, sessions, issues). Few messages. New sessions: model opus, effort medium. The QA never pushes to main itself. A stop hook wants the role branch pushed after each auto-merge, and no script left in the scratch folder.

**Test:** apps/polaris-cube/test/ (qa.py [live] long; guide.cjs SIZE [he] [walk|buttons|lost|mixed|steps|lessons]; flash.cjs and comments.cjs #202 alone, they fail under load; lesson_look.cjs DIR; first_look.cjs DIR). Words stay: corner, leaf, star, gap, full corner. The app uses only the model.
