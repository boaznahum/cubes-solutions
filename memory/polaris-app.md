Saved 2026-12-31 11:54 UTC, commit 5c11dd301

Saved 31 December 2026, about 14:00, at a natural break: 1.21 is out, nothing half done. (Older details: the README of the app, FOR-THE-GUIDE.md, the issues.)

**State. 1.21 is LIVE** (5c11dd301 on main, 31 December, 13:53; Boaz: "Publish 1.21"). New: the arrows (#218): turning the whole puzzle (y, y2, any hold) and "all corners half a click" have the solid axis/ring too, no flat arrow left; in "Moves" and the small "before" picture thicker and not cut off (src/arrows.js bodies/SMALL, solid.js bold, draw.js aside). Told the QA: app:112 (checks.sh, labels of #218, pass to the Guide, tell infra).
Boaz hasn't said "good" to the arrows yet.

**His private copy** ("Polaris app, test copy", artifact slug 973f705a-f414-447d-a5b6-247173307199, version 1798715720-2786) = 1.21. Its link never goes to git or GitHub. Update: `python3 build/preview.py OUT`, `NODE_PATH=$(npm root -g) node test/preview_open.cjs OUT`, list_files + sha256 to see what differs, publish_files with base_version. Then delete OUT (the Stop hook).

**Decided by Boaz, 31 December.** #226 the help: a "?" button "in nice color", not the menu; infra builds the shared part (branch claude/role-infra, 41927933; green, not on main); its Polaris version must be 1.22 or later. When it is on main: merge, and comments.cjs 226 must look at it. Photos of a scrambled cube: "leave as opened issue": #236, not begun. Links from the guide: "when app done inform the guide it can embed links": passed on in app:112 (#220, with #227/#235); an example without a ready cube: the Guide writes, I add it.

**Asked by Boaz, answered in the chat, waits for his choice:** the plugin claude-code-timestamps. Nothing installed. Its time line for Claude costs about 40 tokens a message; the visible clock costs none but it isn't known whether the Claude app shows it. Our own way: one line in the UserPromptSubmit hook (tools/pull-main.sh); that is infra's/manager's file.

**Tests.** `python3 test/qa.py` takes longer than 2 hours: `--only=PATTERN` or `--but=FILE`. Never `--help`: it starts the full run. All parts passed on 1.21 but those not run for it: Auto's four, the voice, by hand as a reader, stress, way.py (nothing of theirs changed). "Auto, its buttons" is red by a fault of the test (told infra). "#213" was red once under load. A new issue with the label polaris-app needs its check in test/comments.cjs and a line in apps/HOW-TO-MAKE-AN-APP.md (tools/app-page-check.py). live_walk.cjs may take 4000 turns now (it needs about 25 minutes). Pictures of arrows: test/axis_look.cjs, test/arrow_pages.cjs.

**How he wants it.** Commit and push to the private branch before and after every small step. Short messages, the answer first, a tappable link, Israel time. Only he closes issues; no pull request. More voice clips than a few cents: ask first. Only infra changes apps/shared. `bash tools/role.sh news` at the start and before a turn ends; after talk.sh send, ring with send_message. The manager is rung only for --now and --boaz.
Practice: at most 2 to 4 browser tests at once; commands under a minute, longer ones in the background. After an automatic edit of index.html look at a phone upright and on its side.
