Saved 2026-12-28 12:48 UTC, commit e5563eec

**Restarted by the SessionsWatcher, 2026-12-28 about 12:48 UTC. Nothing in work, nothing sent to a team, no team session open** (3x3-app, guide, video are free). Since 10:45: no message from the team, no 3x3 issue changed, Boaz said nothing here.

**Where it stands.** 3x3 app 1.23 is live, its GitHub check green: by hand a side may be held any way round (#203, closed, Boaz approved in the app's chat); pink outline (#156, infra); "My cubes" Back at the top (#204, live-check, box not ticked: only Boaz's word); the named outline flashes, "highlighted in pink/cyan", Hebrew words unchanged (#202, live-check). None tried on a real phone.

**Waits for Boaz:** #202, #204, #134 (photos; don't ask or remind), older live-check issues. Old list: #156/arrows in #110, review of the Hebrew videos, yes to YouTube.
**Waits for the manager/Boaz:** Back of "Choose a cube" is also below its list: move it up too? (sent to the old manager, not answered). Skewb's outline stands still in Hebrew, 3x3 flashes: told the old manager.

**Boaz is reviewing 1.18+ part by part;** what is wrong comes from the manager or the app's chat. Open an app session (opus, medium, skill manager part C) only when there is work.

**For the next test.** GitHub check steps of the 3x3 (.github/workflows/beginner-3x3-app.yml), run ALL, hebrew.mjs too (1.19 went red because nobody ran it). flash_look.cjs needs FOLDER (build/preview.py OUT) and OUTDIR; delete them after (Stop hook). fast.cjs: Beginner page 17-29 about 8.9-9.1 s against a limit of 8.9 s on live too: not a regression, limit left as it is. tools/beginner-3x3/app_test/hand_turned.mjs: which turned sides make a hand-entered cube possible.

**Page "Cube sessions":** write my team's rows: tools/manager/row.py STATE(work|wait|held) "TEXT" [--session ID], then db_write on artifact 53a95e21-9ee6-4007-9953-2ce5964ed9bf.

**Background to start again:** bash tools/role.sh listen (timeout 7200000).
