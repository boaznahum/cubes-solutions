Saved 2026-12-30 11:33 UTC, commit 2ae68abb

**State on 30 December 2026, 13:35 (Israel time). Nothing in work, nothing waits for me.** Live and looked at: Auto (#211) and the speed also with the voice (#212) in all five apps (2x2 1.25, 3x3 1.33, Skewb 1.25, bandaged 2.29, Polaris 1.15); the Polaris has the group at the top left, because the hidden faces and the corner "straight on" have the bottom corners. The logo is in all apps, guides, sheets (#214, #215; NEVER the plain-colour B). The manager knows all of it.
The branch claude/role-infra has only previews/ and three preview scripts (tools/cube-infra/logo_*.cjs) more than main.

**Later, small, no order:** the 2x2 and 3x3 can use the shared test apps/shared/test/_auto.cjs in place of their own auto.cjs; #208 (Polaris on its side; its App works on it); bandaged tests red before Auto too (#75, #87, second_tap.cjs, Hebrew page, "the last cube"; next.cjs and menu.cjs by a little too short time limits).
The Polaris gets view D (Boaz, 30 December: the front, left and top are seen, so the hidden faces move): when its App changes that, test/corner_look.cjs must show again that Auto and the speed cover nothing.

**Good to know**
- Push to main: `bash tools/cube-infra/to_main.sh COMMIT`; "on main" only when it says so. Then tools/cube-infra/live_buttons.cjs APP, _auto.cjs APP - live (wait until the new version is served), issue_live.py APP VERSION (lines and labels of #211/#212).
- A whole qa.py beside other heavy tests gives false timeouts: run nothing else. red_again.py compares red tests with a worktree of the live version.
- No GitHub Actions (Boaz, 29 December): run the tests here before each push; tools/checks.sh looks only at the publishing. Times for Boaz: Israel time.
- To the manager only with wake.sh; messages to QAs with talk.sh. The Polaris QA: I write in orange-green-242 (to qa), it answers in blue-yellow-188. Never `all.py --help`.
