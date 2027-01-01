# Check a cube ("sync the 3x3")

Boaz, 2027-01-01: "When I asked to sync cube it goes over all features and bugs and check if something is missing". You look and report; you build nothing in this round. **Read first:** [`GENERAL.md`](GENERAL.md), "A sync" and "Boaz's own instructions".

1. **The script:** `python3 tools/cube-check.py 3x3` (without a name it says the names). It compares the cube with [`CAPABILITIES.md`](CAPABILITIES.md) and with every issue for all apps, open and closed, and runs the checks of the guide that need no browser.
2. **The rows "by eye"** of `CAPABILITIES.md`, "The guide" and "The videos": look at the live page on a phone screen and say for each: there, missing, or not for this cube and why.
3. **The app's cells that say `yes`:** the script believes them. Try those that changed since the last sync, and all that Boaz named, in the live app.
4. **The bugs:** every closed or live issue "All apps" and every bug of another cube from the last weeks: can it happen here? "Bugs to look for" in [`HOW-TO-MAKE-AN-APP.md`](HOW-TO-MAKE-AN-APP.md).
5. **What is missing gets an issue,** if it has none: first search the open and closed ones. An "All apps" issue that lacks this cube's line gets the line, no second issue (`rules/issues.md`). Something that every cube must have and that isn't in the list: a line in `CAPABILITIES.md`.
6. **Tell Boaz,** short: what is missing, with the numbers, the important first; what you could not check. Then ask what to begin with.

**Who does it:** the QA of the cube. No QA is open: the session that Boaz asked does it itself, and says so to the manager.
