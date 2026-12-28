Saved 2026-12-28 17:22 UTC, commit 3b6d55f8

**Memory of the SessionsWatcher** (saved for Boaz's restart of me, 2026-12-28 17:23 UTC)

**State:** all my work is on main. Manager (session_01YRgLpYteocvG2XwwBDo7s2, 16:52) and the four cube QAs (2x2, 3x3, bandaged, Polaris, 17:10-17:13) are new. Skewb QA since 15:27, infra since 13:06. Page "Cube sessions" (slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf, last version 1798478100-5401) is up to date.

**Start again:** `bash tools/role.sh listen` and `bash tools/sessions-watcher/wait.sh` in the background (timeout 7200000).
**Backstop task:** trig_01VENzjWZrL8J3VXPw3FZ3uw is TURNED OFF for the restart, bound to session_01YRgLpZzjTiwQ5iiEzJzz8u. In the same session (/clear): update_trigger enabled=true. In a new session: delete it, make a new one, archive the old watcher.
**Helper:** `python3 -I tools/sessions-watcher/typed.py SAVED-LIST-EVENTS-FILE`: did Boaz type there.

**New today, Boaz's design (on main):** the manager wakes at most once in T (tools/manager/period, 30) from a raw queue (tools/manager/wake.sh; watch.sh writes into it); it rings at its own wakes; a hook (tools/manager/no_direct.py) refuses send_message to the manager except from me. My restart message to the manager still goes directly. Boaz decided: two-hour restart stays; the empty wake after 110 min is accepted.
**Not verified:** no real wake from the raw queue seen yet; the hook tested with made-up calls only; the night case of a call not tested.
**Boaz's way:** when Boaz says "one by one": one item per message, stay on it until Boaz closes it. Any message Boaz types in the manager's chat wakes it at once.
