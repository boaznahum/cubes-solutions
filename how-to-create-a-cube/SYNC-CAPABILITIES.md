# Sync the capabilities ("sync")

**This is what "sync" means** (Boaz, 2027-01-01), in every chat. To compare one cube with the list is a check: [`CHECK-A-CUBE.md`](CHECK-A-CUBE.md).

Boaz, 2027-01-01 (#269): `CAPABILITIES.md` holds the last commit that was scanned; "all commits since this commit are scanned for new features and bug found"; "a races must be avoided so in my cube manager can start the skill but the skill start in new session till it finish".

## The chat where Boaz asks (also the manager)

You only start it. Three steps, and then go on with your own work.

1. `python3 tools/capabilities-sync.py begin "WHO"` (your role, or "Boaz's chat"). It says "ANOTHER SYNC RUNS": open nothing, tell Boaz who has it and since when.
2. `create_session`: this repository, the title "Capabilities sync", `model: "opus"` or the higher one that Boaz names, `effort: "medium"`, and this prompt:

```
You are the session "Capabilities sync" in Boaz's repository cubes-solutions. You have the lock. First git fetch origin main && git merge --no-edit origin/main, then follow how-to-create-a-cube/SYNC-CAPABILITIES.md, "The new session", to its end.
```

3. Was the session refused? `python3 tools/capabilities-sync.py end`, and tell Boaz. Otherwise give Boaz its link.

## The new session

1. **Your model:** `get_session` without an id. Smaller than Opus: `capabilities-sync.py end`, tell Boaz, stop.
2. **The commits:** `python3 tools/capabilities-sync.py commits`. Keep the commit after "Up to".
3. **Read each one:** its message, its issue (`#7`) and, where the message isn't clear, its change. Ask of each:
   - A new feature in a guide, an app or a video: should every cube have it? Then a line in the right part of [`CAPABILITIES.md`](CAPABILITIES.md), with a cell for each app and the issue's number.
   - A bug that was repaired: can another cube have it too? Then the line that would have prevented it; for an app perhaps a line in "Bugs to look for" of [`HOW-TO-MAKE-AN-APP.md`](HOW-TO-MAKE-AN-APP.md).
   - It changes something that the list has already: correct that line or its cells.
   - Only for one cube, a text, a queue, a memory: nothing.
4. **No second line for the same thing:** search the list first. Not sure whether it is for all cubes: the line stays out, and it goes in your report as a question.
5. `python3 tools/app-page-check.py` and `python3 tools/links-check.py`, both without an error.
6. `python3 tools/capabilities-sync.py mark COMMIT`, one commit with `#269` in its message, `bash tools/cube-infra/to_main.sh COMMIT`. Only "ON MAIN" counts. A conflict: somebody else added a line meanwhile; merge main, keep both, again.
7. **Always last, also when you give up:** `python3 tools/capabilities-sync.py end`.
8. Tell Boaz in your chat, short: how many commits, which lines are new or changed, your questions. For a line that a cube lacks, its issue: `rules/issues.md`. Then you are done: start nothing else.
