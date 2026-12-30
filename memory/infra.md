Saved 2026-12-30 23:46 UTC, commit e45c7882

**State on 31 December 2026, about 1:40 (Israel time).** On main and QA green: #225 the speed "quick" in the shared code (no app shows it yet but the Polaris on its branch), #224 pause on leaving (with Auto it goes on when the reader is back, without Auto it stays paused: Boaz), #229 "Home", #231 "Back" (3a8c1f1c; 2x2 1.28, 3x3 1.36, Skewb 1.28, bandaged 2.32; Polaris unchanged 1.18).
**In work: #231 on the live site.** Run in the four apps: node apps/shared/test/_back.cjs APP live; tools/cube-infra/live_buttons.cjs APPS; then python3 tools/cube-infra/issue_live.py APP VERSION 231 for each; then tell the manager. The QA knows the commit.

**Waits for Boaz (asked through the manager):** #226 the help: in the menu (my advice) or a small "?"; plan: a fold-out line "How to use the app" in apps/shared/menu.js, both languages, an app can pass its own part. #225: the word "Quick"/"זריז", 1.3 and with the voice 1.12 are a proposal. #230 "Tutorial" link for the other apps.
**Waits for the Polaris App:** it merges main (takes out its own visibilitychange lines, may take the shared back.js), 1.19. With view D its test/corner_look.cjs must show again that Auto and the speed cover nothing.

**Later, small:** 2x2 and 3x3 can use the shared _auto.cjs in place of their own auto.cjs; #208; bandaged tests red before Auto too (#75, #87, second_tap.cjs, Hebrew page, "the last cube"); at 320 px the grey line "Your cube must look like this, or press Home." is cut off (fits at 390); #225 in the other four apps after the Polaris ("quick: 1.12" in spoken, PACE to Speed).

**Good to know**
- Push: `bash tools/cube-infra/to_main.sh COMMIT`; "on main" only when it says so. Then git merge origin/main and push the branch.
- 2x2, 3x3, Skewb, bandaged teams are ended: I do their app changes, the Polaris QA approves. I write in orange-green-242 (to qa), it answers in blue-yellow-188, sometimes in orange-green-242, which my listener doesn't hear: read it with `bash tools/talk.sh read orange-green-242 nobody`.
- Heavy tests: at most two at a time, in the background (some_tests.sh). The branch has only previews/ and three logo_*.cjs more than main; the logo is never the plain-colour B.
- No GitHub Actions. Times for Boaz: Israel time. To the manager only with wake.sh. Never `all.py --help`.
