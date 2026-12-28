Saved 2026-12-28 19:08 UTC, commit 5ef23c83

**Memory of the SessionsWatcher** (saved 2026-12-28 about 19:02 UTC, Boaz: "perpare to reset your self")

**Why:** Boaz typed in the usage-analysis session (session_01YRgLpZKMcUazPjiEe2jgK2, 19:00 UTC): "i want the sessions watcher to be stand on it own, and I wnat to sees cube manager under it". Here he chose "Shut down the watcher". The new watcher should be a session Boaz opens himself (no parent).
**19:08 UTC, Boaz: "first kill all sessions":** all 13 cube sessions saved, released their roles and are archived (manager, 5 QAs, infra, 2x2 app/guide/video, Skewb app/guide, Polaris app). **Start none again until Boaz says.** Not asked: hw server (disconnected), "Manager token usage" (Boaz's chat).
**Left open by them:** shared drawing code #140 not on main (branch claude/role-infra); 2x2 parity step 477b9ccb on claude/role-2x2-app waits for #140; 2x2 asks Boaz what "used in next" means.
**State:** all work on main. Skewb QA new at 18:00 (session_01YRgLpZ9CvD6g3WAb1CeT8E). Page "Cube sessions" (slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf, version 1798481066-b282) up to date. Usage report now has a "Lived" column (on main).
**Private links:** links.json for the page is in Google Drive, file "cube-sessions-links.json": copy it beside the OUT.html before building.

**Start again:** `bash tools/role.sh listen` and `bash tools/sessions-watcher/wait.sh` in the background (timeout 7200000).
**Backstop task:** trig_01VENzjWZrL8J3VXPw3FZ3uw is TURNED OFF, bound to session_01YRgLpZzjTiwQ5iiEzJzz8u. In that same session (/clear): update_trigger enabled=true. In a new session: delete it, make a new one, and archive the old watcher (session_01YRgLpZzjTiwQ5iiEzJzz8u).
**Helper:** `python3 -I tools/sessions-watcher/typed.py SAVED-LIST-EVENTS-FILE`: did Boaz type there.

**Boaz's design (on main):** the manager wakes at most once in T (tools/manager/period) from a raw queue (tools/manager/wake.sh); a hook refuses send_message to the manager except from the watcher. Two-hour restart stays.
**Boaz's way:** "one by one" = one item per message until Boaz closes it. Minimize token use.
