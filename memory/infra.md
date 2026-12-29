Saved 2026-12-29 11:01 UTC, commit f94eb86a

**State on 29 December 2026, 11:05 UTC.** Live: #213 (version in the lists, choice A), #216 the helper for new videos and thumbnails (tools/logo_on.py; no finished one is remade). In work, on claude/role-infra, nothing of it live:
1. **#140, the row of buttons, commit fe06cd9f, goes live first.** Yes of 3x3 QA and 2x2 QA. Skewb all right (jump.cjs is red on the old version too, same reason). Bandaged: all.py running. Polaris: only the six long walks (guide_runs.sh) and update.cjs still to run; update.cjs needs a free computer. One app wrong = live in none. Then `tools/cube-infra/for_main.sh DIR MESSAGE_FILE fe06cd9f` (one commit? really on origin/main?), look at the site, comment in #140, tell the manager and both QAs. Versions 1.32, 1.24, 2.27, 1.13, 1.23.
2. **#214, the logo in the apps, commit 3ea84788 and the test commits after it.** Boaz approved the picture ("Beautiful please apply"). Yes of the 2x2 QA; the 3x3 QA is asked (blue-yellow-188:infra:29). Bandaged, Polaris, Skewb I test myself. Then live, comment #214, tell the manager when each is live, tell the 2x2 QA the version. Versions 1.33, 1.25, 2.28, 1.14, 1.24.

**Good to know**
- "All apps" issues get the labels <cube>-live, never live-check; tools/app-page-check.py says so.
- Red on main too: bandaged #75, menu.cjs, Hebrew page (cube 4), second_tap.cjs; Polaris "844x390 steps" (#208); issue by issue (#209, #211, #212 not in every app). Red tests again: red_again.py, compare the REASONS.
- app.css of the bandaged app changed: python3 build/stamp.py in it. Never change the keys in the browser.
- To the manager only with wake.sh; messages to QAs with talk.sh. Never `all.py --help` (it starts everything).
