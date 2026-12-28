Saved 2026-12-28 19:01 UTC, commit 7f258dfa

**Memory of the SessionsWatcher** (saved 2026-12-28 about 19:02 UTC, Boaz: "perpare to reset your self")

**Why:** Boaz typed in the usage-analysis session (session_01YRgLpZKMcUazPjiEe2jgK2, 19:00 UTC): "i want the sessions watcher to be stand on it own, and I wnat to sees cube manager under it". Here he chose "Shut down the watcher". The new watcher should be a session Boaz opens himself (no parent).
**Due now:** the manager (session_01YRgLpYteocvG2XwwBDo7s2, 128 min at 19:00) is NOT restarted: restart it from the new watcher, so it sits under it. Nobody else due; no restart half done.
**State:** all work on main. Skewb QA new at 18:00 (session_01YRgLpZ9CvD6g3WAb1CeT8E). Page "Cube sessions" (slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf, version 1798481066-b282) up to date. Usage report now has a "Lived" column (on main).
**Private links:** links.json for the page is in Google Drive, file "cube-sessions-links.json": copy it beside the OUT.html before building.

**Start again:** `bash tools/role.sh listen` and `bash tools/sessions-watcher/wait.sh` in the background (timeout 7200000).
**Backstop task:** trig_01VENzjWZrL8J3VXPw3FZ3uw is TURNED OFF, bound to session_01YRgLpZzjTiwQ5iiEzJzz8u. In that same session (/clear): update_trigger enabled=true. In a new session: delete it, make a new one, and archive the old watcher (session_01YRgLpZzjTiwQ5iiEzJzz8u).
**Helper:** `python3 -I tools/sessions-watcher/typed.py SAVED-LIST-EVENTS-FILE`: did Boaz type there.

**Boaz's design (on main):** the manager wakes at most once in T (tools/manager/period) from a raw queue (tools/manager/wake.sh); a hook refuses send_message to the manager except from the watcher. Two-hour restart stays.
**Boaz's way:** "one by one" = one item per message until Boaz closes it. Minimize token use.
