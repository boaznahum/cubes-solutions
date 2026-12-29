Saved 2026-12-29 15:40 UTC, commit 54dcabcb

**State on 29 December 2026, 15:45 UTC. Nothing in work, nothing waits.** Live and looked at: a tap on the logo in the 2x2 and 3x3 guides shows it big (#215, guides/assets/logo.js, test tools/cube-infra/logo_tap.cjs, "live" as second argument for the site); the logo pictures with the name "Boaz Cubes" (tools/logo/kinds.py; Drive "Logos" has them, by hw); #140 whole (row of buttons, apps/shared/bar.js: 2x2 1.25, 3x3 1.33, Skewb 1.24, bandaged 2.28, Polaris 1.14; label live-check); #214 Boaz's logo C4 in all apps (photos, logo-round*.png; NEVER the plain-colour B); #213; new videos and thumbnails get the logo from tools/logo_on.py (88 px, 76 px); no finished one is remade.
Offered to the manager, no order: an all-logos.png with only the logos that Boaz keeps in Drive.
The branch claude/role-infra has only previews/ and three preview scripts more than main.

**Later, small:** #208 (Polaris on its side); the bandaged tests that are red on main too (#75, #85, #137, menu.cjs, second_tap.cjs, Hebrew page).

**Good to know**
- Push to main: `bash tools/cube-infra/to_main.sh COMMIT` (tries again, says ON MAIN only when true). Never tell anybody "on main" before it says so. After a push of the apps: tools/cube-infra/live_buttons.cjs.
- "All apps" issues get the labels <cube>-live, never live-check.
- Long tests: one at a time; too many together give false timeouts. red_again.py compares with main.
- To the manager only with wake.sh; messages to QAs with talk.sh; a QA silent for long: one line with send_message. Never `all.py --help`.
