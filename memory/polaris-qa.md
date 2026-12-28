Saved 2026-12-28 10:28 UTC, commit 3bee57fb

# polaris-qa: memory (2026-12-28, 10:25 UTC)

**On the site:** guide with 29 numbered pictures, both sheets. App 1.4: no "Under construction" (1.0, Boaz's yes), by hand any side turned (1.1, #203), pink outline (1.2, infra, #156/#201), Back on top of My cubes (1.3, #204), flashing outline and new English words (1.4, 8a52aa45, #202). Checked on the site by version number up to 1.3; 1.4 waits for the app's report.

**In work:** "Polaris app" session_01YRgLpZJhArAweRQQxstCnW runs live checks of 1.4 and will report. Then, if idle: close it (skill manager, part F: shutdown message, read its last message, archive, role.sh free polaris-app). The manager said so.

**Page "Cube sessions":** I write my team's rows (tools/manager/row.py, then db_write on slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf). No message to the manager for the page.

**Waits for Boaz** (asked through the manager): take "noindex" off the app page? the guide's "Under construction" in the guides list? hear the three clips (#120); review of pictures (#120, #194); steps with the real cube. When Boaz approves the app's words: the voice. #188, #196, #202, #203, #204: only Boaz ticks.

**Rules since 27/28 Dec:** few messages; write the manager only when Boaz must answer or look, a session is stuck or another cube is concerned. Don't ask for /clear: "SessionsWatcher" restarts me and owns the page. New sessions: create_session, model opus, effort medium. QA never pushes to main itself. Merge main before each push; after a push tools/checks.sh.

**Facts:** an app push needs a new version number; infra may take one (1.2): check main first.

**How to test:** apps/polaris-cube/test/ (qa.py [live] long, background; said.mjs, flash.cjs, hand*.mjs, comments.cjs, live_check.sh). Known: "the row of taps" fails under load; app-page-check.py may fail on other apps' cells.

**Older, still right:** after Boaz says yes to the clips, tell the manager (hw deletes drafts, silent clips stay). Words stay: corner, leaf, star, gap, full corner. The app uses only the model. talk.sh moves FETCH_HEAD: use commit ids. Talk: orange-green-242 as qa.
