Saved 2026-12-29 14:41 UTC, commit 950ad77f

**State on 29 December 2026, 14:45 UTC. Nothing in work.** Live and looked at: #140 whole (the row of buttons, apps/shared/bar.js: 2x2 1.25, 3x3 1.33, Skewb 1.24, bandaged 2.28, Polaris 1.14; label live-check); #214 Boaz's logo C4 in all apps (photos, logo-round*.png; NEVER the plain-colour B); #213; new videos and thumbnails get the logo from tools/logo_on.py (video 88 px, thumbnail 76 px, checked on all scenes of the 2x2 and 3x3); no finished one is remade.

**Waits for Boaz:** a tap on the logo of a guide shows it big (#215): preview only, on claude/role-infra: guides/assets/logo.js, logo-round-big.webp, tools/cube-infra/logo_tap.cjs, picture previews/logo-app/tap-shows-big.png. Yes: the script and the webp on main, one line in each page with a logo (2x2 and 3x3: page, both sheets, bw_sheet.py), tell the guides' sessions.

**Later, small:** #208 (Polaris on its side); the bandaged tests that are red on main too (#75, #85, #137, menu.cjs, second_tap.cjs, Hebrew page).

**Good to know**
- Push to main: `bash tools/cube-infra/to_main.sh COMMIT` (tries again, says ON MAIN only when true). Never tell anybody "on main" before it says so. After a push of the apps: tools/cube-infra/live_buttons.cjs.
- "All apps" issues get the labels <cube>-live, never live-check.
- Long tests: one at a time; too many together give false timeouts. red_again.py compares with main.
- To the manager only with wake.sh; messages to QAs with talk.sh. Never `all.py --help`.
