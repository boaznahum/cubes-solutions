Saved 2026-12-29 12:59 UTC, commit aeefafd5

**State on 29 December 2026, 13:20 UTC.** Live: Boaz's logo C4 (photos, logo-round*.png; NEVER the plain-colour B) in all five apps (#214: 2x2 1.24, 3x3 1.32, Skewb 1.23, bandaged 2.27, Polaris 1.13); #213; new videos and thumbnails get the logo from tools/logo_on.py (video 88 px, thumbnail 76 px); no finished one is remade.
**In work, on claude/role-infra (= main + these):**
1. **#140, the row of buttons, apps/shared/bar.js**, now 2x2 1.25, 3x3 1.33, Skewb 1.24, bandaged 2.28, Polaris 1.14. The QAs' yes was for the same code without the logo (fe06cd9f). Skewb right. Bandaged: every red test is red on main too; left: "the text rolls, the pace" (a measured time, repeat when idle) and "every ready cube" twice. Polaris: 5 of 6 long walks right, "844x390 mixed" runs. All right: put it on main as ONE commit without previews/, guides/assets/logo.js and logo-round-big.webp, look at the site, comment #140, tell the manager and both QAs. One app wrong = live in none.
2. **A tap on the logo of a guide shows it big (#215): preview only,** guides/assets/logo.js, tools/cube-infra/logo_tap.cjs, picture previews/logo-app/tap-shows-big.png. Waits for Boaz's yes.
**Later:** the 3x3 part of tools/logo_on_video_test.py (long; 2x2 was right).

**Good to know**
- Push to main: `bash tools/cube-infra/to_main.sh COMMIT` (tries again, says ON MAIN only when true). Never tell anybody "on main" before it says so.
- "All apps" issues get the labels <cube>-live, never live-check.
- Long tests: one at a time; too many together give false timeouts. red_again.py compares with main.
- To the manager only with wake.sh; messages to QAs with talk.sh. Never `all.py --help`.
