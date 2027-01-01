# Check a cube ("check the 3x3")

**He said "sync"? Then not this file:** [`SYNC-CAPABILITIES.md`](SYNC-CAPABILITIES.md). A cube is never synced, only checked (Boaz, 2027-01-01: "no sync cube only check").

Boaz, 2027-01-01: "When I asked to sync cube it goes over all features and bugs and check if something is missing". You look and plan; you build nothing. **Read first:** [`GENERAL.md`](GENERAL.md), "A check" and "Boaz's own instructions".

1. **The script:** `python3 tools/cube-check.py 3x3` (without a name it says the names). It compares the cube with [`CAPABILITIES.md`](CAPABILITIES.md) and with every issue for all apps, open and closed, and runs the checks of the guide that need no browser.
2. **The rows "by eye"** of `CAPABILITIES.md`, "The guide" and "The videos": look at the live page on a phone screen and say for each: there, missing, or not for this cube and why.
3. **The app's cells that say `yes` are not believed** (Boaz, 2027-01-01). The script runs the test of every row that names one, and says where it fails. For the other rows: has the app's `test/comments.cjs` a test with the row's issue number, and does it look at every step? If not, try it in the live app, on a cube of each step. Wrong or half: the cell becomes `todo: what is missing`, and it gets a line in the plan. Always those that changed since the last check, and all that Boaz named. **A row that links to `designs/NAME/`:** compare the cube with `DESIGN.md` and do the tests of `IMPLEMENTATION.md` there.
4. **The bugs:** every closed or live issue "All apps" and every bug of another cube from the last weeks: can it happen here? "Bugs to look for" in [`HOW-TO-MAKE-AN-APP.md`](HOW-TO-MAKE-AN-APP.md).
5. **What is missing gets an issue,** if it has none: first search the open and closed ones. An "All apps" issue that lacks this cube's line gets the line, no second issue (`rules/issues.md`). Something that every cube must have and that isn't in the list: a line in `CAPABILITIES.md`.
6. **The plan:** [`WORKING-PLAN.md`](WORKING-PLAN.md). What is missing becomes its lines, the important first. Push it and tell the manager "existing cube": it starts the tree, and the QA works until every line is done.
7. **Tell Boaz,** short: what is missing, with the numbers, and that the work begins. What you could not check. What only he can decide, in one numbered batch; those lines wait, the others don't.

**Who does it:** a session "Cube creator NAME", on Opus or the higher model that Boaz names, opened as in [`NEW-CUBE.md`](NEW-CUBE.md), section 0, with the role id `SLUG-planner`. Is there one for this cube already: ring it. Did Boaz ask only whether something is missing ("only look"): steps 1 to 5 and 7, without a plan and without a start of the tree.
