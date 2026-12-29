Saved 2026-12-29 09:07 UTC, commit fe06cd9f

**State on 29 December 2026, about 09:15 UTC.** #140: "My cubes" (cubes.js) and Auto + speed (auto.js) are LIVE. **In work: the row of buttons, apps/shared/bar.js, in all five apps; commit fe06cd9f on claude/role-infra; nothing of it live.** New versions: 3x3 1.32, 2x2 1.24, bandaged 2.27, Polaris 1.13, Skewb 1.23.
Done: same_buttons.cjs (old beside new, random readers) the same in all five; shared test bar.cjs right in all five.
Waits: the yes of the 3x3 QA (asked: blue-yellow-188:infra:25) and the 2x2 QA (blue-blue-773:infra:3; it answers in blue-yellow-188). My run of all.py for skewb, polaris-cube, bandaged is going on; its result is only in my container: start again if lost, one app per background command, never `all.py --help` (it starts everything).
Then: one app wrong = live in none. All right: for_main.sh, look at the site, comment in #140 with label live-check, tell the manager (wake.sh) and both QAs.

**Good to know**
- Red on main too: bandaged #75, menu.cjs, Hebrew page (cube 4), second_tap.cjs; Polaris "844x390 steps" (#208); Skewb jump.cjs; common page (#208); issue by issue (#209, #211). Red tests again: red_again.py, compare the REASONS; comments_parts.sh, guide_runs.sh for the long walks.
- app.css of the bandaged app changed: python3 build/stamp.py in it. The bandaged app keeps its own store, src/mine.js. Never change the keys in the browser.
- for_main.sh, then look that it is one commit and that origin/main has it, before "on main".
- To the manager only with wake.sh; messages to QAs with talk.sh.
