Saved 2026-12-28 12:50 UTC, commit b9b50685

# polaris-qa: memory (2026-12-28, 12:50 UTC, saved for the SessionsWatcher's restart)

**On the site:** guide with 29 numbered pictures, both sheets. App 1.4, live (8a52aa45): no "Under construction" (1.0, Boaz's yes), by hand any side turned (1.1, #203), pink outline (1.2, infra, #156/#201), Back on top of My cubes (1.3, #204), flashing outline and new English words (1.4, #202).

**In work:** nothing. Polaris app, guide and video are closed (app archived and freed 10:35). No question is open with anyone; since 10:30 nothing new for Boaz.

**Manager:** role.sh list names it; since 10:47 session_01YRgLpbrF2cmjNzCe6BWLvL. SessionsWatcher (session_01YRgLpZzjTiwQ5iiEzJzz8u) owns the page "Cube sessions" and restarts me: never ask for /clear.

**Page "Cube sessions":** I write my team's rows (tools/manager/row.py STATE TEXT --session ID, then db_write on slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf).

**Waits for Boaz** (asked through the manager): "noindex" off the app page? the guide's "Under construction" in the guides list? hear the three clips (#120); review of pictures (#120, #194); steps with the real cube. When Boaz approves the app's words: the voice. #188, #196, #202, #203, #204: only Boaz ticks.

**After a restart start again:** `bash tools/role.sh listen` in the background (timeout 7200000; "nothing new in 110 minutes": start again).

**Rules:** now in rules/*.md (read all-roles, sessions, issues). Few messages; write the manager only when Boaz must answer or look, a session is stuck or another cube is concerned. New sessions: create_session, model opus, effort medium. The QA never pushes to main itself. After a push of the team: tools/checks.sh. An app push needs a new version number: check main first.

**Test:** apps/polaris-cube/test/ (qa.py [live] long, background; said.mjs, flash.cjs, hand*.mjs, comments.cjs, live_check.sh). Known: "the row of taps" fails under load; app-page-check.py may fail on other apps' cells.

**Older, still right:** after Boaz says yes to the clips, tell the manager (hw deletes drafts, silent clips stay). Words stay: corner, leaf, star, gap, full corner. The app uses only the model. talk.sh moves FETCH_HEAD: use commit ids. Talk: orange-green-242 as qa.
