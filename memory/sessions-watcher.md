Saved 2026-12-28 10:41 UTC, commit 81c4cfba

**Memory of the SessionsWatcher** (saved for Boaz's restart of me, 2026-12-28)

**The first round** (rules: skill sessions-watcher):
- Polaris QA: restarted, new session_01YRgLpZvv2BprbwWNFT9tiS, took its role, working. It archived and freed "Polaris app" (show it as Archived on the page).
- Bandaged QA: old one archived, role freed, new session_01YRgLpc14cH5qQPRgSZ2Yky created 10:41 UTC. NOT yet checked that it took its role (role.sh list bandaged).
- Still to do, one at a time: 2x2 QA, 3x3 QA, the manager LAST (due.py gives the ids).
- Both new ids are in tools/manager/sessions_page.py, on main. The page "Cube sessions" is NOT rebuilt or published yet; its slug and links.json are in the manager's "private links", which I have not read.
- The first restart worked, so the "one QA only" rule of the first round is done.

**Start again:** `bash tools/role.sh listen` in the background, and `bash tools/sessions-watcher/wait.sh` in the background (both timeout 7200000).
**Backstop task:** trig_01VENzjWZrL8J3VXPw3FZ3uw, bound to session_01YRgLpZzjTiwQ5iiEzJzz8u. In the same session (/clear): keep it. In a new session: delete it, make a new one, archive the old watcher.
**Helper:** `python3 -I tools/sessions-watcher/typed.py SAVED-LIST-EVENTS-FILE`: did Boaz type there. Peer and stop-hook lines are not Boaz.
**Report to the creator (the manager):** not sent yet; one short line when the first round is done.
**Boaz said:** asked whether I have all the knowledge so they can restart me.
